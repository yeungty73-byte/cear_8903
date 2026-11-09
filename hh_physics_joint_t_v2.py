"""hh_physics_joint_t_v2.py v2.0 -- lane HN, CEAR v1.0.40, 2026-11-08 (HN31). Executes HN-M83/M84/M85/M89 as code; supersedes t_v1.1 for inference.
Model (per site s, hourly clock t, retained rows only):
  y_{s,t} = mu_{s,month(t)} + gamma_s log U_t + beta X_{s,t} + e_{s,t},   e_{s,t} = phi_s e_{s,t-1} + eta_{s,t}  (hourly AR(1), |phi_s| < 1)
  eta | lambda ~ N(0, sigma_s^2 / lambda),  lambda ~ Gamma(nu/2, nu/2)  (Geweke 1993 scale mixture), nu fixed per run; nu = inf -> Gaussian.
Fix 1 (HN-M83, gap-aware transitions). Rows are ordered within site by time; Delta_i = elapsed hours since the previous retained row of the same site.
  Marginalising the unobserved hourly states of the Gaussian AR(1) gives, exactly,
     e_i | e_prev ~ N( phi^Delta e_prev,  sigma^2 (1 - phi^(2 Delta)) / (1 - phi^2) ),
  which is the one-hour transition when Delta = 1 and tends to the stationary law N(0, sigma^2/(1-phi^2)) as Delta -> inf; the first row of each
  site uses the stationary law (full, not conditional, likelihood). This is the missing-state treatment of West & Harrison (1997, sec. 10.5.2-10.5.3):
  over an unobserved interval the state is evolved without an update, so uncertainty accumulates. For Student-t innovations the sum of Delta
  t-innovations is not t; v2 attaches one latent scale lambda_i to the aggregated innovation of a Delta > 1 transition. That is a stated
  approximation affecting only Delta > 1 rows (counted and reported), exact for Delta = 1 and for nu = inf.
Fix 2 (HN-M84, exposure availability). X_{s,t} = sum_r H_r(t) w_{s,r}(t) is formed by hn30_input_contract.exposure_sum: an observed zero product stays
  zero; a missing traffic count or a missing kernel weight leaves X unavailable and the row is dropped. Dropping creates gaps, which Fix 1 handles
  exactly; the support lost is reported per site (complete-case under MAR on X availability -- assumption stated, not tested).
Fix 3 (HN-M85). beta unconstrained (M0); no truncation fold. phi_s by griddy Gibbs on (-0.98, 0.98) with in-cell jitter (no conjugacy under gaps).
Fix 4 (HN-M85 diagnostics). Rank-normalised split-Rhat (max of bulk and folded, Vehtari et al. 2021) and bulk ESS (Geyer initial monotone sequence)
  on every reported scalar (beta, gamma_s, phi_s, sigma_s), gate Rhat < 1.01 and ESS > 400 on all of them; residuals and E[lambda] are posterior means
  pooled over all chains; scaled-innovation kurtosis is the posterior mean over thinned draws, on Delta = 1 rows only.
Usage: python hh_physics_joint_t_v2.py --selftest
       python hh_physics_joint_t_v2.py --panel hh_hourly_v2.csv --weights met/hh_linesource_weight_hourly_v2.csv --stations 510107,510129
              [--nus 3,5] [--gauss] [--dose linear|log1p|rank] [--gaps aware|rowadjacent] [--mask strict|fill0] [--draws 1000 --chains 4] [--tag T]
  --gaps rowadjacent and --mask fill0 reproduce the t_v1.1 constructions inside this sampler, for the 2x2 decomposition only; never for grading.
Writes met/HN_physics_joint_v2/summary_<tag>.json, draws_<tag>_nu<k>.npy, residuals_<tag>_nu<k>.csv, support_<tag>.json
"""
import os, sys, json, glob, argparse, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hn30_input_contract import exposure_sum
SITES = {'og': 'excess_ogeecheeton', 'hh': 'excess_hudson', 'wv': 'excess_woodville'}
OUT = 'met/HN_physics_joint_v2'
GRID = np.linspace(-0.98, 0.98, 197)

