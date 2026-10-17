#!/usr/bin/env python
r"""hh_l1_joint.py v0.1.1 (2026-10-17, CEAR v1.0.29; geometry default, receptor codes, local day) -- L1 joint Bayesian model: freight volume through the dilution weight,
residual with a non-separable (Gneiting) space-time covariance, regression coefficients integrated out.
Model (receptor s in {og, wv, hh}, day d; y = excess over Tybee, which removes the regional term):
  y_{s,d} = a_s + gamma_m(d) + kappa log U_d + beta_H Ht_{s,d} + beta_L Lt_{s,d} + eta_{s,d} + eps_{s,d}
  Ht_{s,d} = sum_r wbar_{s,r,d} H_{r,d} (FHWA 8-13), Lt likewise (FHWA 1-3); without a weight file wbar = 1 (flagged).
  eta ~ GP(0, C), C(h,u) = sigma^2 psi(u)^{-1} exp(-c h psi(u)^{-b/2}), psi(u) = A |u|^{2 alpha} + 1   (Gneiting 2002, d = 2);
  b in [0,1] is the space-time interaction: b = 0 separable, b = 1 fully non-separable. eps ~ N(0, tau^2).
Collapsed inference (Banerjee, Carlin & Gelfand, App. A.2.2): with beta ~ N(0, V0), y | theta ~ N(0, X V0 X' + K(theta));
  theta = (sigma, tau, c, A, alpha, b) by adaptive random-walk Metropolis, 4 chains; beta | theta, y drawn exactly afterwards.
Priors (on standardised y and covariates): sigma, tau ~ half-N(0, 1); c log-uniform on [1/20, 2] per km and A log-uniform on
  [1/60, 2] per day (informative ranges: with three receptors only sigma^2 c is well identified, BCG 6.1.1.1); alpha ~ Beta(2, 2);
  b ~ U(0, 1); V0 = 10 I.
Checks before beta_H is interpreted: split R-hat <= 1.01 and ESS >= 400 for every theta; 95 % coverage of held-out weeks in
  [0.90, 0.98]. Rule: FREIGHT-LINKED at receptor scale :<=> checks pass AND Pr(beta_H > 0 | y) >= 0.95; reported beside the weekend
  contrast and the class regression (old methods).
Usage: python hh_l1_joint.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR [--weights CSV] [--geom met/polygon_geometry_v1.csv]
         [--iters 3000] [--chains 4] --tag no2          |  python hh_l1_joint.py --selftest
Output: met/l1_joint_<tag>_v1.csv (theta and beta summaries, checks, verdict), met/l1_joint_<tag>_draws_v1.npz"""
import argparse, glob, math, os, re, sys
import numpy as np, pandas as pd
from scipy import linalg, stats
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
REC = ("woodville", "hudson", "ogeecheeton")
CODE = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
NAMES = ("sigma", "tau", "c", "A", "alpha", "b")
def gneiting(H, U, th):
    sig, tau, c, A, al, b = th; psi = A * np.abs(U) ** (2 * al) + 1.0
    return sig ** 2 / psi * np.exp(-c * H / psi ** (b / 2))
def to_theta(z):
    return np.array([math.exp(z[0]), math.exp(z[1]), math.exp(z[2]), math.exp(z[3]), 1 / (1 + math.exp(-z[4])), 1 / (1 + math.exp(-z[5]))])
def log_prior(z):
    th = to_theta(z); lp = 0.0
    lp += stats.halfnorm.logpdf(th[0]) + z[0] + stats.halfnorm.logpdf(th[1]) + z[1]
    if not (math.log(1 / 20) <= z[2] <= math.log(2) and math.log(1 / 60) <= z[3] <= math.log(2)): return -np.inf
    al, b = th[4], th[5]; lp += stats.beta.logpdf(al, 2, 2) + math.log(al * (1 - al)) + math.log(b * (1 - b))
    return lp
def loglik(z, y, X, H, U, V0):
    th = to_theta(z); K = gneiting(H, U, th) + np.eye(len(y)) * th[1] ** 2 + X @ (V0 * np.eye(X.shape[1])) @ X.T
    try: L = linalg.cholesky(K, lower=True)
    except linalg.LinAlgError: return -np.inf
    a = linalg.solve_triangular(L, y, lower=True); return -0.5 * a @ a - np.log(np.diag(L)).sum()
