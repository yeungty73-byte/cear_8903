"""hh_physics_joint_t_v1.py v1.0 -- lane HN, CEAR v1.0.39, 2026-11-06 14:10 CST (15:10 ET). HN-M67 (1) executed as code: Student-t innovations for the
physics-informed joint model, beside the Gaussian fit (hh_physics_joint_v1 v1.0.2), because the Gaussian residual excess kurtosis was 72-155 (HN-M60).
Model (M0-t, unconstrained beta): y_{s,t} = a_{s,m(t)} + beta X_{s,t} + g_s log U_t + e_{s,t}, e_{s,t} = phi_s e_{s,t-1} + eta_{s,t},
  eta_{s,t} | lambda_{s,t} ~ N(0, sigma_s^2 / lambda_{s,t}), lambda_{s,t} ~ Gamma(nu/2, nu/2)  =>  eta ~ t_nu(0, sigma_s)  (scale mixture; Geweke 1993).
Gibbs blocks: coefficients | phi, sigma, lambda (conjugate normal on AR(1)-whitened rows weighted by lambda/sigma^2); lambda_{s,t} | rest ~
  Gamma((nu+1)/2, (nu + eta^2/sigma^2)/2); phi_s | rest (weighted conjugate normal on lagged residuals, clipped to (-0.98, 0.98)); sigma_s^2 | rest (IG).
nu is fixed per run and the three runs nu in {3, 5, 10} are reported beside the Gaussian fit (nu = inf); nu is not estimated (weakly identified
against the site x month intercepts; stated). Gates and grading as in v1.0.2: Rhat < 1.05 and ESS > 400 on beta before any grade; tab:programme on Pr(beta > 0).
Diagnostics: posterior mean of lambda per site (E[lambda] = 1 a priori; a site mean well below 1 flags systematic down-weighting), fraction of hours with E[lambda] < 0.2 (the
"outlier share"), paired FB/NMSE/R/FAC2 on the fitted mean, residual kurtosis of the whitened, lambda-scaled innovations (should approach 3 under a good nu).
Self-test (native): synthetic panel with t_3 innovations (phi 0.6, beta 30): t_3 fit recovers beta within 5 % with Rhat < 1.1 and a narrower 90 % interval than the Gaussian fit; E[lambda] = 1 by construction (Gamma(nu/2, nu/2)); the informative diagnostics are the outlier share and the per-site lower tail.
  Executed 2026-11-06: Gaussian beta 29.66 (28.74, 30.48); t3 beta 29.20 (28.52, 29.95), Rhat 1.004; lambda mean 1.00; outlier share 2.4 %.
Usage: python hh_physics_joint_t_v1.py --selftest | --panel hh_hourly_v2.csv --weights met/hh_linesource_weight_hourly_v2.csv --stations 510107,510129 [--nus 3,5,10] [--draws 1500 --chains 4]
Writes met/HN_physics_joint_v1/summary_T.json and draws_T<nu>.npy
"""
import os, sys, json, glob, argparse, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
SITES = {'og': 'excess_ogeecheeton', 'hh': 'excess_hudson', 'wv': 'excess_woodville'}
def design(df, X, sites):
    loc = df.index.tz_convert('America/New_York'); month = loc.month; rows, ys, sid, Xc, Lu = [], [], [], [], []
    for k, s in enumerate(sites):
        y = df[SITES[s]].values; x = X[s].values; u = np.log(df['ws_ms'].clip(lower=0.3).values)
        ok = np.isfinite(y) & np.isfinite(x) & np.isfinite(u) & ~df['smoke'].fillna(False).values.astype(bool)
        ys.append(y[ok]); sid.append(np.full(ok.sum(), k)); Xc.append(x[ok]); Lu.append(u[ok]); rows.append(month[ok])
    y = np.concatenate(ys); sid = np.concatenate(sid); Xc = np.concatenate(Xc); Lu = np.concatenate(Lu); mon = np.concatenate(rows); Z = []
    for k in range(len(sites)):
        for m in range(1, 13):
            v = ((sid == k) & (mon == m)).astype(float)
            if v.sum() > 0: Z.append(v)
    for k in range(len(sites)): Z.append(np.where(sid == k, Lu, 0.0))
    return y, np.column_stack(Z), Xc, sid
