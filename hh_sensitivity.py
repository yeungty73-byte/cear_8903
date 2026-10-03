"""
hh_sensitivity.py -- three sensitivities on the Section 7 site model of hh_model.py (cear_8903).

Imports hh_model.py from the same directory and rebuilds its exact design matrix (same sector / speed /
stability lookup, same anomaly-based xi, same Port predicate via bearing to P), so the baseline row of this
script reproduces hh_model_v2.csv to machine precision before any sensitivity is run.

  (A) DLM.  delta_{s,d} random walk at the daily scale.  Frisch--Waugh--Lovell: residualise y and Port x Post on
      all other regressors; daily ratio estimator dhat_d = sum(r_y r_p)/sum(r_p^2), var s2/sum(r_p^2); Kalman
      filter + RTS smoother; q = Var(eta) by maximum likelihood on a log grid.  The Port main effect is absorbed
      by the met_cell dummies, so the state is defined from opening day with delta = 0 before it; a step shows a
      flat path from week 1, a ramp a rising one.  Parametric check: Port x Post replaced by
      Port x ramp((t-T0)/tau), tau in {0,7,14,28,56} d, compared by BIC against the step (tau = 0).
  (B) Space-time covariance.  Empirical rho(h,u) of hour x month anomalies at the four sites, u in
      {0,1,2,3,6,9,12,24} h; WLS fits of separable, product-sum and Gneiting correlation functions
      (Zimmerman & Ver Hoef 2024, sec. 12.3).  Inference consequence: Driscoll--Kraay (Bartlett, lag L days)
      standard errors for delta against the CR1 day-cluster standard error.
  (C) NO2 analogue.  TEMPO NO2 at the site cell, scan hours only, same design, xi = Tybee NO2 anomaly.
      TROPOMI processor version enters as a date-matched covariate when sat_tropomi.csv (date_local, version)
      is found under hh_model.D; TEMPO is single-version (V04) so no TEMPO version term is needed.
Outputs (under hh_model.D): hh_dlm_v1.csv, hh_dlm_paths_v1.csv, hh_st_empirical_corr.csv, hh_st_covfit_v1.csv,
      hh_hac_se_v1.csv, hh_no2_model_v1.csv, hh_no2_pool_v1.csv
"""
import os, sys
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.stats import norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hh_model as HM

OPEN = pd.Timestamp(HM.OPEN)
HH, SITES = HM.HH, list(HM.SITES)
DIST = {tuple(sorted((a, b))): HM.dist_km(HM.SITES[a], HM.SITES[b]) for a in SITES for b in SITES if a < b}

def design(H, s, xname, yvar="pm25"):
    """Exact replica of hh_model.fit_site's design; returns (frame, y, X, colnames, port)."""
    pre = "a" if yvar == "pm25" else "an"
    if xname == "none":
        xi = pd.Series(0.0, index=H.index)
    elif xname == "tybee":
        xi = H[f"{pre}_tybee"]
    else:
        xi = H[[f"{pre}_{o}" for o in SITES if o != s]].mean(axis=1, skipna=True)
    port = (~H.calm_b) & (HM.angdiff(H.drct, HM.bearing(HM.SITES[s], HM.P)) <= HM.HALF)
    ok = H[f"{yvar}_{s}"].notna() & xi.notna() & H.drct.notna() & H.ws_ms.notna()
    d = H[ok]
    X = pd.DataFrame({"post": d.post, "portXpost": (port[ok] & (d.post == 1)).astype(float), "smoke": d.smoke_b}, index=d.index)
    if xname != "none":
        X.insert(0, "xi", xi[ok])
    X = pd.concat([X, pd.get_dummies(d.hod.astype(str) + "_" + d.mon.astype(str), dtype=float),
                   pd.get_dummies(d.met_cell, prefix="m", drop_first=True, dtype=float)], axis=1)
    return d, d[f"{yvar}_{s}"].values, X.values.astype(float), list(X.columns), port[ok].values.astype(float)

def ols(y, X):
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    return b, y - X @ b, np.linalg.pinv(X.T @ X)

def cr1(d, X, e, XtXi, k):
    g = pd.DataFrame(X * e[:, None]).groupby(np.asarray(d.date)).sum()
    G = len(g)
    return float(np.sqrt(G / (G - 1) * np.sum((g.values @ XtXi[k]) ** 2))), g

