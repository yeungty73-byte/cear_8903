#!/usr/bin/env python
r"""hh_l1_joint_v3.py v0.3 (2026-10-17, CEAR v1.0.29) -- L1 joint Bayesian model, third form, run beside v0.1 and v0.2.
Why: the v0.2 NO2 run fixed mixing (ESS 459-592 for every parameter; R-hat 1.005-1.013) but still failed coverage: held-out 0.873,
  leave-one-week-out 0.868 in Oct-Mar against 0.959 in Apr-Sep, with the cool-season nugget 8.5 times the warm one (tau ratio 0.117).
  The Yeo-Johnson fit returned lambda 0.988, i.e. no power transform reduces the skew (1.51 -> 1.21): the excess is not a smooth power
  of a Gaussian but Gaussian days plus episodic positive days, concentrated in the cool season (hypothesis: shallow, stable boundary
  layers that trap NO2; satellite retrieval noise is a second candidate). The remedy that matches that mechanism is a heavy-tailed nugget.
Change from v0.2 (each switchable): (1) Student-t nugget by scale mixture, eps_i | omega_i ~ N(0, tau_season^2 / omega_i),
  omega_i ~ Gamma(nu/2, nu/2), nu = 4 fixed before the run (sensitivity --nu 8); omega updated every 5 iterations by Matheron's rule
  (draw u1 ~ N(0, K_f), u2 ~ N(0, D); eps = u2 - D M^-1 (u1 + u2 - y), M = K_f + D), then omega_i ~ Gamma((nu+1)/2, (nu + eps_i^2/tau_i^2)/2);
  theta by adaptive Metropolis on the collapsed likelihood given omega. (2) Predictive intervals by simulation with t_nu noise; kriging
  weights use the t nugget's variance tau^2 nu/(nu-2). (3) Rule R12 (higher-numbered, fixed before this run): TRAFFIC-LINKED :<=> checks
  pass AND Pr(beta_H + beta_L > 0 | y) >= 0.95, because the two standardised classes share the weekly cycle (VIF 2.5) and split it;
  FREIGHT-LINKED keeps its rule on beta_H alone and takes precedence. (4) default 14,000 iterations (v0.2 R-hat 1.013 on sigma and A).
Kept from v0.2: rotated axis log(sigma^2 c); seasonal nugget; Yeo-Johnson (on by default; near-identity on these data); holdout 0.20;
  checks R-hat <= 1.01, ESS >= 400, held-out coverage in [0.90, 0.98]; LOWO coverage by season reported, outside [0.85, 0.99] flags the verdict.
Covariance: C = sigma^2 psi^-1 exp(-c h psi^(-b/2)), psi = A|u|^(2 alpha) + 1 (Gneiting 2002 eq. 14; valid for d = 2).
Usage: python hh_l1_joint_v3.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR --weights met/hh_linesource_weight_hourly_v2.csv
         --iters 14000 --chains 4 --tag no2 [--nu 4] [--gauss] [--classes]      |  --selftest
Needs hh_l1_joint.py v0.1.1 and hh_l1_classes.py for loaders. Output: met/l1_joint3_<tag>_v1.csv, draws met/l1_joint3_<tag>_draws_v1.npz."""
import argparse, math, os, sys, types
import numpy as np, pandas as pd
from scipy import linalg, stats
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
REC = ("woodville", "hudson", "ogeecheeton")
OPT = dict(yj=True, season=True, t=True, nu=4.0, holdout=0.20)
HOOK = types.SimpleNamespace()
NAMES = ("sigma", "tau_cool", "c", "A", "alpha", "b", "tau_warm")
def gneiting(H, U, sig, c, A, al, b):
    psi = A * np.abs(U) ** (2 * al) + 1.0; return sig ** 2 / psi * np.exp(-c * H / psi ** (b / 2))
def to_theta(z):
    sig = math.exp(z[0]); c = math.exp(z[2]) / sig ** 2; t2 = math.exp(z[6]) if OPT["season"] else math.exp(z[1])
    return np.array([sig, math.exp(z[1]), c, math.exp(z[3]), 1 / (1 + math.exp(-z[4])), 1 / (1 + math.exp(-z[5])), t2])
def log_prior(z):
    th = to_theta(z); lc = math.log(th[2])
    if not (math.log(1 / 20) <= lc <= math.log(2) and math.log(1 / 60) <= z[3] <= math.log(2)): return -np.inf
    lp = stats.halfnorm.logpdf(th[0]) + z[0] + stats.halfnorm.logpdf(th[1]) + z[1]
    lp += (stats.halfnorm.logpdf(th[6]) + z[6]) if OPT["season"] else stats.norm.logpdf(z[6])
    al, b = th[4], th[5]; return lp + stats.beta.logpdf(al, 2, 2) + math.log(al * (1 - al)) + math.log(b * (1 - b))