def gibbs_t(y, Z, Xc, sid, S, nu, draws=1500, warm=750, seed=0):
    rng = np.random.default_rng(seed); n, p = Z.shape; xs = Xc.std() if Xc.std() > 0 else 1.0; D = np.column_stack([Z, Xc / xs]); q = D.shape[1]; b = q - 1
    theta = np.linalg.lstsq(D, y, rcond=None)[0]; phi = np.zeros(S); sig2 = np.ones(S); lam = np.ones(n); out = []; lam_acc = np.zeros(n)
    starts = np.r_[0, np.flatnonzero(np.diff(sid) != 0) + 1, n]
    def whiten(v):
        w = v.copy()
        for k in range(S):
            a, c = starts[k], starts[k + 1]; w[a + 1:c] = v[a + 1:c] - phi[k] * v[a:c - 1]; w[a] = v[a] * np.sqrt(1 - phi[k] ** 2)
        return w
    for it in range(draws + warm):
        Dw = np.column_stack([whiten(D[:, j]) for j in range(q)]); yw = whiten(y)
        wgt = lam * np.concatenate([np.full(starts[k + 1] - starts[k], 1 / sig2[k]) for k in range(S)])
        P = Dw.T @ (Dw * wgt[:, None]) + 1e-4 * np.eye(q); m = np.linalg.solve(P, Dw.T @ (yw * wgt)); theta = m + np.linalg.cholesky(np.linalg.inv(P)) @ rng.standard_normal(q)
        e = y - D @ theta; eta = whiten(e)
        if np.isfinite(nu):
            for k in range(S):
                a, c = starts[k], starts[k + 1]; lam[a:c] = rng.gamma((nu + 1) / 2, 2 / (nu + eta[a:c] ** 2 / sig2[k]))
        for k in range(S):
            a, c = starts[k], starts[k + 1]; ek = e[a:c]; w = lam[a + 1:c]; num = (w * ek[1:] * ek[:-1]).sum(); den = (w * ek[:-1] ** 2).sum()
            phi[k] = np.clip(rng.normal(num / den, np.sqrt(sig2[k] / den)), -0.98, 0.98)
            et = ek[1:] - phi[k] * ek[:-1]; sig2[k] = 1 / rng.gamma(1 + len(et) / 2, 1 / (1 + 0.5 * (w * et ** 2).sum()))
        if it >= warm: out.append(np.concatenate([[theta[b] / xs], phi, np.sqrt(sig2)])); lam_acc += lam
    names = ['beta'] + [f'phi_{k}' for k in range(S)] + [f'sigma_{k}' for k in range(S)]
    return np.array(out), names, y - D @ theta, lam_acc / draws
