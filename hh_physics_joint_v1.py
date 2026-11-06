"""hh_physics_joint_v1.py v1.0.2 -- lane HN, CEAR v1.0.39, 2026-11-06 00:55 CST (01:55 ET). Changes from v1.0.1 (HN-M59, HN-M62):
  (a) hour_utc in residuals.csv is written as datetime (v1.0.1 used asi8, which on a microsecond-resolution index was read back as 1970 dates).
  (b) --unconstrained fits M0: the same model with NO sign constraint on beta. Under the beta >= 0 prior Pr(beta > 0) = 1 by construction, so the
      tab:programme grade must be read from M0; M1 (constrained) remains the physics-prior estimate and is reported beside it.
  (c) summary.json also records mean and sd of X per site so beta can be converted to a mean contribution in ug m^-3 (beta * mean X).
v1.0.1: residual hours carried from design(); paired FB/NMSE/R/FAC2; sign constraint on the whole beta block.
v1.0: X_{s,t} = sum_r H_r(t) * w_total_{s,r}(t) (hh_linesource_weight v0.2; H allocated, flagged). M1: y = a_{s,m} + beta X + g_s log U + AR(1) errors.
M2: beta_s ~ N(beta, tau^2). Gibbs, 4 chains, split-Rhat and bulk ESS; graded only if Rhat < 1.05 and ESS > 400. Residuals written for HN-M47.
Usage: python hh_physics_joint_v1.py --selftest | [--unconstrained] --panel hh_hourly_v2.csv --weights met/hh_linesource_weight_hourly_v2.csv --stations 510107,510129 [--draws 1500 --chains 4] [--tag M0]
"""
import os, sys, json, glob, argparse, numpy as np, pandas as pd
SITES = {'og': 'excess_ogeecheeton', 'hh': 'excess_hudson', 'wv': 'excess_woodville'}
def design(df, X, sites):
    loc = df.index.tz_convert('America/New_York'); month = loc.month
    rows, ys, sid, Xc, Lu, hrs = [], [], [], [], [], []
    for k, s in enumerate(sites):
        y = df[SITES[s]].values; x = X[s].values; u = np.log(df['ws_ms'].clip(lower=0.3).values)
        ok = np.isfinite(y) & np.isfinite(x) & np.isfinite(u) & ~df['smoke'].fillna(False).values.astype(bool)
        ys.append(y[ok]); sid.append(np.full(ok.sum(), k)); Xc.append(x[ok]); Lu.append(u[ok]); rows.append(month[ok]); hrs.append(df.index[ok])
    y = np.concatenate(ys); sid = np.concatenate(sid); Xc = np.concatenate(Xc); Lu = np.concatenate(Lu); mon = np.concatenate(rows)
    hrs = pd.DatetimeIndex(np.concatenate([h.tz_convert('UTC').tz_localize(None).values.astype('datetime64[ns]') for h in hrs])).tz_localize('UTC')
    cols = []; Z = []
    for k in range(len(sites)):
        for m in range(1, 13):
            v = ((sid == k) & (mon == m)).astype(float)
            if v.sum() > 0: Z.append(v); cols.append(f'a_{sites[k]}_m{m}')
    for k in range(len(sites)): Z.append(np.where(sid == k, Lu, 0.0)); cols.append(f'g_{sites[k]}')
    return y, np.column_stack(Z), Xc, sid, cols, hrs
