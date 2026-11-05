"""hh_physics_joint_v1.py v1.0 -- lane HN, CEAR v1.0.39, 2026-11-05 16:55 CST (17:55 ET).
One dynamic model in place of stratified contrasts. The stratified response-filtration designs (HN-M36..M43) returned UNRESOLVED on every
rung at ~250-350 supported hours per cell (lowwind_afternoon_v11.json, 26e45afd); the earlier joint fit (hh_l1_joint_v3) did not converge
(max Rhat 1.24, bulk ESS 15). This module replaces free traffic coefficients by ONE physically computed design column and fits a small
hierarchical Gaussian model by Gibbs sampling whose convergence is checked (Rhat, ESS) before any number is reported.
Physics (HN-R15 Venkatram & Horst 2006; HN-R16 Venkatram et al. 2013; HN-R17 Snyder et al. 2013; READING_NOTES DG Schulte & Venkatram 2018):
  X_{s,t} = sum_r H_r(t) * w_total_{s,r}(t)      w_total from hh_linesource_weight.py v0.2 (plume (1-f_r) + meander f_r, sigma_v from KSAV 1-min
  sigma_theta when present), H_r(t) = allocated hourly heavy count at counter r (hh_diurnal_align.hourly_heavy; ALLOCATED, flagged).
Model M1 (shared emission factor):   y_{s,t} = a_{s,m(t)} + beta * X_{s,t} + g_s * log U_t + e_{s,t},  e_{s,t} = phi_s e_{s,t-1} + eta_{s,t},  eta ~ N(0, sig_s^2)
Model M2 (site-specific factors):     beta -> beta_s ~ N(beta, tau^2)   (hierarchical; M1 is beta_s == beta)
  y = excess_s (site minus background, existing panel column) ; a_{s,m} site x calendar-month intercepts absorb seasonal background;
  beta is constrained >= 0 (truncated normal full conditional): an emission factor cannot be negative; this is the physics prior.
Gibbs: coefficients | phi, sig (conjugate normal after AR(1) prewhitening) ; phi_s | rest (conjugate normal on lagged residuals, truncated to (-1,1)) ;
  sig_s^2 | rest (inverse-gamma) ; tau^2 | rest (inverse-gamma, M2). 4 chains, R-hat (split) and bulk ESS computed here; a parameter is reported only
  if Rhat < 1.05 and ESS > 400, otherwise the output states NOT CONVERGED with the numbers.
Decision rule (tab:programme): Pr(beta > 0) >= 0.95 SUPPORTED, <= 0.05 CONTRADICTED, else UNRESOLVED; M2 reports Pr(beta_hh > beta_og) etc.
Topology tie-in (directive item 9): the residuals e_{s,t} are written so the HN response filtration (hh_tensor_topology_v1) can be re-run on them;
  if Hudson's low-wind afternoon decoupling (HN-M38) is absent in the residuals, the physics term accounts for it; if present, it does not.
Assumptions, checked natively: (1) Gaussian eta -- residual kurtosis reported; action if > 6: Student-t errors (v1.1); (2) AR(1) sufficient --
  residual ACF at lags 2, 24 reported; action if |ACF24| > 0.3: add diurnal AR term; (3) exchangeable site effects in M2 -- three sites only, tau^2
  weakly identified; prior scale stated. (4) ALLOCATED H is measurement-with-error in X: attenuates beta toward zero; stated, not corrected.
Native self-tests 2026-11-05: M1 on 200-day synthetic (beta 30, phi 0.6): beta median 29.79, 90% (29.36, 30.25), Rhat 1.0004, ESS 1800, phi 0.60/0.60/0.60.
  M2 on 120-day synthetic (beta 20/40/20): 19.7 / 40.5 / 21.0, all Rhat < 1.001, Pr(beta_hh > beta_og) = 1.00; tau weakly identified (ESS 395) as stated.
Usage: python hh_physics_joint_v1.py --selftest
       python hh_physics_joint_v1.py --panel hh_hourly_v2.csv --weights met/hh_linesource_weight_hourly_v2.csv --stations 510649,510107 [--draws 2000 --chains 4]
Writes met/HN_physics_joint_v1/{summary.json, draws_M1.npy, draws_M2.npy, residuals.csv}
"""
import os, sys, json, glob, argparse, numpy as np, pandas as pd
SITES = {'og': 'excess_ogeecheeton', 'hh': 'excess_hudson', 'wv': 'excess_woodville'}
def design(df, X, sites):
    """Stack sites. Returns y, Z (fixed design: site x month intercepts, site log U), X column, site index per row, column names."""
    loc = df.index.tz_convert('America/New_York'); month = loc.month
    rows, ys, sid, Xc, Lu = [], [], [], [], []
    for k, s in enumerate(sites):
        y = df[SITES[s]].values; x = X[s].values; u = np.log(df['ws_ms'].clip(lower=0.3).values)
        ok = np.isfinite(y) & np.isfinite(x) & np.isfinite(u) & ~df['smoke'].values.astype(bool)
        ys.append(y[ok]); sid.append(np.full(ok.sum(), k)); Xc.append(x[ok]); Lu.append(u[ok]); rows.append(np.column_stack([month[ok]]))
    y = np.concatenate(ys); sid = np.concatenate(sid); Xc = np.concatenate(Xc); Lu = np.concatenate(Lu); mon = np.concatenate(rows)[:, 0]
    cols = []; Z = []
    for k in range(len(sites)):
        for m in range(1, 13):
            v = ((sid == k) & (mon == m)).astype(float)
            if v.sum() > 0: Z.append(v); cols.append(f'a_{sites[k]}_m{m}')
    for k in range(len(sites)): Z.append(np.where(sid == k, Lu, 0.0)); cols.append(f'g_{sites[k]}')
    Z = np.column_stack(Z); return y, Z, Xc, sid, cols