def parts(z, H, U, warm, om):
    th = to_theta(z); tau = np.where(warm, th[6], th[1]); return gneiting(H, U, th[0], th[2], th[3], th[4], th[5]), tau ** 2 / om
def loglik(z, y, X, H, U, warm, om, V0):
    G, d = parts(z, H, U, warm, om); M = G + V0 * X @ X.T + np.diag(d)
    try: L = linalg.cholesky(M, lower=True)
    except linalg.LinAlgError: return -np.inf, None
    a = linalg.solve_triangular(L, y, lower=True); return -0.5 * a @ a - np.log(np.diag(L)).sum(), L
def omega_update(z, y, X, H, U, warm, om, V0, L, rng):
    G, d = parts(z, H, U, warm, om); Kf = G + V0 * X @ X.T; n = len(y)
    Lf = linalg.cholesky(Kf + 1e-8 * np.eye(n), lower=True); u1 = Lf @ rng.normal(size=n); u2 = np.sqrt(d) * rng.normal(size=n)
    eps = u2 - d * linalg.cho_solve((L, True), u1 + u2 - y); th = to_theta(z); tau2 = np.where(warm, th[6], th[1]) ** 2; nu = OPT["nu"]
    return rng.gamma((nu + 1) / 2, 2 / (nu + eps ** 2 / tau2))