# ---------------------------------------------------------------- design
def design(df, X, avail, sites, dose='linear', gaps='aware'):
    """Rows sorted by site then time. Returns y, Z (site x month intercepts, site x logU), Xc, sid, hours, delta (inf at site start)."""
    loc = df.index.tz_convert('America/New_York'); month = np.asarray(loc.month)
    ys, sid, Xc, Lu, mon, hrs, dl = [], [], [], [], [], [], []
    u_all = np.log(df['ws_ms'].clip(lower=0.3).values)
    smoke = df['smoke'].fillna(False).values.astype(bool)
    for k, s in enumerate(sites):
        y = df[SITES[s]].values.astype(float); x = X[s].values.astype(float)
        ok = np.isfinite(y) & avail[s].values.astype(bool) & np.isfinite(x) & np.isfinite(u_all) & ~smoke
        xo = x[ok]
        if dose == 'log1p': xo = np.log1p(np.clip(xo, 0, None))
        elif dose == 'rank': xo = pd.Series(xo).rank(pct=True).values
        t = df.index[ok]
        d = np.r_[np.inf, np.asarray((t[1:] - t[:-1]) / pd.Timedelta(hours=1), dtype=float)]   # resolution-proof (HN-M83 us/ns lesson)
        if gaps == 'rowadjacent': d = np.r_[np.inf, np.ones(len(t) - 1)]
        ys.append(y[ok]); sid.append(np.full(ok.sum(), k)); Xc.append(xo); Lu.append(u_all[ok]); mon.append(month[ok]); hrs.append(t); dl.append(d)
    y = np.concatenate(ys); sid = np.concatenate(sid); Xc = np.concatenate(Xc); Lu = np.concatenate(Lu); mon = np.concatenate(mon); delta = np.concatenate(dl)
    hrs = pd.DatetimeIndex(np.concatenate([h.tz_convert('UTC').tz_localize(None).values.astype('datetime64[ns]') for h in hrs])).tz_localize('UTC')
    Z, znames = [], []
    for k in range(len(sites)):
        for m in range(1, 13):
            v = ((sid == k) & (mon == m)).astype(float)
            if v.sum() > 0: Z.append(v); znames.append(f'mu_{sites[k]}_{m:02d}')
    for k in range(len(sites)): Z.append(np.where(sid == k, Lu, 0.0)); znames.append(f'gamma_{sites[k]}')
    return y, np.column_stack(Z), Xc, sid, hrs, delta, znames

# ---------------------------------------------------------------- transition algebra
def trans(phi, delta):
    """a = phi^Delta, c = (1 - phi^(2 Delta)) / (1 - phi^2); site start (inf): a = 0, c = 1/(1 - phi^2)."""
    fin = np.isfinite(delta); a = np.zeros_like(delta); c = np.full_like(delta, 1.0 / (1.0 - phi ** 2))
    dd = delta[fin]; a[fin] = phi ** dd; c[fin] = (1.0 - phi ** (2 * dd)) / (1.0 - phi ** 2)
    return a, c

def phi_loglik_grid(e, eprev, delta, lam, sig2, pre=None):
    """log p(e | phi) on GRID for one site, vectorised; Delta = 1 rows via sufficient statistics."""
    one = delta == 1; st = ~np.isfinite(delta); oth = ~one & ~st
    w1 = lam[one]; Syy = (w1 * e[one] ** 2).sum(); Sxy = (w1 * e[one] * eprev[one]).sum(); Sxx = (w1 * eprev[one] ** 2).sum()
    G = GRID
    ll = -0.5 * (Syy - 2 * G * Sxy + G ** 2 * Sxx) / sig2
    if st.any():
        es, ls = e[st], lam[st]
        ll += st.sum() * 0.5 * np.log(1 - G ** 2) - 0.5 * (1 - G ** 2) * (ls * es ** 2).sum() / sig2
    if oth.any():
        eo, ep, lo, do = e[oth], eprev[oth], lam[oth], delta[oth]
        A, C, lC = pre if pre is not None else grid_pre(do)
        ll += -0.5 * lC.sum(1) - 0.5 * ((lo[None, :] * (eo[None, :] - A * ep[None, :]) ** 2) / C).sum(1) / sig2
    return ll