def beta_draw(z, y, X, H, U, V0, rng):
    th = to_theta(z); K = gneiting(H, U, th) + np.eye(len(y)) * th[1] ** 2; L = linalg.cholesky(K, lower=True)
    Xi = linalg.cho_solve((L, True), X); P = X.T @ Xi + np.eye(X.shape[1]) / V0; Vb = linalg.inv(P); m = Vb @ (Xi.T @ y)
    return rng.multivariate_normal(m, (Vb + Vb.T) / 2)
def chain(y, X, H, U, V0, iters, rng, z0):
    z = z0.copy(); lp = loglik(z, y, X, H, U, V0) + log_prior(z); out = np.empty((iters, 6)); S = np.diag([0.1] * 6) ** 2; acc = 0
    for i in range(iters):
        if i >= 200 and i % 100 == 0: S = np.cov(out[i // 2:i].T) * 2.38 ** 2 / 6 + 1e-6 * np.eye(6)
        zp = rng.multivariate_normal(z, S); lpp = log_prior(zp)
        if np.isfinite(lpp):
            lpp += loglik(zp, y, X, H, U, V0)
            if math.log(rng.random()) < lpp - lp: z, lp = zp, lpp; acc += 1
        out[i] = z
    return out, acc / iters
def rhat_ess(ch):
    m, n = ch.shape; half = n // 2; s = np.concatenate([ch[:, :half], ch[:, half:2 * half]]); M, N = s.shape
    W = s.var(axis=1, ddof=1).mean(); B = N * s.mean(axis=1).var(ddof=1); rh = math.sqrt(((N - 1) / N * W + B / N) / W) if W > 0 else np.nan
    x = s - s.mean(axis=1, keepdims=True); rho = []
    for k in range(1, N // 2):
        r = (x[:, k:] * x[:, :-k]).sum() / (x ** 2).sum()
        if r < 0.05: break
        rho.append(r)
    return rh, M * N / (1 + 2 * sum(rho))
def design(D, sites, Hcols, Lcols):
    rows = []; ys = []
    for j, s in enumerate(sites):
        d = D.dropna(subset=[f"e_{s}", "lws", Hcols[s], Lcols[s]])
        for day, r in d.iterrows():
            rows.append(dict(site=j, day=day, month=day.month, lws=r.lws, H=r[Hcols[s]], L=r[Lcols[s]])); ys.append(r[f"e_{s}"])
    R = pd.DataFrame(rows); y = np.array(ys, float)
    S = pd.get_dummies(R.site, prefix="site").astype(float); Mo = pd.get_dummies(R.month, prefix="m", drop_first=True).astype(float)
    Z = R[["lws", "H", "L"]]; Z = (Z - Z.mean()) / Z.std()
    X = pd.concat([S, Mo, Z], axis=1); return R, (y - y.mean()) / y.std(), X, y.std()
def run(D, xy, Hcols, Lcols, iters=3000, chains=4, seed=8903, holdout=0.1, tag="x"):
    rng = np.random.default_rng(seed); sites = [s for s in REC if f"e_{s}" in D]
    R, y, Xdf, ysd = design(D, sites, Hcols, Lcols); X = Xdf.values
    wk = R.day.dt.to_period("W-SUN"); weeks = wk.unique(); hold = set(rng.choice(weeks, max(1, int(holdout * len(weeks))), replace=False))
    te = wk.isin(hold).values if hasattr(wk, "isin") else np.array([w in hold for w in wk]); tr = ~te
    P = np.array([xy[sites[j]] for j in R.site]); Hd = np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1))
    t = (R.day - R.day.min()).dt.days.values.astype(float); Ud = np.abs(t[:, None] - t[None, :])
    Htr, Utr = Hd[np.ix_(tr, tr)], Ud[np.ix_(tr, tr)]; V0 = 10.0
    z0 = np.array([0.0, -0.5, math.log(0.3), math.log(0.2), 0.0, 0.0]); C = []; accs = []
    for k in range(chains):
        out, a = chain(y[tr], X[tr], Htr, Utr, V0, iters, rng, z0 + rng.normal(0, 0.2, 6)); C.append(out[iters // 2:]); accs.append(a)
        print(f"chain {k + 1}: acceptance {a:.2f}", flush=True)
    C = np.array(C); diag = {NAMES[i]: rhat_ess(np.array([to_theta(z)[i] for z in C.reshape(-1, 6)]).reshape(C.shape[:2])) for i in range(6)}
    flat = C.reshape(-1, 6); idx = rng.choice(len(flat), min(400, len(flat)), replace=False); B = []; cover = []
    for z in flat[idx]:
        B.append(beta_draw(z, y[tr], X[tr], Htr, Utr, V0, rng))
    B = np.array(B); jH, jL = list(Xdf.columns).index("H"), list(Xdf.columns).index("L")
    if te.any():
        for z, b in zip(flat[idx[:100]], B[:100]):
            th = to_theta(z); K = gneiting(Hd, Ud, th) + np.eye(len(y)) * th[1] ** 2; r = y - X @ b
            Ktt, Ket = K[np.ix_(tr, tr)], K[np.ix_(te, tr)]; L = linalg.cholesky(Ktt, lower=True); A_ = linalg.cho_solve((L, True), Ket.T)
            mu = X[te] @ b + Ket @ linalg.cho_solve((L, True), r[tr]); var = np.diag(K[np.ix_(te, te)]) - (Ket * A_.T).sum(1)
            cover.append(np.abs(y[te] - mu) <= 1.96 * np.sqrt(np.maximum(var, 1e-12)))
        cov = float(np.mean(cover))
    else: cov = np.nan
    ok = all(v[0] <= 1.01 and v[1] >= 400 for v in diag.values()) and 0.90 <= cov <= 0.98
    prH = float((B[:, jH] > 0).mean()); prL = float((B[:, jL] > 0).mean()); th = np.array([to_theta(z) for z in flat])
    verdict = ("FREIGHT-LINKED" if prH >= 0.95 else "UNRESOLVED") if ok else "CHECKS-FAILED (no verdict)"
    S = dict(tag=tag, n=len(y), n_train=int(tr.sum()), weeks_held=len(hold), beta_H_med=float(np.median(B[:, jH])) * ysd,
             beta_H_lo=float(np.percentile(B[:, jH], 2.5)) * ysd, beta_H_hi=float(np.percentile(B[:, jH], 97.5)) * ysd, Pr_betaH_pos=prH,
             beta_L_med=float(np.median(B[:, jL])) * ysd, Pr_betaL_pos=prL, b_sep_med=float(np.median(th[:, 5])), Pr_b_gt_half=float((th[:, 5] > 0.5).mean()),
             coverage95=cov, checks_pass=ok, verdict=verdict, **{f"rhat_{k}": v[0] for k, v in diag.items()}, **{f"ess_{k}": v[1] for k, v in diag.items()})
    return S, th, B
def load_classes(folder, stations):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "0000*.csv"))):
        st = os.path.basename(f)[6:12]
        if st not in stations: continue
        d = pd.read_csv(f)
        if "Statistic" not in d.columns or "F8" not in d.columns: continue
        d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["d"] = pd.to_datetime(d.Statistic)
        num = lambda cols: d[cols].apply(pd.to_numeric, errors="coerce").sum(axis=1)
        d["H"] = num([f"F{i}" for i in range(8, 14)]); d["L"] = num([f"F{i}" for i in range(1, 4)]); g = d.groupby("d")[["H", "L"]].sum(); g["st"] = st; rows.append(g)
    return pd.concat(rows)