def gibbs(y, Z, Xc, sid, S, draws=2000, warm=1000, seed=0, hier=False, tau0=1.0, constrain=True):
    rng = np.random.default_rng(seed); n, p = Z.shape; xs = Xc.std() if Xc.std() > 0 else 1.0; Xs = Xc / xs
    D = np.column_stack([Z] + ([np.where(sid == k, Xs, 0.0) for k in range(S)] if hier else [Xs])); q = D.shape[1]; bidx = list(range(p, q))
    theta = np.linalg.lstsq(D, y, rcond=None)[0]; phi = np.zeros(S); sig2 = np.ones(S); mu_b = 0.0; tau2 = tau0 ** 2; out = []
    starts = np.r_[0, np.flatnonzero(np.diff(sid) != 0) + 1, n]
    def whiten(v):
        w = v.copy()
        for k in range(S):
            a, b = starts[k], starts[k + 1]; w[a + 1:b] = v[a + 1:b] - phi[k] * v[a:b - 1]; w[a] = v[a] * np.sqrt(1 - phi[k] ** 2)
        return w
    for it in range(draws + warm):
        Dw = np.column_stack([whiten(D[:, j]) for j in range(q)]); yw = whiten(y); wgt = np.concatenate([np.full(starts[k + 1] - starts[k], 1 / sig2[k]) for k in range(S)])
        prior_prec = np.full(q, 1e-4); prior_mean = np.zeros(q)
        if hier: prior_prec[bidx] = 1 / tau2; prior_mean[bidx] = mu_b
        P = Dw.T @ (Dw * wgt[:, None]) + np.diag(prior_prec); m = np.linalg.solve(P, Dw.T @ (yw * wgt) + prior_prec * prior_mean)
        L = np.linalg.cholesky(np.linalg.inv(P)); theta = m + L @ rng.standard_normal(q)
        if constrain:
            for j in bidx:
                tries = 0
                while theta[j] < 0 and tries < 50: theta = m + L @ rng.standard_normal(q); tries += 1
            theta[bidx] = np.abs(theta[bidx])
        if hier:
            b = theta[bidx]; v = 1 / (S / tau2 + 1e-4); mu_b = rng.normal(v * b.sum() / tau2, np.sqrt(v)); tau2 = 1 / rng.gamma(1 + S / 2, 1 / (1 * tau0 ** 2 + 0.5 * ((b - mu_b) ** 2).sum()))
        e = y - D @ theta
        for k in range(S):
            a, b_ = starts[k], starts[k + 1]; ek = e[a:b_]; num = (ek[1:] * ek[:-1]).sum(); den = (ek[:-1] ** 2).sum()
            phi[k] = np.clip(rng.normal(num / den, np.sqrt(sig2[k] / den)), -0.98, 0.98)
            eta = ek[1:] - phi[k] * ek[:-1]; sig2[k] = 1 / rng.gamma(1 + len(eta) / 2, 1 / (1 + 0.5 * (eta ** 2).sum()))
        if it >= warm: out.append(np.concatenate([theta[bidx] / xs, phi, np.sqrt(sig2), [mu_b / xs, np.sqrt(tau2) / xs] if hier else []]))
    names = ([f'beta_{k}' for k in range(S)] if hier else ['beta']) + [f'phi_{k}' for k in range(S)] + [f'sigma_{k}' for k in range(S)] + (['beta_mu', 'tau'] if hier else [])
    return np.array(out), names, y - D @ theta, sid