# ---------- (A) DLM ----------
def kalman_rw(dh, vh, q):
    n = len(dh); a, P, ll = 0.0, 1e4, 0.0
    af, Pf, ap, Pp = (np.zeros(n) for _ in range(4))
    for t in range(n):
        a_p, P_p = a, P + q; ap[t], Pp[t] = a_p, P_p
        F = P_p + vh[t]; v = dh[t] - a_p; K = P_p / F
        a, P = a_p + K * v, P_p - K * P_p; af[t], Pf[t] = a, P
        if t: ll += -0.5 * (np.log(2 * np.pi * F) + v * v / F)
    asm, Psm = af.copy(), Pf.copy()
    for t in range(n - 2, -1, -1):
        J = Pf[t] / Pp[t + 1]
        asm[t] = af[t] + J * (asm[t + 1] - ap[t + 1]); Psm[t] = Pf[t] + J * J * (Psm[t + 1] - Pp[t + 1])
    return ll, asm, Psm

def ramp(dates, tau):
    x = (pd.to_datetime(dates) - OPEN).days.values.astype(float)
    return (x >= 0).astype(float) if tau == 0 else np.clip(x / tau, 0, 1) * (x >= 0)

def run_dlm(H):
    rows, paths = [], []
    for s in HH:
        for xname in ("none", "tybee", "loo"):
            d, y, X, cols, port = design(H, s, xname)
            k = cols.index("portXpost")
            Z = np.delete(X, k, axis=1); Pz = np.linalg.pinv(Z.T @ Z) @ Z.T
            ry, rp = y - Z @ (Pz @ y), X[:, k] - Z @ (Pz @ X[:, k])
            dates = pd.to_datetime(np.asarray(d.date))
            g = pd.DataFrame({"xy": ry * rp, "xx": rp * rp, "d": dates}).groupby("d").sum()
            g = g[(g.index >= OPEN) & (g.xx > 0.5)]
            if len(g) < 10:
                rows.append(dict(site=s, xi=xname)); continue
            dh, vh = (g.xy / g.xx).values, (ry.var() / g.xx).values
            grid = 10 ** np.linspace(-5, 1, 61)
            lls = [kalman_rw(dh, vh, q)[0] for q in grid]
            qb = grid[int(np.argmax(lls))]; ll, asm, Psm = kalman_rw(dh, vh, qb)
            D = pd.DataFrame({"date": g.index, "delta_hat": dh, "delta_sm": asm, "se_sm": np.sqrt(Psm), "site": s, "xi": xname})
            paths.append(D)
            def w(a, b):
                m = (D.date >= OPEN + pd.Timedelta(days=a)) & (D.date < OPEN + pd.Timedelta(days=b))
                return D[m].delta_sm.mean()
            bic = {}
            for tau in (0, 7, 14, 28, 56):
                Xr = X.copy(); Xr[:, k] = port * ramp(dates, tau)
                bb = np.linalg.lstsq(Xr, y, rcond=None)[0]; ee = y - Xr @ bb; n = len(y)
                bic[tau] = (n * np.log(ee @ ee / n) + Xr.shape[1] * np.log(n), bb[k])
            rows.append(dict(site=s, xi=xname, q_day=qb, sd_eta_day=np.sqrt(qb), q_at_bound=bool(qb >= grid[-1] * 0.999),
                             d_wk1=w(0, 7), d_wk2_4=w(7, 28), d_wk5_8=w(28, 56), d_wk9_11=w(56, 80),
                             se_sm_post=D.se_sm.mean(), ramp_minus_step=w(56, 80) - w(0, 7),
                             best_tau=min(bic, key=lambda kk: bic[kk][0]),
                             **{f"dBIC_tau{kk}": v[0] - bic[0][0] for kk, v in bic.items()},
                             **{f"delta_tau{kk}": v[1] for kk, v in bic.items()}))
    R = pd.DataFrame(rows); R.to_csv(HM.D + "hh_dlm_v1.csv", index=False)
    pd.concat(paths).to_csv(HM.D + "hh_dlm_paths_v1.csv", index=False)
    print("\n(A) DLM: delta_{s,d} random walk from opening day; weekly means of the smoothed state; ramp BIC vs step")
    print(R.round(3).to_string(index=False))