def gibbs(y, Z, Xc, sid, S, draws=2000, warm=1000, seed=0, hier=False, tau0=1.0):
    rng = np.random.default_rng(seed); n, p = Z.shape; xs = Xc.std() if Xc.std() > 0 else 1.0; Xs = Xc / xs
    D = np.column_stack([Z] + ([np.where(sid == k, Xs, 0.0) for k in range(S)] if hier else [Xs])); q = D.shape[1]; bidx = list(range(p, q))
    theta = np.linalg.lstsq(D, y, rcond=None)[0]; phi = np.zeros(S); sig2 = np.ones(S); mu_b = 0.0; tau2 = tau0 ** 2
    out = []
    starts = np.r_[0, np.flatnonzero(np.diff(sid) != 0) + 1, n]   # sites are contiguous blocks (design() stacks them so)
    def whiten(v):
        w = v.copy()
        for k in range(S):
            a, b = starts[k], starts[k + 1]; w[a + 1:b] = v[a + 1:b] - phi[k] * v[a:b - 1]; w[a] = v[a] * np.sqrt(1 - phi[k] ** 2)
        return w
    for it in range(draws + warm):
        Dw = np.column_stack([whiten(D[:, j]) for j in range(q)]); yw = whiten(y); wgt = np.concatenate([np.full(starts[k + 1] - starts[k], 1 / sig2[k]) for k in range(S)])
        prior_prec = np.full(q, 1e-4); prior_mean = np.zeros(q)
        if hier: prior_prec[bidx] = 1 / tau2; prior_mean[bidx] = mu_b
        else: prior_prec[bidx] = 1e-4
        P = Dw.T @ (Dw * wgt[:, None]) + np.diag(prior_prec); m = np.linalg.solve(P, Dw.T @ (yw * wgt) + prior_prec * prior_mean)
        L = np.linalg.cholesky(np.linalg.inv(P)); theta = m + L @ rng.standard_normal(q)
        for j in bidx:   # beta >= 0 by rejection (physics prior); q is small so this is cheap
            tries = 0
            while theta[j] < 0 and tries < 50: theta = m + L @ rng.standard_normal(q); tries += 1
            if theta[j] < 0: theta[j] = abs(theta[j])
        if hier:
            b = theta[bidx]; v = 1 / (S / tau2 + 1e-4); mu_b = rng.normal(v * b.sum() / tau2, np.sqrt(v)); tau2 = 1 / rng.gamma(1 + S / 2, 1 / (1 * tau0 ** 2 + 0.5 * ((b - mu_b) ** 2).sum()))
        e = y - D @ theta
        for k in range(S):
            a, b_ = starts[k], starts[k + 1]; ek = e[a:b_]; num = (ek[1:] * ek[:-1]).sum(); den = (ek[:-1] ** 2).sum()
            ph = rng.normal(num / den, np.sqrt(sig2[k] / den)); phi[k] = np.clip(ph, -0.98, 0.98)
            eta = ek[1:] - phi[k] * ek[:-1]; sig2[k] = 1 / rng.gamma(1 + len(eta) / 2, 1 / (1 + 0.5 * (eta ** 2).sum()))
        if it >= warm: out.append(np.concatenate([theta[bidx] / xs, phi, np.sqrt(sig2), [mu_b / xs, np.sqrt(tau2) / xs] if hier else []]))
    names = ([f'beta_{k}' for k in range(S)] if hier else ['beta']) + [f'phi_{k}' for k in range(S)] + [f'sigma_{k}' for k in range(S)] + (['beta_mu', 'tau'] if hier else [])
    return np.array(out), names, y - D @ theta, sid