def grid_pre(do):
    """Parameter-free grid tables for Delta > 1 rows: A = G^Delta, C = (1 - G^(2 Delta))/(1 - G^2), log C. Computed once per site."""
    A = GRID[:, None] ** do[None, :]; C = (1 - GRID[:, None] ** (2 * do[None, :])) / (1 - GRID[:, None] ** 2); return A, C, np.log(C)

# ---------------------------------------------------------------- sampler
def gibbs(y, Z, Xc, sid, delta, S, nu, draws=1000, warm=500, seed=0, thin_k=25):
    rng = np.random.default_rng(seed); n = len(y)
    xs = Xc.std() if Xc.std() > 0 else 1.0; D = np.column_stack([Z, Xc / xs]); q = D.shape[1]; b = q - 1
    prev = np.arange(n) - 1; prev[~np.isfinite(delta)] = np.arange(n)[~np.isfinite(delta)]   # start rows point at themselves, a = 0
    theta = np.linalg.lstsq(D, y, rcond=None)[0]
    phi = np.full(S, 0.5); sig2 = np.ones(S); lam = np.ones(n)
    keep, res_acc, lam_acc, kurt_acc, nk = [], np.zeros(n), np.zeros(n), np.zeros(S), 0
    site_rows = [np.flatnonzero(sid == k) for k in range(S)]
    gam_idx = [q - 1 - S + k for k in range(S)]
    pres = []
    for r in site_rows:
        dr = delta[r]; oth = np.isfinite(dr) & (dr != 1); pres.append(grid_pre(dr[oth]) if oth.any() else None)
    for it in range(draws + warm):
        a = np.empty(n); c = np.empty(n)
        for k, r in enumerate(site_rows): a[r], c[r] = trans(phi[k], delta[r])
        sq = 1.0 / np.sqrt(c)
        Dw = (D - a[:, None] * D[prev]) * sq[:, None]; yw = (y - a * y[prev]) * sq
        wgt = lam / sig2[sid]
        P = Dw.T @ (Dw * wgt[:, None]); P[np.diag_indices(q)] += 1e-4
        L = np.linalg.cholesky(P); m = np.linalg.solve(P, Dw.T @ (yw * wgt))
        theta = m + np.linalg.solve(L.T, rng.standard_normal(q))
        e = y - D @ theta; z = (e - a * e[prev]) * sq
        if np.isfinite(nu): lam = rng.gamma((nu + 1) / 2, 2.0 / (nu + z ** 2 / sig2[sid]))
        for k, r in enumerate(site_rows):
            zr = z[r]; sig2[k] = 1.0 / rng.gamma(1 + len(r) / 2, 1.0 / (1 + 0.5 * (lam[r] * zr ** 2).sum()))
            ll = phi_loglik_grid(e[r], e[prev[r]], delta[r], lam[r], sig2[k], pres[k]); p = np.exp(ll - ll.max()); p /= p.sum()
            j = rng.choice(len(GRID), p=p); h = GRID[1] - GRID[0]
            phi[k] = float(np.clip(GRID[j] + rng.uniform(-h / 2, h / 2), -0.98, 0.98))
        if it >= warm:
            keep.append(np.concatenate([[theta[b] / xs], theta[gam_idx], phi, np.sqrt(sig2)]))
            res_acc += e; lam_acc += lam
            if (it - warm) % thin_k == 0:
                a2 = np.empty(n); c2 = np.empty(n)
                for k, r in enumerate(site_rows): a2[r], c2[r] = trans(phi[k], delta[r])
                zz = (e - a2 * e[prev]) / np.sqrt(c2) * np.sqrt(lam) / np.sqrt(sig2[sid])
                for k, r in enumerate(site_rows):
                    rr = r[delta[r] == 1]; kurt_acc[k] += pd.Series(zz[rr]).kurt()
                nk += 1
    names = ['beta'] + [f'gamma_{k}' for k in range(S)] + [f'phi_{k}' for k in range(S)] + [f'sigma_{k}' for k in range(S)]
    return np.array(keep), names, res_acc / draws, lam_acc / draws, kurt_acc / max(nk, 1)