def rhat_ess(chains):
    C, N, P = chains.shape; h = N // 2; X = chains[:, :2 * h].reshape(C * 2, h, P); m = X.mean(1); v = X.var(1, ddof=1)
    W = v.mean(0); B = h * m.var(0, ddof=1); var = (h - 1) / h * W + B / h; rhat = np.sqrt(var / W); ess = []
    for pidx in range(P):
        rho = []
        for lag in range(1, h // 2):
            ac = np.mean([np.corrcoef(X[c, :-lag, pidx], X[c, lag:, pidx])[0, 1] for c in range(2 * C)])
            if not np.isfinite(ac) or ac < 0.05: break
            rho.append(ac)
        ess.append(2 * C * h / (1 + 2 * sum(rho)))
    return rhat, np.array(ess)
def run(y, Z, Xc, sid, S, draws, chains, hier, constrain=True):
    ch = []; res = None
    for c in range(chains):
        d, names, res, _ = gibbs(y, Z, Xc, sid, S, draws=draws, warm=max(500, draws // 2), seed=c, hier=hier, constrain=constrain); ch.append(d)
    ch = np.array(ch); rhat, ess = rhat_ess(ch); flat = ch.reshape(-1, ch.shape[-1]); summ = {}
    for j, nm in enumerate(names):
        a = flat[:, j]; summ[nm] = dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), rhat=float(rhat[j]), ess=float(ess[j]), converged=bool(rhat[j] < 1.05 and ess[j] > 400))
    return summ, flat, names, res
def grade(p): return 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')
def paired_measures(y, fit):
    m = (y > 0) & (fit > 0); den = 0.5 * (y.mean() + fit.mean())
    return dict(FB=float((y.mean() - fit.mean()) / den) if den else None, NMSE=float(((y - fit) ** 2).mean() / (y.mean() * fit.mean())) if y.mean() * fit.mean() > 0 else None,
                R=float(np.corrcoef(y, fit)[0, 1]), FAC2_positive_pairs=float(((fit[m] / y[m] >= 0.5) & (fit[m] / y[m] <= 2)).mean()) if m.sum() else None, n_positive_pairs=int(m.sum()),
                note='Heist et al. 2013 s.3 measures on the fitted mean (last sweep) vs excess, paired by hour and receptor; FAC2 over hours where both are positive because excess can be negative')
def selftest():
    rng = np.random.default_rng(2); T = 24 * 200; t = pd.date_range('2025-01-01', periods=T, freq='h', tz='UTC'); S = 3; sites = ['og', 'hh', 'wv']
    U = rng.gamma(3, 1.0, T) + 0.5; U[rng.choice(T, 50, replace=False)] = np.nan; H = 40 + 30 * np.exp(-((t.tz_convert('America/New_York').hour - 8) / 3) ** 2) + rng.normal(0, 6, T)
    w = {s: rng.gamma(1.0, 1e-3, T) * (rng.uniform(size=T) < 0.6) / np.nan_to_num(U, nan=1.0) for s in sites}; X = {s: pd.Series(H * w[s], index=t) for s in sites}
    df = pd.DataFrame(dict(ws_ms=U, smoke=False), index=t)
    for s in sites:
        e = np.zeros(T)
        for i in range(1, T): e[i] = 0.6 * e[i - 1] + rng.normal(0, 0.7)
        df[SITES[s]] = 1.0 + 30.0 * X[s].values - 0.5 * np.log(np.nan_to_num(U, nan=1.0)) + e
    y, Z, Xc, sid, cols, hrs = design(df, X, sites); assert len(hrs) == len(y) == 3 * (T - 50) and hrs.min().year == 2025, (len(hrs), len(y), hrs.min())
    summ, flat, names, res = run(y, Z, Xc, sid, S, draws=600, chains=3, hier=False)
    b = summ['beta']; assert b['q05'] < 30.0 < b['q95'], b; assert b['rhat'] < 1.1, b; assert all(0.4 < summ[f'phi_{k}']['median'] < 0.8 for k in range(S)), summ
    s0, f0, n0, _ = run(y, Z, Xc, sid, S, draws=200, chains=2, hier=False, constrain=False); assert s0['beta']['q05'] < 30.0 < s0['beta']['q95'], s0['beta']
    pm = paired_measures(y, y - res); assert pm['R'] > 0.5, pm
    print(json.dumps(dict(status='SELFTEST_PASSED', beta=b, beta_unconstrained=s0['beta'], phi=[summ[f'phi_{k}']['median'] for k in range(S)], n=int(len(y)), paired=pm)))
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
            g = Wf[(Wf.receptor == s) & (Wf.station == st)].set_index('hour')[wcol]; g = g[~g.index.duplicated()].reindex(df.index)
            if g.notna().sum() == 0: print('no weights for', s, st); continue
            X[s] = X[s] + (H * g).fillna(0.0); used.append((s, st))
    print('design pairs:', used); y, Z, Xc, sid, cols, hrs = design(df, X, sites); print('rows', len(y), 'per site', np.bincount(sid).tolist(), 'X nonzero share %.3f' % float((Xc > 0).mean()))
    outdir = 'met/HN_physics_joint_v1'; os.makedirs(outdir, exist_ok=True); tag0 = a.tag
    out = {'version': 'v1.0.2', 'constrained': not a.unconstrained, 'sites': sites, 'rows': int(len(y)), 'per_site': np.bincount(sid).tolist(), 'weights_file': a.weights, 'weight_col': wcol, 'stations': used, 'draws': a.draws, 'chains': a.chains,
           'X_by_site': {sites[k]: dict(mean=float(Xc[sid == k].mean()), sd=float(Xc[sid == k].std()), share_positive=float((Xc[sid == k] > 0).mean())) for k in range(len(sites))},
           'H_flag': 'allocated hourly heavy count (hourly volume x daily class share); not observed'}
    for hier, tag in ((False, f'{tag0}1'), (True, f'{tag0}2')):
        summ, flat, names, res = run(y, Z, Xc, sid, len(sites), a.draws, a.chains, hier, constrain=not a.unconstrained); np.save(f'{outdir}/draws_{tag}.npy', flat)
        bcols = [n for n in names if n.startswith('beta')]; pr = {n: float((flat[:, names.index(n)] > 0).mean()) for n in bcols}; conv = all(summ[n]['converged'] for n in bcols)
        out[tag] = dict(summary=summ, Pr_beta_gt_0=pr, grade={n: (grade(p) if conv else f'NOT CONVERGED (rhat {summ[n]["rhat"]:.3f}, ess {summ[n]["ess"]:.0f})') for n, p in pr.items()},
                        grade_note='under the beta >= 0 prior Pr(beta > 0) is 1 by construction; read the grade from the unconstrained run (--unconstrained, tag M0)' if not a.unconstrained else 'unconstrained: Pr(beta > 0) is a posterior statement')
        out[tag]['mean_contribution_ug_m3'] = {sites[k]: float(summ[bcols[min(k, len(bcols) - 1)] if hier else 'beta']['median'] * out['X_by_site'][sites[k]]['mean']) for k in range(len(sites))}
        if hier and conv:
            bi = {s: names.index(f'beta_{k}') for k, s in enumerate(sites)}
            if 'hh' in bi and 'og' in bi: out[tag]['Pr_beta_hh_gt_og'] = float((flat[:, bi['hh']] > flat[:, bi['og']]).mean())
            if 'hh' in bi and 'wv' in bi: out[tag]['Pr_beta_hh_gt_wv'] = float((flat[:, bi['hh']] > flat[:, bi['wv']]).mean())
        if not hier:
            pd.DataFrame(dict(site=[sites[k] for k in sid], hour_utc=hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), resid=res)).to_csv(f'{outdir}/residuals{"" if tag0 == "M" else "_" + tag0}.csv', index=False)
            out['residual_kurtosis_excess'] = {sites[k]: float(pd.Series(res[sid == k]).kurt()) for k in range(len(sites))}
            out['residual_acf'] = {sites[k]: {f'lag{L}': float(np.corrcoef(res[sid == k][:-L], res[sid == k][L:])[0, 1]) for L in (1, 2, 24)} for k in range(len(sites))}
            out['posterior_predictive_paired'] = paired_measures(y, y - res)
        print(tag, json.dumps({k: v for k, v in out[tag].items() if k != 'summary'}), json.dumps({n: summ[n] for n in bcols}))
    json.dump(out, open(f'{outdir}/summary{"" if tag0 == "M" else "_" + tag0}.json', 'w'), indent=1); print('written', f'{outdir}/summary{"" if tag0 == "M" else "_" + tag0}.json')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--unconstrained', action='store_true'); ap.add_argument('--tag', default=None); ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--weights', default='met/hh_linesource_weight_hourly_v2.csv')
    ap.add_argument('--stations', default='510107,510129'); ap.add_argument('--draws', type=int, default=1500); ap.add_argument('--chains', type=int, default=4); a = ap.parse_args()
    if a.tag is None: a.tag = 'U' if a.unconstrained else 'M'
    selftest() if a.selftest else main(a)