def coords(geom):
    xy = {}
    if not (geom and os.path.exists(geom)): geom = next((g for g in ("met/receptor_polygon_geometry_v1.csv", "met/polygon_geometry_v1.csv") if os.path.exists(g)), geom)
    if geom and os.path.exists(geom):
        G = pd.read_csv(geom); lat0 = G.centroid_lat.mean()
        for s in REC:
            r = G[G.polygon.astype(str).str.lower().str.contains(s[:6])]
            if len(r): r = r.iloc[0]; xy[s] = np.array([(r.centroid_lon) * 111.32 * math.cos(math.radians(lat0)), r.centroid_lat * 110.57])
    if len(xy) < 3: sys.exit("receptor coordinates not found: pass --geom met/polygon_geometry_v1.csv (polygon, centroid_lat, centroid_lon)")
    return xy
def selftest():
    rng = np.random.default_rng(3); days = pd.date_range("2024-03-01", periods=120); xy = {"woodville": np.array([0.0, 0.0]), "hudson": np.array([1.5, 1.0]), "ogeecheeton": np.array([3.0, -1.0])}
    dow = days.dayofweek.values; Hd = np.where(dow < 5, 3000, 700) * rng.lognormal(0, 0.1, len(days)); Ld = np.where(dow < 5, 20000, 15000) * rng.lognormal(0, 0.1, len(days))
    P = np.array([xy[s] for s in REC for _ in days]); t = np.tile(np.arange(len(days)), 3).astype(float)
    Hm = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); Um = np.abs(t[:, None] - t[None]); K = gneiting(Hm, Um, (0.6, 0, 0.5, 0.3, 0.5, 0.8)) + 1e-8 * np.eye(len(t))
    eta = linalg.cholesky(K, lower=True) @ rng.normal(size=len(t)); zH = (Hd - Hd.mean()) / Hd.std()
    D = pd.DataFrame(index=days); D["lws"] = rng.normal(1, 0.3, len(days)); D["H"] = Hd; D["L"] = Ld
    for j, s in enumerate(REC): D[f"e_{s}"] = 0.5 * zH + eta[j * len(days):(j + 1) * len(days)] + rng.normal(0, 0.3, len(days))
    S, th, B = run(D, xy, {s: "H" for s in REC}, {s: "L" for s in REC}, iters=1200, chains=2, holdout=0.1, tag="selftest")
    assert S["Pr_betaH_pos"] >= 0.95 and S["beta_H_med"] > 0, S
    assert 0.6 <= S["coverage95"] <= 1.0, S
    print(f"selftest ok: planted beta_H recovered (median {S['beta_H_med']:.2f}, Pr>0 {S['Pr_betaH_pos']:.3f}); held-out coverage {S['coverage95']:.2f}; "
          f"b median {S['b_sep_med']:.2f}; short chains, so the R-hat and ESS gate is reported, not asserted ({S['verdict']})")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649")
    ap.add_argument("--weights"); ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--chains", type=int, default=4); ap.add_argument("--tag", default="no2"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    D = pd.read_csv(a.daily, index_col=0, parse_dates=True); xy = coords(a.geom); C = load_classes(a.drakewell, set(a.stations.split(",")))
    Hcols, Lcols = {}, {}
    if a.weights and os.path.exists(a.weights):
        W = pd.read_csv(a.weights); tc = next(c for c in W.columns if re.search(r"time|hour|date", c, re.I)); W["d"] = pd.to_datetime(W[tc], utc=True).dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
        wc = "w_total" if "w_total" in W else next(c for c in W.columns if c.startswith("w")); W["station"] = W.station.astype(str)
        Wd = W.groupby(["receptor", "station", "d"])[wc].mean().reset_index()
        for s in REC:
            ws = Wd[Wd.receptor.astype(str).str.lower().isin([s, CODE[s]])]
            M = ws.merge(C.reset_index(), left_on=["station", "d"], right_on=["st", "d"])
            M["Hw"] = M[wc] * M.H; M["Lw"] = M[wc] * M.L; g = M.groupby("d")[["Hw", "Lw"]].sum()
            D[f"Ht_{s}"] = g.Hw; D[f"Lt_{s}"] = g.Lw; Hcols[s], Lcols[s] = f"Ht_{s}", f"Lt_{s}"
        print("dilution-weighted volumes from", a.weights)
    else:
        g = C.groupby(level=0)[["H", "L"]].sum(); D["H"] = g.H; D["L"] = g.L; Hcols = {s: "H" for s in REC}; Lcols = {s: "L" for s in REC}
        print("WARNING: no weight file; volumes enter unweighted (wbar = 1)")
    S, th, B = run(D, xy, Hcols, Lcols, a.iters, a.chains, tag=a.tag)
    os.makedirs("met", exist_ok=True); pd.DataFrame([S]).to_csv(f"met/l1_joint_{a.tag}_v1.csv", index=False); np.savez(f"met/l1_joint_{a.tag}_draws_v1.npz", theta=th, beta=B)
    pd.set_option("display.width", 220); print(pd.Series(S).to_string())