# ---------------------------------------------------------------- diagnostics (Vehtari, Gelman, Simpson, Carpenter, Buerkner 2021)
def _z(x):
    from math import erf
    r = pd.Series(x.ravel()).rank(method='average').values.reshape(x.shape)
    p = (r - 0.375) / (x.size + 0.25)
    from statistics import NormalDist
    nd = NormalDist(); return np.vectorize(nd.inv_cdf)(p)
def _split(x):  # x: chains x draws
    h = x.shape[1] // 2; return np.vstack([x[:, :h], x[:, h:2 * h]])
def _rhat(x):
    M, N = x.shape; W = x.var(1, ddof=1).mean(); B = N * x.mean(1).var(ddof=1); return float(np.sqrt(((N - 1) / N * W + B / N) / W))
def _ess(x):
    M, N = x.shape; xc = x - x.mean(1, keepdims=True); f = np.fft.rfft(xc, n=2 * N, axis=1); ac = np.fft.irfft(f * np.conj(f), axis=1)[:, :N]
    ac = ac / ac[:, :1]; W = x.var(1, ddof=1).mean(); B = N * x.mean(1).var(ddof=1); vplus = (N - 1) / N * W + B / N
    rho = 1 - (W - (x.var(1, ddof=1)[:, None] * ac).mean(0)) / vplus
    tau, t, prev_pair = -1.0, 0, np.inf
    while t + 1 < N:
        pair = rho[t] + rho[t + 1]
        if pair < 0: break
        pair = min(pair, prev_pair); tau += 2 * pair; prev_pair = pair; t += 2
    return float(M * N / max(tau, 1e-8))
def rhat_ess(chains):
    """chains: C x N x P. Returns rank-normalised split-Rhat (max bulk/folded) and bulk ESS per parameter."""
    C, N, P = chains.shape; rh, es = [], []
    for j in range(P):
        x = _split(chains[:, :, j]); zb = _z(x); zf = _z(np.abs(x - np.median(x)))
        rh.append(max(_rhat(zb), _rhat(zf))); es.append(_ess(zb))
    return np.array(rh), np.array(es)
def grade(p): return 'SUPPORTED' if p >= 0.95 else ('CONTRADICTED' if p <= 0.05 else 'UNRESOLVED')