# ---------- (B) covariance + HAC ----------
def sep(p, h, u):  ls, lt, nug = p; return (1 - nug) * np.exp(-h / ls) * np.exp(-u / lt)
def psum(p, h, u):
    f1, f2, ls, lt, nug = p; tot = 1 - nug; k1 = tot * f1; k2 = tot * (1 - f1) * f2; k3 = tot * (1 - f1) * (1 - f2)
    return k1 * np.exp(-h / ls) * np.exp(-u / lt) + k2 * np.exp(-h / ls) + k3 * np.exp(-u / lt)
def gne(p, h, u):
    ls, lt, beta, nug = p; psi = 1 + u / lt
    return (1 - nug) / psi * np.exp(-(h / ls) / psi ** (beta / 2))

def run_cov(H):
    A = H[[f"a_{s}" for s in SITES]].copy(); A.columns = SITES
    A = A[H.smoke_b.values == 0].reset_index(drop=True)
    rows = []
    for i, a in enumerate(SITES):
        for b in SITES[i:]:
            h = 0.0 if a == b else DIST[tuple(sorted((a, b)))]
            for u in (0, 1, 2, 3, 6, 9, 12, 24):
                x = A[a].values[: len(A) - u] if u else A[a].values; y = A[b].values[u:] if u else A[b].values
                m = ~np.isnan(x) & ~np.isnan(y)
                if m.sum() > 200: rows.append(dict(a=a, b=b, h=h, u=u, rho=np.corrcoef(x[m], y[m])[0, 1], n=int(m.sum())))
    E = pd.DataFrame(rows); E = E[~((E.h == 0) & (E.u == 0))]; E.to_csv(HM.D + "hh_st_empirical_corr.csv", index=False)
    h, u, r, w = E.h.values, E.u.values, E.rho.values, np.sqrt(E.n.values)
    out = []
    for name, f, p0, lb, ub in [("separable", sep, [20, 10, .1], [.1, .1, 0], [500, 500, .9]),
                                ("product-sum", psum, [.5, .5, 20, 10, .1], [0, 0, .1, .1, 0], [1, 1, 500, 500, .9]),
                                ("gneiting", gne, [20, 10, .5, .1], [.1, .1, 0, 0], [500, 500, 1, .9])]:
        sol = least_squares(lambda p: w * (f(p, h, u) - r), p0, bounds=(lb, ub))
        rss = float(np.sum((f(sol.x, h, u) - r) ** 2)); n = len(r); c0 = f(sol.x, 0, 1e-3)
        out.append(dict(model=name, params=" ".join(f"{v:.3f}" for v in sol.x), rss=rss, aic=n * np.log(rss / n) + 2 * len(p0),
                        rho_u1=f(sol.x, 0, 1) / c0, rho_u6=f(sol.x, 0, 6) / c0, rho_u24=f(sol.x, 0, 24) / c0, rho_h28=f(sol.x, 28, 1e-3) / c0))
    C = pd.DataFrame(out); C.to_csv(HM.D + "hh_st_covfit_v1.csv", index=False)
    print("\n(B) space-time correlation fits (WLS on empirical rho(h,u))"); print(C.round(3).to_string(index=False))
    hac = []
    for s in HH:
        for xname in ("none", "tybee", "loo"):
            d, y, X, cols, _ = design(H, s, xname); k = cols.index("portXpost")
            b, e, XtXi = ols(y, X); se0, g = cr1(d, X, e, XtXi, k)
            gi = pd.to_datetime(pd.Index(g.index)); gg = g.set_index(gi).reindex(pd.date_range(gi.min(), gi.max()), fill_value=0).values
            row = dict(site=s, xi=xname, delta=b[k], se_daycluster=se0)
            for L in (1, 2, 3, 7):
                S = gg.T @ gg
                for l in range(1, L + 1):
                    Gl = gg[l:].T @ gg[:-l]; S = S + (1 - l / (L + 1)) * (Gl + Gl.T)
                row[f"se_DK{L}"] = float(np.sqrt((XtXi @ S @ XtXi)[k, k]))
            row["P_neg_DK3"] = float(norm.cdf(-row["delta"] / row["se_DK3"]))
            hac.append(row)
    Hc = pd.DataFrame(hac); Hc.to_csv(HM.D + "hh_hac_se_v1.csv", index=False)
    print("\n(B) delta SE: CR1 day-cluster vs Driscoll-Kraay Bartlett lag L days"); print(Hc.round(3).to_string(index=False))