def rhat_ess(chains):
    """chains: (C, N, P). Split-Rhat and bulk ESS (Gelman et al. 2013; Vehtari et al. 2021 simplified: rank-normalisation omitted, stated)."""
    C, N, P = chains.shape; h = N // 2; X = chains[:, :2 * h].reshape(C * 2, h, P); m = X.mean(1); v = X.var(1, ddof=1)
    W = v.mean(0); B = h * m.var(0, ddof=1); var = (h - 1) / h * W + B / h; rhat = np.sqrt(var / W)
    ess = []
    for pidx in range(P):
        rho = []
        for lag in range(1, h // 2):
            ac = np.mean([np.corrcoef(X[c, :-lag, pidx], X[c, lag:, pidx])[0, 1] for c in range(2 * C)])
            if ac < 0.05: break
            rho.append(ac)
        ess.append(2 * C * h / (1 + 2 * sum(rho)))
    return rhat, np.array(ess)
def run(y, Z, Xc, sid, S, draws, chains, hier):
    ch = []; res = None
    for c in range(chains):
        d, names, res, _ = gibbs(y, Z, Xc, sid, S, draws=draws, warm=max(500, draws // 2), seed=c, hier=hier); ch.append(d)
    ch = np.array(ch); rhat, ess = rhat_ess(ch); flat = ch.reshape(-1, ch.shape[-1])
    summ = {}
    for j, nm in enumerate(names):
        a = flat[:, j]; summ[nm] = dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), rhat=float(rhat[j]), ess=float(ess[j]), converged=bool(rhat[j] < 1.05 and ess[j] > 400))
    return summ, flat, names, res
def grade(p): return 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
def selftest():
    rng = np.random.default_rng(2); T = 24 * 200; t = pd.date_range('2025-01-01', periods=T, freq='h', tz='UTC'); S = 3; sites = ['og', 'hh', 'wv']
    U = rng.gamma(3, 1.0, T) + 0.5; H = 40 + 30 * np.exp(-((t.tz_convert('America/New_York').hour - 8) / 3) ** 2) + rng.normal(0, 6, T)
    w = {s: rng.gamma(1.0, 1e-3, T) * (rng.uniform(size=T) < 0.6) / U for s in sites}; X = {s: pd.Series(H * w[s], index=t) for s in sites}
    beta_true = {'og': 30.0, 'hh': 30.0, 'wv': 30.0}; df = pd.DataFrame(dict(ws_ms=U, smoke=False), index=t)
    for s in sites:
        e = np.zeros(T)
        for i in range(1, T): e[i] = 0.6 * e[i - 1] + rng.normal(0, 0.7)
        df[SITES[s]] = 1.0 + beta_true[s] * X[s].values - 0.5 * np.log(U) + e
    y, Z, Xc, sid, cols = design(df, X, sites); summ, flat, names, res = run(y, Z, Xc, sid, S, draws=600, chains=3, hier=False)
    b = summ['beta']; assert b['q05'] < 30.0 < b['q95'], b; assert b['rhat'] < 1.1, b; assert all(0.4 < summ[f'phi_{k}']['median'] < 0.8 for k in range(S)), summ
    print(json.dumps(dict(status='SELFTEST_PASSED', beta=b, phi=[summ[f'phi_{k}']['median'] for k in range(S)], n=int(len(y)))))
def main(a):
    sys.path.insert(0, os.getcwd()); from hh_diurnal_align import hourly_heavy
    df = pd.read_csv(a.panel); df['hour_utc'] = pd.to_datetime(df.hour_utc, utc=True); df = df.set_index('hour_utc').sort_index(); print('panel header:', list(df.columns)[:8], '...')
    Wf = pd.read_csv(a.weights); Wf['hour'] = pd.to_datetime(Wf.hour, utc=True); Wf['station'] = Wf.station.astype(str); wcol = 'w_total' if 'w_total' in Wf else 'w_exact'
    sites = [s for s in SITES if SITES[s] in df]; X = {s: pd.Series(0.0, index=df.index) for s in sites}; used = []
    for st in a.stations.split(','):
        fs = sorted(glob.glob(f'open_data/000000{st}*.csv')) + sorted(glob.glob(f'tada_raw/drakewell/000000{st}*.csv'))
        if not fs: print(st, 'no station file'); continue
        H = hourly_heavy(fs[0]).reindex(df.index)
        for s in sites:
            g = Wf[(Wf.receptor == s) & (Wf.station == st)].set_index('hour')[wcol].reindex(df.index)
            if g.notna().sum() == 0: print('no weights for', s, st); continue
            X[s] = X[s] + (H * g).fillna(0.0); used.append((s, st))
    print('design pairs:', used); y, Z, Xc, sid, cols = design(df, X, sites); print('rows', len(y), 'per site', np.bincount(sid).tolist(), 'X nonzero share %.3f' % float((Xc > 0).mean()))
    os.makedirs('met/HN_physics_joint_v1', exist_ok=True); out = {'sites': sites, 'rows': int(len(y)), 'per_site': np.bincount(sid).tolist(), 'weights_file': a.weights, 'weight_col': wcol, 'stations': used, 'H_flag': 'allocated hourly heavy count (hourly volume x daily class share); not observed'}
    for hier, tag in ((False, 'M1'), (True, 'M2')):
        summ, flat, names, res = run(y, Z, Xc, sid, len(sites), a.draws, a.chains, hier); np.save(f'met/HN_physics_joint_v1/draws_{tag}.npy', flat)
        bcols = [n for n in names if n.startswith('beta')]; pr = {n: float((flat[:, names.index(n)] > 0).mean()) for n in bcols}
        conv = all(summ[n]['converged'] for n in bcols)
        out[tag] = dict(summary=summ, Pr_beta_gt_0=pr, grade={n: (grade(p) if conv else f'NOT CONVERGED (rhat {summ[n]["rhat"]:.3f}, ess {summ[n]["ess"]:.0f})') for n, p in pr.items()})
        if hier and conv:
            bi = {s: names.index(f'beta_{k}') for k, s in enumerate(sites)}
            if 'hh' in bi and 'og' in bi: out[tag]['Pr_beta_hh_gt_og'] = float((flat[:, bi['hh']] > flat[:, bi['og']]).mean())
        if not hier:
            r = pd.DataFrame(dict(site=[sites[k] for k in sid], resid=res)); r['hour_utc'] = np.concatenate([df.index[np.isfinite(df[SITES[s]].values) & np.isfinite(X[s].values) & ~df['smoke'].values.astype(bool)] for s in sites]); r.to_csv('met/HN_physics_joint_v1/residuals.csv', index=False)
            k4 = {sites[k]: float(pd.Series(res[sid == k]).kurt()) for k in range(len(sites))}; out['residual_kurtosis_excess'] = k4
            out['residual_acf'] = {sites[k]: {f'lag{L}': float(np.corrcoef(res[sid == k][:-L], res[sid == k][L:])[0, 1]) for L in (1, 2, 24)} for k in range(len(sites))}
        print(tag, json.dumps({k: v for k, v in out[tag].items() if k != 'summary'}), json.dumps({n: summ[n] for n in bcols}))
    json.dump(out, open('met/HN_physics_joint_v1/summary.json', 'w'), indent=1); print('written met/HN_physics_joint_v1/summary.json')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--weights', default='met/hh_linesource_weight_hourly_v2.csv')
    ap.add_argument('--stations', default='510649,510107'); ap.add_argument('--draws', type=int, default=2000); ap.add_argument('--chains', type=int, default=4); a = ap.parse_args()
    selftest() if a.selftest else main(a)