def fit(y, Z, Xc, sid, delta, S, nu, draws, chains, sites):
    ch, res, lam, kurt = [], 0, 0, 0
    for c in range(chains):
        d, names, r, l, k = gibbs(y, Z, Xc, sid, delta, S, nu, draws=draws, warm=max(400, draws // 2), seed=101 + c)
        ch.append(d); res = res + r / chains; lam = lam + l / chains; kurt = kurt + k / chains
    ch = np.array(ch); rh, es = rhat_ess(ch); flat = ch.reshape(-1, ch.shape[-1])
    gate = bool((rh < 1.01).all() and (es > 400).all())
    a = flat[:, 0]; p = float((a > 0).mean())
    def summ(j): v = flat[:, j]; return dict(median=float(np.median(v)), q05=float(np.quantile(v, .05)), q95=float(np.quantile(v, .95)), rhat=float(rh[j]), ess=float(es[j]))
    out = dict(nu=('inf' if not np.isfinite(nu) else nu), gate_all_params=gate, worst_rhat=float(rh.max()), min_ess=float(es.min()),
               beta=summ(0), Pr_beta_gt_0=p, grade=(grade(p) if gate else f'NOT CONVERGED (max rhat {rh.max():.3f}, min ess {es.min():.0f})'),
               gamma={sites[k]: summ(1 + k) for k in range(S)}, phi={sites[k]: summ(1 + S + k) for k in range(S)}, sigma={sites[k]: summ(1 + 2 * S + k) for k in range(S)},
               E_lambda_lt_0p2_share={sites[k]: float((lam[sid == k] < 0.2).mean()) for k in range(S)},
               kurtosis_excess_scaled_innovations_post_mean={sites[k]: float(kurt[k]) for k in range(S)},
               kurtosis_excess_raw_residuals={sites[k]: float(pd.Series(res[sid == k]).kurt()) for k in range(S)})
    return out, flat, names, res, lam

# ---------------------------------------------------------------- self-test
def _fixture(rng, T=24 * 120, phi=0.8, beta=30.0, nu=3.0, miss=0.25, block=(1000, 1300), xmiss=0.0):
    t = pd.date_range('2025-01-01', periods=T, freq='h', tz='UTC'); sites = ['og', 'hh', 'wv']
    U = rng.gamma(3, 1.0, T) + 0.5
    H = 40 + 30 * np.exp(-((np.asarray(t.tz_convert('America/New_York').hour) - 8) / 3) ** 2) + rng.normal(0, 6, T)
    Xtrue = {s: pd.Series(H * rng.gamma(1.0, 1e-3, T) * (rng.uniform(size=T) < 0.6) / U, index=t) for s in sites}
    df = pd.DataFrame(dict(ws_ms=U, smoke=False), index=t)
    for s in sites:
        e = np.zeros(T)
        for i in range(1, T): e[i] = phi * e[i - 1] + 0.7 * (rng.standard_t(nu) if np.isfinite(nu) else rng.standard_normal())
        yy = 1.0 + beta * Xtrue[s].values - 0.5 * np.log(U) + e
        drop = rng.uniform(size=T) < miss; drop[block[0]:block[1]] = True; yy[drop] = np.nan; df[SITES[s]] = yy
    Xobs = {s: Xtrue[s].where(rng.uniform(size=T) >= xmiss) for s in sites}
    return df, Xobs, sites
def selftest():
    t0 = time.time(); rng = np.random.default_rng(7); res = {}
    # (A) transition algebra: Delta=1 is the hourly step; large Delta -> stationary
    a, c = trans(0.8, np.array([1.0, 2.0, 50.0, np.inf])); assert np.allclose(a[:2], [0.8, 0.64]) and np.isclose(c[0], 1) and np.isclose(c[1], 1.64)
    assert abs(c[2] - 1 / (1 - 0.64)) < 1e-6 and a[3] == 0 and np.isclose(c[3], 1 / 0.36)
    # (B) gap fixture: 25 % random missing hours + a 300-h block; gap-aware recovers phi, row-adjacent is biased toward the gap mixture
    df, X, sites = _fixture(rng); av = {s: X[s].notna() for s in sites}
    y, Z, Xc, sid, hrs, dl, _ = design(df, X, av, sites, gaps='aware'); yr, Zr, Xr, sr, _, dr, _ = design(df, X, av, sites, gaps='rowadjacent')
    ga, _, _, _, _ = fit(y, Z, Xc, sid, dl, 3, 3.0, 300, 2, sites); ra, _, _, _, _ = fit(yr, Zr, Xr, sr, dr, 3, 3.0, 300, 2, sites)
    pg = np.array([ga['phi'][s]['median'] for s in sites]); pr = np.array([ra['phi'][s]['median'] for s in sites])
    assert np.all(np.abs(pg - 0.8) < 0.04), pg; assert np.all(np.abs(pr - 0.8) > np.abs(pg - 0.8)), (pr, pg)
    assert abs(ga['beta']['median'] - 30) < 2.0, ga['beta']
    res['gap_fixture'] = dict(share_delta_gt1=float((dl[np.isfinite(dl)] > 1).mean()), phi_aware=pg.tolist(), phi_rowadjacent=pr.tolist(), beta_aware=ga['beta'], beta_rowadjacent=ra['beta'])
    # (C) exposure-mask fixture: 20 % of X unavailable; strict mask unbiased, fill0 attenuated
    df2, X2, _ = _fixture(rng, miss=0.05, block=(0, 0), xmiss=0.20)
    av_s = {s: X2[s].notna() for s in sites}; X2f = {s: X2[s].fillna(0.0) for s in sites}; av_f = {s: pd.Series(True, index=df2.index) for s in sites}
    y1, Z1, X1, s1, _, d1, _ = design(df2, X2, av_s, sites); y0, Z0, X0, s0, _, d0, _ = design(df2, X2f, av_f, sites)
    st, _, _, _, _ = fit(y1, Z1, X1, s1, d1, 3, 3.0, 300, 2, sites); f0, _, _, _, _ = fit(y0, Z0, X0, s0, d0, 3, 3.0, 300, 2, sites)
    assert st['beta']['q05'] < 30 < st['beta']['q95'], st['beta']; assert f0['beta']['q95'] < 30 and f0['beta']['median'] < st['beta']['median'], (f0['beta'], st['beta'])   # strict covers truth; fill0 attenuated and excludes it
    res['mask_fixture'] = dict(beta_strict=st['beta'], beta_fill0=f0['beta'], rows_strict=int(len(y1)), rows_fill0=int(len(y0)))
    # (D) diagnostics: iid chains pass, shifted chains fail
    g = rng.standard_normal((4, 1000, 1)); r1, e1 = rhat_ess(g); g2 = g.copy(); g2[0] += 1.0; r2, _ = rhat_ess(g2)
    assert r1[0] < 1.01 and e1[0] > 2500 and r2[0] > 1.05, (r1, e1, r2)   # one chain shifted by 1 sd must fail the 1.01 gate decisively
    res['diagnostics'] = dict(rhat_iid=float(r1[0]), ess_iid=float(e1[0]), rhat_shifted=float(r2[0]))
    # (E) Gaussian limit: nu = inf runs and gives lambda == 1
    gi, _, _, _, lam = fit(y, Z, Xc, sid, dl, 3, np.inf, 150, 2, sites); assert np.allclose(lam, 1.0)
    res['seconds'] = round(time.time() - t0, 1)
    print(json.dumps(dict(status='SELFTEST_PASSED', **res), default=float))

# ---------------------------------------------------------------- real panel
def build_exposure(a, df, sites, mask):
    from hh_diurnal_align import hourly_heavy
    Wf = pd.read_csv(a.weights); Wf['hour'] = pd.to_datetime(Wf.hour, utc=True); Wf['station'] = Wf.station.astype(str)
    wcol = 'w_total' if 'w_total' in Wf else 'w_exact'; stations = a.stations.split(',')
    traffic = {}
    for st in stations:
        fs = sorted(glob.glob(f'open_data/000000{st}*.csv')) + sorted(glob.glob(f'tada_raw/drakewell/000000{st}*.csv'))
        if not fs: raise SystemExit(f'STOP: no station file for {st} (HN-M84: a requested station is never silently dropped)')
        traffic[st] = hourly_heavy(fs[0])
    X, avail, support = {}, {}, {}
    for s in sites:
        w = {st: Wf[(Wf.receptor == s) & (Wf.station == st)].set_index('hour')[wcol] for st in stations}
        if mask == 'strict':
            x, ok, parts = exposure_sum(traffic, w, stations, df.index)
        else:   # t_v1.1 construction, for the decomposition only
            parts = pd.DataFrame({st: traffic[st].reindex(df.index) * w[st][~w[st].index.duplicated()].reindex(df.index) for st in stations}, index=df.index)
            x = parts.fillna(0.0).sum(axis=1); ok = pd.Series(True, index=df.index)
        X[s], avail[s] = x, ok
        yok = df[SITES[s]].notna()
        support[s] = dict(panel_hours=int(len(df)), y_hours=int(yok.sum()), X_available_hours=int(ok.sum()), y_and_X=int((yok & ok).sum()),
                          y_hours_lost_to_X_mask=int((yok & ~ok).sum()),
                          traffic_missing=[int(traffic[st].reindex(df.index).isna().sum()) for st in stations],
                          weight_missing=[int(w[st][~w[st].index.duplicated()].reindex(df.index).isna().sum()) for st in stations],
                          X_zero_among_available=int(((x == 0) & ok).sum()))
    return X, avail, support
def main(a):
    df = pd.read_csv(a.panel); df['hour_utc'] = pd.to_datetime(df.hour_utc, utc=True); df = df.set_index('hour_utc').sort_index()
    if not df.index.is_unique: raise SystemExit('STOP: duplicate panel hours')
    sites = [s for s in SITES if SITES[s] in df]
    X, avail, support = build_exposure(a, df, sites, a.mask)
    y, Z, Xc, sid, hrs, delta, znames = design(df, X, avail, sites, a.dose, a.gaps)
    fin = np.isfinite(delta)
    gap = {sites[k]: dict(rows=int((sid == k).sum()), transitions=int(((sid == k) & fin).sum()), delta_gt1=int(((sid == k) & fin & (delta > 1)).sum()),
                         max_gap_h=float(delta[(sid == k) & fin].max())) for k in range(len(sites))}
    tag = a.tag or f'{a.dose}_{a.gaps}_{a.mask}'
    os.makedirs(OUT, exist_ok=True)
    json.dump(dict(tag=tag, support=support, gaps=gap), open(f'{OUT}/support_{tag}.json', 'w'), indent=1)
    print('rows', len(y), np.bincount(sid).tolist(), 'dose', a.dose, 'gaps', a.gaps, 'mask', a.mask, json.dumps(gap), flush=True)
    res = dict(version='t_v2.0', tag=tag, dose=a.dose, gaps=a.gaps, mask=a.mask, rows=int(len(y)), draws=a.draws, chains=a.chains, support=support, gap_structure=gap, fits={})
    for nu in [float(x) for x in a.nus.split(',') if x] + ([np.inf] if a.gauss else []):
        t0 = time.time()
        o, flat, names, r, lam = fit(y, Z, Xc, sid, delta, len(sites), nu, a.draws, a.chains, sites); k = 'inf' if not np.isfinite(nu) else str(int(nu))
        o['seconds'] = round(time.time() - t0, 1)
        np.save(f'{OUT}/draws_{tag}_nu{k}.npy', flat)
        pd.DataFrame(dict(site=[sites[j] for j in sid], hour_utc=hrs.strftime('%Y-%m-%d %H:%M:%S+00:00'), delta_h=delta, resid=r, E_lambda=lam)).to_csv(f'{OUT}/residuals_{tag}_nu{k}.csv', index=False)
        res['fits'][k] = o; print(k, json.dumps(o), flush=True)
    json.dump(res, open(f'{OUT}/summary_{tag}.json', 'w'), indent=1); print('written', f'{OUT}/summary_{tag}.json')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--panel', default='hh_hourly_v2.csv')
    ap.add_argument('--weights', default='met/hh_linesource_weight_hourly_v2.csv'); ap.add_argument('--stations', default='510107,510129')
    ap.add_argument('--nus', default='3,5'); ap.add_argument('--gauss', action='store_true'); ap.add_argument('--dose', default='linear', choices=['linear', 'log1p', 'rank'])
    ap.add_argument('--gaps', default='aware', choices=['aware', 'rowadjacent']); ap.add_argument('--mask', default='strict', choices=['strict', 'fill0'])
    ap.add_argument('--draws', type=int, default=1000); ap.add_argument('--chains', type=int, default=4); ap.add_argument('--tag', default='')
    a = ap.parse_args(); selftest() if a.selftest else main(a)
