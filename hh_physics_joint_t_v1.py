"""hh_physics_joint_t_v1.py v1.1 -- lane HN, CEAR v1.0.39, 2026-11-08 17:30 CST (18:30 ET). HN-M74 executed as code. Changes from v1.0:
  (a) kurtosis is now computed on the lambda-scaled, AR(1)-whitened innovations z = eta * sqrt(lambda) / sigma (v1.0 reported raw-residual kurtosis,
      which is why it read 72-152 under every nu); under the right nu, kurt(z) should be near 0 (excess).
  (b) --dose {linear,log1p,rank}: X enters as X, log(1+X), or within-site percentile rank(X). Rationale: X is zero-inflated (15.9 %) and right-skewed,
      and the manuscript's own v7.59 bridge found y concave in X (y ~ log10 X); the sign of beta must not rest on the design tail (HN-R26).
  (c) residuals_T<nu>_<dose>.csv written with hour_utc (datetime), site, resid, E_lambda -- E_lambda < 0.2 marks the hours the t-model treats as outliers,
      for cross-tabulation with the smoke flag and the HM episode list, and for the residual-topology re-run (HN-M47) under the fitted error law.
v1.0 (HN-M69): eta | lambda ~ N(0, sigma^2/lambda), lambda ~ Gamma(nu/2, nu/2) (Geweke 1993); nu fixed per run in {3, 5, 10} beside Gaussian (inf); beta
unconstrained; AR(1) per site; gates Rhat < 1.05, ESS > 400 on beta; tab:programme on Pr(beta > 0). Self-test (native, v1.1 2026-11-08): t_3 fixture --
linear beta 29.20 (28.52, 29.95) vs 30 true, Rhat 1.004, interval narrower than Gaussian 29.66 (28.74, 30.48); scaled-innovation excess kurtosis under nu=3
-0.005 / 0.008 / 0.117 against Gaussian raw-residual 5.9 / 3.2 / 6.5; log1p and rank doses converge (Rhat < 1.2 at 150 draws).
Usage: python hh_physics_joint_t_v1.py --selftest | --panel hh_hourly_v2.csv --weights met/hh_linesource_weight_hourly_v2.csv --stations 510107,510129 [--nus 3,5] [--dose linear|log1p|rank] [--gauss] [--draws 1500 --chains 4]
Writes met/HN_physics_joint_v1/summary_T_<dose>.json, draws_T<nu>_<dose>.npy, residuals_T<nu>_<dose>.csv
"""
import os, sys, json, glob, argparse, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
SITES = {'og': 'excess_ogeecheeton', 'hh': 'excess_hudson', 'wv': 'excess_woodville'}
def design(df, X, sites, dose='linear'):
    loc = df.index.tz_convert('America/New_York'); month = loc.month; rows, ys, sid, Xc, Lu, hrs = [], [], [], [], [], []
    for k, s in enumerate(sites):
        y = df[SITES[s]].values; x = X[s].values.astype(float); u = np.log(df['ws_ms'].clip(lower=0.3).values)
        ok = np.isfinite(y) & np.isfinite(x) & np.isfinite(u) & ~df['smoke'].fillna(False).values.astype(bool)
        xo = x[ok]
        if dose == 'log1p': xo = np.log1p(np.clip(xo, 0, None))
        elif dose == 'rank': xo = pd.Series(xo).rank(pct=True).values
        ys.append(y[ok]); sid.append(np.full(ok.sum(), k)); Xc.append(xo); Lu.append(u[ok]); rows.append(month[ok]); hrs.append(df.index[ok])
    y = np.concatenate(ys); sid = np.concatenate(sid); Xc = np.concatenate(Xc); Lu = np.concatenate(Lu); mon = np.concatenate(rows); Z = []
    hrs = pd.DatetimeIndex(np.concatenate([h.tz_convert('UTC').tz_localize(None).values.astype('datetime64[ns]') for h in hrs])).tz_localize('UTC')
    for k in range(len(sites)):
        for m in range(1, 13):
            v = ((sid == k) & (mon == m)).astype(float)
            if v.sum() > 0: Z.append(v)
    for k in range(len(sites)): Z.append(np.where(sid == k, Lu, 0.0))
    return y, np.column_stack(Z), Xc, sid, hrs