# ---------- (C) NO2 analogue ----------
def pool_simple(est, se):
    mu = np.linspace(-3, 3, 601); tau = np.linspace(0.001, 3, 300); lp = np.zeros((len(mu), len(tau)))
    for j, tj in enumerate(tau):
        v = (se ** 2 + tj ** 2)[:, None]
        lp[:, j] = np.sum(-0.5 * np.log(2 * np.pi * v) - 0.5 * (est[:, None] - mu[None, :]) ** 2 / v, axis=0) + np.log(2 / (np.pi * (1 + tj ** 2)))
    p = np.exp(lp - lp.max()); pm = p.sum(1); pm /= pm.sum()
    return float((mu * pm).sum()), float(pm[mu < 0].sum())

def run_no2(H):
    H = H.copy()
    for s in SITES:
        x = H[f"no2_{s}"] / 1e15
        H[f"no2_{s}"] = x
        H[f"an_{s}"] = x - x.groupby([H.hod, H.mon]).transform("mean")
    tv_col = None
    f = HM.D + "sat_tropomi.csv"
    if os.path.exists(f):
        tv = pd.read_csv(f)
        if {"date_local", "version"} <= set(tv.columns):
            vmap = tv.groupby("date_local")["version"].agg(lambda x: x.mode().iloc[0])
            H["tropomi_v25"] = (H.date.astype(str).map(vmap) == "2.5.0").astype(float).fillna(0.0)
            tv_col = "tropomi_v25"
    print("\n(C) NO2 analogue; TROPOMI version covariate:", "attached" if tv_col else "sat_tropomi.csv (date_local, version) not found, omitted")
    rows = []
    for s in HH:
        for xname in ("none", "tybee"):
            d, y, X, cols, _ = design(H, s, xname, yvar="no2")
            if tv_col:
                X = np.column_stack([X, d[tv_col].values]); cols = cols + [tv_col]
            k = cols.index("portXpost"); b, e, XtXi = ols(y, X); se, _ = cr1(d, X, e, XtXi, k)
            rows.append(dict(site=s, xi=xname, n=len(y), days=d.date.nunique(), delta=b[k], se=se, lo=b[k] - 1.96 * se, hi=b[k] + 1.96 * se,
                             R2=1 - e.var() / y.var(), port_post_scans=int(X[:, k].sum()), P_neg=float(norm.cdf(-b[k] / se)), tropomi_cov=bool(tv_col)))
    N = pd.DataFrame(rows); N.to_csv(HM.D + "hh_no2_model_v1.csv", index=False)
    Pq = pd.DataFrame([dict(xi=x, **dict(zip(["mu", "P_mu_neg"], pool_simple(N[N.xi == x].delta.values, N[N.xi == x].se.values)))) for x in ("none", "tybee")])
    Pq.to_csv(HM.D + "hh_no2_pool_v1.csv", index=False)
    print(N.round(3).to_string(index=False)); print(Pq.round(3).to_string(index=False))

def main():
    H = HM.load()
    base = pd.DataFrame([HM.fit_site(H, s, x) for s in HH for x in ("none", "tybee", "loo")])
    chk = []
    for s in HH:
        for x in ("none", "tybee", "loo"):
            d, y, X, cols, _ = design(H, s, x); k = cols.index("portXpost"); b, e, XtXi = ols(y, X); se, _ = cr1(d, X, e, XtXi, k)
            chk.append((b[k], se))
    diff = np.abs(np.array(chk) - base[["delta", "se"]].values).max()
    print(f"baseline check vs hh_model.fit_site: max |diff| = {diff:.2e}")
    assert diff < 1e-6, "design matrix does not reproduce hh_model.py"
    run_dlm(H); run_cov(H); run_no2(H)
    print("\nwrote hh_dlm_v1.csv, hh_dlm_paths_v1.csv, hh_st_empirical_corr.csv, hh_st_covfit_v1.csv, hh_hac_se_v1.csv, hh_no2_model_v1.csv, hh_no2_pool_v1.csv")

if __name__ == "__main__":
    main()