def chain(y, X, H, U, warm, V0, iters, rng, z0):
    p = len(z0); z = z0.copy(); om = np.ones(len(y)); ll, L = loglik(z, y, X, H, U, warm, om, V0); lp = ll + log_prior(z)
    out = np.empty((iters, p)); S = np.diag([0.1] * p) ** 2; acc = 0; Om = np.zeros(len(y)); k = 0
    for i in range(iters):
        if i >= 200 and i % 100 == 0: S = np.cov(out[i // 4:i].T) * 2.38 ** 2 / p + 1e-6 * np.eye(p)
        zp = rng.multivariate_normal(z, S); lpp = log_prior(zp)
        if np.isfinite(lpp):
            llp, Lp = loglik(zp, y, X, H, U, warm, om, V0); lpp += llp
            if math.log(rng.random()) < lpp - lp: z, lp, L = zp, lpp, Lp; acc += 1
        if OPT["t"] and i % 5 == 4:
            om = omega_update(z, y, X, H, U, warm, om, V0, L, rng); ll, L = loglik(z, y, X, H, U, warm, om, V0); lp = ll + log_prior(z)
            if i >= iters // 2: Om += om; k += 1
        out[i] = z
    return out, acc / iters, (Om / max(k, 1) if k else om)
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
    Z = R[["lws", "H", "L"]]; Z = (Z - Z.mean()) / Z.std(); return R, y, pd.concat([S, Mo, Z], axis=1), 1.0
HOOK.design = design
def transform(y, tr):
    lam = 1.0; yt = y.copy()
    if OPT["yj"]: _, lam = stats.yeojohnson(y[tr]); yt = stats.yeojohnson(y, lmbda=lam)
    return (yt - yt[tr].mean()) / yt[tr].std(), lam
def beta_draw(z, y, X, H, U, warm, om, V0, rng):
    G, d = parts(z, H, U, warm, om); L = linalg.cholesky(G + np.diag(d), lower=True); Xi = linalg.cho_solve((L, True), X)
    Vb = linalg.inv(X.T @ Xi + np.eye(X.shape[1]) / V0); m = Vb @ (Xi.T @ y); return rng.multivariate_normal(m, (Vb + Vb.T) / 2)
def interval_hits(z, b, y, X, Hd, Ud, warm, tr_idx, te_idx, rng):
    th = to_theta(z); G = gneiting(Hd, Ud, th[0], th[2], th[3], th[4], th[5]); tau = np.where(warm, th[6], th[1])
    oo, nn = te_idx, tr_idx; Kn = G[np.ix_(nn, nn)] + np.diag(tau[nn] ** 2 * (OPT["nu"] / (OPT["nu"] - 2) if OPT["t"] else 1.0))
    Ln = linalg.cholesky(Kn, lower=True); Kon = G[np.ix_(oo, nn)]; r = y - X @ b
    mu = X[oo] @ b + Kon @ linalg.cho_solve((Ln, True), r[nn]); vf = np.maximum(np.diag(G[np.ix_(oo, oo)]) - (Kon * linalg.cho_solve((Ln, True), Kon.T).T).sum(1), 1e-12)
    if OPT["t"]:
        sim = mu[:, None] + np.sqrt(vf)[:, None] * rng.normal(size=(len(oo), 400)) + tau[oo][:, None] * rng.standard_t(OPT["nu"], size=(len(oo), 400))
        lo, hi = np.percentile(sim, 2.5, axis=1), np.percentile(sim, 97.5, axis=1)
    else:
        s = np.sqrt(vf + tau[oo] ** 2); lo, hi = mu - 1.96 * s, mu + 1.96 * s
    return (y[oo] >= lo) & (y[oo] <= hi)
def run(D, xy, Hcols, Lcols, iters=14000, chains=4, seed=8903, tag="x"):
    rng = np.random.default_rng(seed); sites = [s for s in REC if f"e_{s}" in D]
    R, yraw, Xdf, _ = HOOK.design(D, sites, Hcols, Lcols); X = Xdf.values
    wk = R.day.dt.to_period("W-SUN"); weeks = wk.unique(); hold = set(rng.choice(weeks, max(1, int(OPT["holdout"] * len(weeks))), replace=False))
    te = np.array([w in hold for w in wk]); tr = ~te; y, lam = transform(yraw, tr); warm = R.month.between(4, 9).values
    if OPT["season"] and (warm.all() or not warm.any()): OPT["season"] = False; print("one season only: seasonal nugget off")
    P = np.array([xy[sites[j]] for j in R.site]); Hd = np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1))
    t = (R.day - R.day.min()).dt.days.values.astype(float); Ud = np.abs(t[:, None] - t[None, :]); I = np.ix_(tr, tr); V0 = 10.0
    z0 = np.array([0.0, -0.5, math.log(0.3), math.log(0.2), 0.0, 0.0, -0.5]); C = []; OM = []
    for k in range(chains):
        out, a, om = chain(y[tr], X[tr], Hd[I], Ud[I], warm[tr], V0, iters, rng, z0 + rng.normal(0, 0.2, 7)); C.append(out[iters // 2:]); OM.append(om)
        print(f"chain {k + 1}: acceptance {a:.2f}", flush=True)
    C = np.array(C); om = np.mean(OM, axis=0); act = [i for i in range(7) if OPT["season"] or i != 6]
    diag = {NAMES[i]: rhat_ess(np.array([to_theta(z)[i] for z in C.reshape(-1, 7)]).reshape(C.shape[:2])) for i in act}
    flat = C.reshape(-1, 7); idx = rng.choice(len(flat), min(400, len(flat)), replace=False)
    B = np.array([beta_draw(z, y[tr], X[tr], Hd[I], Ud[I], warm[tr], om, V0, rng) for z in flat[idx]])
    jH, jL = list(Xdf.columns).index("H"), list(Xdf.columns).index("L"); tri, tei = np.where(tr)[0], np.where(te)[0]
    cov95 = float(np.mean([interval_hits(z, b, y, X, Hd, Ud, warm, tri, tei, rng) for z, b in zip(flat[idx[:60]], B[:60])])) if te.any() else np.nan
    low = []; wa = wk.values
    for z, b in zip(flat[idx[:10]], B[:10]):
        for w in weeks:
            o = np.where(wa == w)[0]; n = np.where(wa != w)[0]; low += list(zip(warm[o], interval_hits(z, b, y, X, Hd, Ud, warm, n, o, rng)))
    lw = pd.DataFrame(low, columns=["warm", "hit"]).groupby("warm").hit.mean()
    ok = all(v[0] <= 1.01 and v[1] >= 400 for v in diag.values()) and 0.90 <= cov95 <= 0.98; flag = any(not (0.85 <= v <= 0.99) for v in lw.values)
    bh, bl = B[:, jH], B[:, jL]; prH = float((bh > 0).mean()); prS = float((bh + bl > 0).mean()); th = np.array([to_theta(z) for z in flat])
    tail = " [LOWO season FLAG]" if flag else ""
    verdict = (("FREIGHT-LINKED" if prH >= 0.95 else ("TRAFFIC-LINKED" if prS >= 0.95 else "UNRESOLVED")) + tail) if ok else "CHECKS-FAILED (no verdict)"
    S = dict(tag=tag, n=len(y), n_train=int(tr.sum()), weeks_held=len(hold), nu=OPT["nu"] if OPT["t"] else np.inf, yj_lambda=lam,
             share_omega_below_half=float((om < 0.5).mean()), share_omega_below_half_cool=float((om[~warm[tr]] < 0.5).mean()) if (~warm[tr]).any() else np.nan,
             beta_H_med=float(np.median(bh)), beta_H_lo=float(np.percentile(bh, 2.5)), beta_H_hi=float(np.percentile(bh, 97.5)), Pr_betaH_pos=prH,
             beta_L_med=float(np.median(bl)), Pr_betaL_pos=float((bl > 0).mean()), Pr_sum_pos=prS, Pr_H_gt_L=float((bh > bl).mean()),
             b_sep_med=float(np.median(th[:, 5])), b_lo=float(np.percentile(th[:, 5], 2.5)), b_hi=float(np.percentile(th[:, 5], 97.5)),
             tau_ratio_warm_cool=float(np.median(th[:, 6] / th[:, 1])), coverage95=cov95, lowo_cool=float(lw.get(False, np.nan)), lowo_warm=float(lw.get(True, np.nan)),
             checks_pass=ok, verdict=verdict, **{f"rhat_{k}": v[0] for k, v in diag.items()}, **{f"ess_{k}": v[1] for k, v in diag.items()})
    S["_draws"] = dict(theta=th, beta=B, omega=om); return S, th, B
def selftest():
    rng = np.random.default_rng(4); days = pd.date_range("2024-01-01", periods=60); xy = {"woodville": np.array([0.0, 0.0]), "hudson": np.array([1.5, 1.0]), "ogeecheeton": np.array([3.0, -1.0])}
    dow = days.dayofweek.values; Hd = np.where(dow < 5, 3000, 700) * rng.lognormal(0, .1, 60); Ld = np.where(dow < 5, 20000, 15000) * rng.lognormal(0, .1, 60)
    P = np.array([xy[s] for s in REC for _ in days]); tt = np.tile(np.arange(60), 3).astype(float)
    K = gneiting(np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)), np.abs(tt[:, None] - tt[None]), 0.5, 0.5, 0.3, 0.5, 0.8) + 1e-8 * np.eye(180)
    eta = linalg.cholesky(K, lower=True) @ rng.normal(size=180); zH = (Hd - Hd.mean()) / Hd.std()
    D = pd.DataFrame(index=days); D["lws"] = rng.normal(1, .3, 60); D["H"] = Hd; D["L"] = Ld
    for j, s in enumerate(REC): D[f"e_{s}"] = 0.5 * zH + eta[j * 60:(j + 1) * 60] + 0.3 * rng.standard_t(2.5, 60)
    res = {}
    for nm, tflag in (("gauss", False), ("t4", True)):
        OPT.update(t=tflag, season=True, yj=False); S, _, _ = run(D, xy, {s: "H" for s in REC}, {s: "L" for s in REC}, iters=500, chains=1, tag=nm); res[nm] = S
    OPT.update(t=True, season=True, yj=True)
    g, t4 = res["gauss"], res["t4"]
    assert t4["share_omega_below_half"] > g["share_omega_below_half"] and t4["Pr_sum_pos"] >= 0.95 and t4["lowo_cool"] >= g["lowo_cool"] - 0.02, (g, t4)
    print("selftest ok: planted t(2.5) nugget: Gaussian-nugget LOWO coverage %.2f, t4-nugget %.2f; %.0f%% of days down-weighted (omega < 0.5); "
          "Pr(beta_H+beta_L>0) %.3f; short chains, so the R-hat/ESS gate is reported, not asserted" % (g["lowo_cool"], t4["lowo_cool"], 100 * t4["share_omega_below_half"], t4["Pr_sum_pos"]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649"); ap.add_argument("--weights")
    ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--iters", type=int, default=14000); ap.add_argument("--chains", type=int, default=4)
    ap.add_argument("--nu", type=float, default=4.0); ap.add_argument("--gauss", action="store_true"); ap.add_argument("--tag", default="no2"); ap.add_argument("--classes", action="store_true")
    ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    OPT.update(t=not a.gauss, nu=a.nu)
    import importlib; j1 = importlib.import_module("hh_l1_joint"); cl = importlib.import_module("hh_l1_classes")
    if not hasattr(j1, "CODE"): sys.exit("hh_l1_joint.py is v0.1: run python patch_l1_v011.py first")
    D, xy, Hc, Lc = cl.build(j1, a); os.makedirs("met", exist_ok=True); pd.set_option("display.width", 240)
    if a.classes:
        def fits_run(D_, xy_, Hc_, Lc_, it, ch, tag):
            S, th, B = run(D_, xy_, Hc_, Lc_, it, ch, tag=tag); S.pop("_draws", None); return S, th, B
        HOOK.run = fits_run; T = cl.fits(HOOK, D, xy, Hc, Lc, a.iters, a.chains, a.tag); T.to_csv(f"met/l1_classes3_{a.tag}_v1.csv", index=False)
        print(T.drop(columns=[c for c in T.columns if c.startswith(("rhat_", "ess_"))]).T.to_string()); print("class verdict:", T.class_verdict.iloc[0])
    else:
        S, th, B = run(D, xy, Hc, Lc, a.iters, a.chains, tag=a.tag); dr = S.pop("_draws")
        np.savez(f"met/l1_joint3_{a.tag}_draws_v1.npz", **dr); pd.DataFrame([S]).to_csv(f"met/l1_joint3_{a.tag}_v1.csv", index=False); print(pd.Series(S).to_string())