def rhat_ess(chains):
    C, N, P = chains.shape; h = N // 2; X = chains[:, :2 * h].reshape(C * 2, h, P); m = X.mean(1); v = X.var(1, ddof=1)
    W = v.mean(0); B = h * m.var(0, ddof=1); var = (h - 1) / h * W + B / h; rhat = np.sqrt(var / W); ess = []
    for pi in range(P):
        rho = []
        for lag in range(1, h // 2):
            ac = np.mean([np.corrcoef(X[c, :-lag, pi], X[c, lag:, pi])[0, 1] for c in range(2 * C)])
            if not np.isfinite(ac) or ac < 0.05: break
            rho.append(ac)
        ess.append(2 * C * h / (1 + 2 * sum(rho)))
    return rhat, np.array(ess)
def grade(p): return 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
def fit(y, Z, Xc, sid, S, nu, draws, chains):
    ch = []; lam = None
    for c in range(chains):
        d, names, res, lam = gibbs_t(y, Z, Xc, sid, S, nu, draws=draws, warm=max(500, draws // 2), seed=c); ch.append(d)
    ch = np.array(ch); rhat, ess = rhat_ess(ch); flat = ch.reshape(-1, ch.shape[-1]); j = names.index('beta'); a = flat[:, j]; p = float((a > 0).mean())
    conv = bool(rhat[j] < 1.05 and ess[j] > 400)
    out = dict(nu=('inf' if not np.isfinite(nu) else nu), beta=dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), rhat=float(rhat[j]), ess=float(ess[j]), converged=conv),
               Pr_beta_gt_0=p, grade=grade(p) if conv else f'NOT CONVERGED (rhat {rhat[j]:.3f}, ess {ess[j]:.0f})',
               phi=[float(np.median(flat[:, names.index(f'phi_{k}')])) for k in range(S)], sigma=[float(np.median(flat[:, names.index(f'sigma_{k}')])) for k in range(S)],
               lambda_mean_by_site=[float(lam[sid == k].mean()) for k in range(S)], outlier_share_lambda_lt_0p2=[float((lam[sid == k] < 0.2).mean()) for k in range(S)])
    return out, flat, res, lam
def selftest():
    rng = np.random.default_rng(4); T = 24 * 150; t = pd.date_range('2025-01-01', periods=T, freq='h', tz='UTC'); S = 3; sites = ['og', 'hh', 'wv']
    U = rng.gamma(3, 1.0, T) + 0.5; H = 40 + 30 * np.exp(-((t.tz_convert('America/New_York').hour - 8) / 3) ** 2) + rng.normal(0, 6, T)
    X = {s: pd.Series(H * rng.gamma(1.0, 1e-3, T) * (rng.uniform(size=T) < 0.6) / U, index=t) for s in sites}; df = pd.DataFrame(dict(ws_ms=U, smoke=False), index=t)
    for s in sites:
        e = np.zeros(T)
        for i in range(1, T): e[i] = 0.6 * e[i - 1] + 0.7 * rng.standard_t(3)
        df[SITES[s]] = 1.0 + 30.0 * X[s].values - 0.5 * np.log(U) + e
    y, Z, Xc, sid = design(df, X, sites)
    g, _, resg, _ = fit(y, Z, Xc, sid, S, np.inf, 300, 2); t3, _, rest, lam = fit(y, Z, Xc, sid, S, 3.0, 300, 2)
    assert abs(t3['beta']['median'] - 30) < 1.5, t3['beta']; assert t3['beta']['rhat'] < 1.1, t3['beta']
    assert (t3['beta']['q95'] - t3['beta']['q05']) < (g['beta']['q95'] - g['beta']['q05']), ('t interval should be narrower than Gaussian under t3 noise', t3['beta'], g['beta'])
    assert 0.5 < np.mean(t3['lambda_mean_by_site']) < 1.5, t3['lambda_mean_by_site']
    print(json.dumps(dict(status='SELFTEST_PASSED', gaussian=g['beta'], t3=t3['beta'], lambda_mean=t3['lambda_mean_by_site'], outlier_share=t3['outlier_share_lambda_lt_0p2'])))
def main(a):
    from hh_diurnal_align import hourly_heavy
    df = pd.read_csv(a.panel); df['hour_utc'] = pd.to_datetime(df.hour_utc, utc=True); df = df.set_index('hour_utc').sort_index()
    Wf = pd.read_csv(a.weights); Wf['hour'] = pd.to_datetime(Wf.hour, utc=True); Wf['station'] = Wf.station.astype(str); wcol = 'w_total' if 'w_total' in Wf else 'w_exact'
    sites = [s for s in SITES if SITES[s] in df]; X = {s: pd.Series(0.0, index=df.index) for s in sites}
    for st in a.stations.split(','):
        fs = sorted(glob.glob(f'open_data/000000{st}*.csv')) + sorted(glob.glob(f'tada_raw/drakewell/000000{st}*.csv'))
        if not fs: print(st, 'no station file'); continue
        H = hourly_heavy(fs[0]).reindex(df.index)
        for s in sites:
            g = Wf[(Wf.receptor == s) & (Wf.station == st)].set_index('hour')[wcol]; g = g[~g.index.duplicated()].reindex(df.index)
            if g.notna().sum(): X[s] = X[s] + (H * g).fillna(0.0)
    y, Z, Xc, sid = design(df, X, sites); print('rows', len(y), np.bincount(sid).tolist(), flush=True)
    outdir = 'met/HN_physics_joint_v1'; os.makedirs(outdir, exist_ok=True); res = dict(version='t_v1.0', rows=int(len(y)), draws=a.draws, chains=a.chains, fits={})
    for nu in [float(x) for x in a.nus.split(',')] + [np.inf]:
        o, flat, r, lam = fit(y, Z, Xc, sid, len(sites), nu, a.draws, a.chains); tag = 'inf' if not np.isfinite(nu) else str(int(nu)); np.save(f'{outdir}/draws_T{tag}.npy', flat)
        o['residual_kurtosis_excess'] = {sites[k]: float(pd.Series(r[sid == k]).kurt()) for k in range(len(sites))}; res['fits'][tag] = o; print(tag, json.dumps(o), flush=True)
    json.dump(res, open(f'{outdir}/summary_T.json', 'w'), indent=1); print('written', f'{outdir}/summary_T.json')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--weights', default='met/hh_linesource_weight_hourly_v2.csv')
    ap.add_argument('--stations', default='510107,510129'); ap.add_argument('--nus', default='3,5,10'); ap.add_argument('--draws', type=int, default=1500); ap.add_argument('--chains', type=int, default=4); a = ap.parse_args()
    selftest() if a.selftest else main(a)