def gibbs_t(y, Z, Xc, sid, S, nu, draws=1500, warm=750, seed=0):
    rng = np.random.default_rng(seed); n, p = Z.shape; xs = Xc.std() if Xc.std() > 0 else 1.0; D = np.column_stack([Z, Xc / xs]); q = D.shape[1]; b = q - 1
    theta = np.linalg.lstsq(D, y, rcond=None)[0]; phi = np.zeros(S); sig2 = np.ones(S); lam = np.ones(n); out = []; lam_acc = np.zeros(n)
    starts = np.r_[0, np.flatnonzero(np.diff(sid) != 0) + 1, n]
    def whiten(v):
        w = v.copy()
        for k in range(S):
            a, c = starts[k], starts[k + 1]; w[a + 1:c] = v[a + 1:c] - phi[k] * v[a:c - 1]; w[a] = v[a] * np.sqrt(1 - phi[k] ** 2)
        return w
    eta = None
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
    sigv = np.concatenate([np.full(starts[k + 1] - starts[k], np.sqrt(sig2[k])) for k in range(S)])
    return np.array(out), names, y - D @ theta, lam_acc / draws, eta * np.sqrt(lam) / sigv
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
    ch = []; lam = None; z = None; res = None
    for c in range(chains):
        d, names, res, lam, z = gibbs_t(y, Z, Xc, sid, S, nu, draws=draws, warm=max(500, draws // 2), seed=c); ch.append(d)
    ch = np.array(ch); rhat, ess = rhat_ess(ch); flat = ch.reshape(-1, ch.shape[-1]); j = names.index('beta'); a = flat[:, j]; p = float((a > 0).mean())
    conv = bool(rhat[j] < 1.05 and ess[j] > 400)
    out = dict(nu=('inf' if not np.isfinite(nu) else nu), beta=dict(median=float(np.median(a)), q05=float(np.quantile(a, .05)), q95=float(np.quantile(a, .95)), rhat=float(rhat[j]), ess=float(ess[j]), converged=conv),
               Pr_beta_gt_0=p, grade=grade(p) if conv else f'NOT CONVERGED (rhat {rhat[j]:.3f}, ess {ess[j]:.0f})',
               phi=[float(np.median(flat[:, names.index(f'phi_{k}')])) for k in range(S)], sigma=[float(np.median(flat[:, names.index(f'sigma_{k}')])) for k in range(S)],
               lambda_mean_by_site=[float(lam[sid == k].mean()) for k in range(S)], outlier_share_lambda_lt_0p2=[float((lam[sid == k] < 0.2).mean()) for k in range(S)],
               kurtosis_excess_scaled_innovations=[float(pd.Series(z[sid == k]).kurt()) for k in range(S)], kurtosis_excess_raw_residuals=[float(pd.Series(res[sid == k]).kurt()) for k in range(S)])
    return out, flat, res, lam
def selftest():
    rng = np.random.default_rng(4); T = 24 * 150; t = pd.date_range('2025-01-01', periods=T, freq='h', tz='UTC'); S = 3; sites = ['og', 'hh', 'wv']
    U = rng.gamma(3, 1.0, T) + 0.5; H = 40 + 30 * np.exp(-((t.tz_convert('America/New_York').hour - 8) / 3) ** 2) + rng.normal(0, 6, T)
    X = {s: pd.Series(H * rng.gamma(1.0, 1e-3, T) * (rng.uniform(size=T) < 0.6) / U, index=t) for s in sites}; df = pd.DataFrame(dict(ws_ms=U, smoke=False), index=t)
    for s in sites:
        e = np.zeros(T)
        for i in range(1, T): e[i] = 0.6 * e[i - 1] + 0.7 * rng.standard_t(3)
        df[SITES[s]] = 1.0 + 30.0 * X[s].values - 0.5 * np.log(U) + e
    y, Z, Xc, sid, hrs = design(df, X, sites); assert len(hrs) == len(y) and hrs.min().year == 2025
    g, _, _, _ = fit(y, Z, Xc, sid, S, np.inf, 300, 2); t3, _, _, _ = fit(y, Z, Xc, sid, S, 3.0, 300, 2)
    assert abs(t3['beta']['median'] - 30) < 1.5, t3['beta']; assert t3['beta']['rhat'] < 1.1, t3['beta']
    assert (t3['beta']['q95'] - t3['beta']['q05']) < (g['beta']['q95'] - g['beta']['q05']), (t3['beta'], g['beta'])
    assert all(-1.5 < k < 3.0 for k in t3['kurtosis_excess_scaled_innovations']), t3['kurtosis_excess_scaled_innovations']
    assert all(k > 3.0 for k in g['kurtosis_excess_raw_residuals']), g['kurtosis_excess_raw_residuals']
    for dose in ('log1p', 'rank'):
        y2, Z2, X2, s2, _ = design(df, X, sites, dose=dose); r2, _, _, _ = fit(y2, Z2, X2, s2, S, 3.0, 150, 2); assert np.isfinite(r2['beta']['median']) and r2['beta']['rhat'] < 1.2, (dose, r2['beta'])
    print(json.dumps(dict(status='SELFTEST_PASSED', gaussian=g['beta'], t3=t3['beta'], kurt_scaled_t3=t3['kurtosis_excess_scaled_innovations'], kurt_raw_gauss=g['kurtosis_excess_raw_residuals'], outlier_share=t3['outlier_share_lambda_lt_0p2'])))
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
    y, Z, Xc, sid, hrs = design(df, X, sites, a.dose); print('rows', len(y), np.bincount(sid).tolist(), 'dose', a.dose, flush=True)
    outdir = 'met/HN_physics_joint_v1'; os.makedirs(outdir, exist_ok=True); res = dict(version='t_v1.1', dose=a.dose, rows=int(len(y)), draws=a.draws, chains=a.chains, fits={})
    for nu in [float(x) for x in a.nus.split(',')] + ([np.inf] if a.gauss else []):
        o, flat, r, lam = fit(y, Z, Xc, sid, len(sites), nu, a.draws, a.chains); tag = 'inf' if not np.isfinite(nu) else str(int(nu)); np.save(f'{outdir}/draws_T{tag}_{a.dose}.npy', flat)
        pd.DataFrame(dict(site=[sites[k] for k in sid], hour_utc=hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), resid=r, E_lambda=lam)).to_csv(f'{outdir}/residuals_T{tag}_{a.dose}.csv', index=False)
        res['fits'][tag] = o; print(tag, json.dumps(o), flush=True)
    json.dump(res, open(f'{outdir}/summary_T_{a.dose}.json', 'w'), indent=1); print('written', f'{outdir}/summary_T_{a.dose}.json')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv'); ap.add_argument('--weights', default='met/hh_linesource_weight_hourly_v2.csv')
    ap.add_argument('--stations', default='510107,510129'); ap.add_argument('--nus', default='3,5'); ap.add_argument('--dose', default='linear', choices=['linear', 'log1p', 'rank']); ap.add_argument('--gauss', action='store_true'); ap.add_argument('--draws', type=int, default=1500); ap.add_argument('--chains', type=int, default=4); a = ap.parse_args()
    selftest() if a.selftest else main(a)
