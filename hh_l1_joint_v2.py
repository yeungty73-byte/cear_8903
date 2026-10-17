#!/usr/bin/env python
r"""hh_l1_joint_v2.py v0.2 (2026-10-17, CEAR v1.0.29) -- L1 joint Bayesian model, second form, run beside v0.1 (hh_l1_joint.py).
Why a second form: the first real NO2 run (joint, H-only, L-only; 1,014 receptor-days, 4 x 6,000 iterations) failed every check:
  held-out-week coverage 0.76 against [0.90, 0.98]; ESS 93-342 (sigma lowest, then A); R-hat up to 1.07 (sigma). The gate had flagged
  skew 1.15-1.32 in every receptor's excess (G5). Three changes, each tied to one failure, each switchable so v0.1 is reproduced:
  (1) ESS: sample phi = log(sigma^2 c) in place of log c (unit Jacobian). With three receptors only sigma^2 c is well identified
      (Banerjee, Carlin & Gelfand 2014, sec. 6.1.1.1), so the sigma-c ridge is rotated onto one axis and sigma no longer drifts along it.
  (2) Skew: Yeo-Johnson transform of the excess, lambda fitted on the training rows only (monotone increasing, so the sign of every
      beta keeps its meaning: Pr(beta_H > 0 | y) is a statement about the direction of the truck effect on the excess).
  (3) Coverage: a season-specific nugget (Apr-Sep vs Oct-Mar), because TEMPO daily excesses rest on 3-10 scan-hours whose count and
      noise vary with season; plus a leave-one-week-out (LOWO) coverage over every week, conditional on posterior draws, so a failure can
      be located by season instead of resting on six held-out weeks.
Model: y~ = YJ(y); y~_{s,d} = a_s + gamma_m(d) + kappa log U_d + beta_H Ht + beta_L Lt + eta + eps; eta ~ GP(0, C_Gneiting(c, A, alpha, b)),
  C = sigma^2 psi^-1 exp(-c h psi^(-b/2)), psi = A|u|^(2 alpha) + 1 (valid for d = 2: exponent 1 >= b d/2, Gneiting 2002 eq. 14);
  eps_{s,d} ~ N(0, tau_season(d)^2). beta integrated out (V0 = 10 I), drawn exactly afterwards.
Checks (unchanged thresholds, fixed before the rerun): split R-hat <= 1.01 and ESS >= 400 for every sampled parameter; held-out coverage in
  [0.90, 0.98] on 0.20 of weeks (was 0.10). Rule: FREIGHT-LINKED :<=> checks pass AND Pr(beta_H > 0 | y) >= 0.95. LOWO coverage by season
  is reported; a season outside [0.85, 0.99] is a FLAG on the verdict, not a new pass condition.
Usage: python hh_l1_joint_v2.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR --weights met/hh_linesource_weight_hourly_v2.csv
         --iters 10000 --chains 4 --tag no2 [--classes] [--no-yj] [--no-season] [--no-rotate]       |  --selftest
  --classes runs joint, H-only, L-only through hh_l1_classes.fits (rule R11). Needs hh_l1_joint.py v0.1.1 for coords and loaders.
Output: met/l1_joint2_<tag>_v1.csv, or met/l1_classes2_<tag>_v1.csv with --classes."""
import argparse, math, os, sys, types
import numpy as np, pandas as pd
from scipy import linalg, stats
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
REC = ("woodville", "hudson", "ogeecheeton"); CODE = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
OPT = dict(yj=True, season=True, rotate=True, holdout=0.20)
HOOK = types.SimpleNamespace()
NAMES = ("sigma", "tau_cool", "c", "A", "alpha", "b", "tau_warm")
def gneiting(H, U, sig, c, A, al, b):
    psi = A * np.abs(U) ** (2 * al) + 1.0; return sig ** 2 / psi * np.exp(-c * H / psi ** (b / 2))
def to_theta(z):
    sig = math.exp(z[0]); c = math.exp(z[2]) / sig ** 2 if OPT["rotate"] else math.exp(z[2])
    t2 = math.exp(z[6]) if OPT["season"] else math.exp(z[1])
    return np.array([sig, math.exp(z[1]), c, math.exp(z[3]), 1 / (1 + math.exp(-z[4])), 1 / (1 + math.exp(-z[5])), t2])
def log_prior(z):
    th = to_theta(z); lc = math.log(th[2])
    if not (math.log(1 / 20) <= lc <= math.log(2) and math.log(1 / 60) <= z[3] <= math.log(2)): return -np.inf
    lp = stats.halfnorm.logpdf(th[0]) + z[0] + stats.halfnorm.logpdf(th[1]) + z[1]
    if OPT["season"]: lp += stats.halfnorm.logpdf(th[6]) + z[6]
    else: lp += stats.norm.logpdf(z[6])
    al, b = th[4], th[5]; return lp + stats.beta.logpdf(al, 2, 2) + math.log(al * (1 - al)) + math.log(b * (1 - b))
def cov(z, H, U, warm):
    th = to_theta(z); tau = np.where(warm, th[6], th[1]); return gneiting(H, U, th[0], th[2], th[3], th[4], th[5]) + np.diag(tau ** 2)
def loglik(z, y, X, H, U, warm, V0):
    K = cov(z, H, U, warm) + V0 * X @ X.T
    try: L = linalg.cholesky(K, lower=True)
    except linalg.LinAlgError: return -np.inf
    a = linalg.solve_triangular(L, y, lower=True); return -0.5 * a @ a - np.log(np.diag(L)).sum()
def beta_draw(z, y, X, H, U, warm, V0, rng):
    L = linalg.cholesky(cov(z, H, U, warm), lower=True); Xi = linalg.cho_solve((L, True), X); P = X.T @ Xi + np.eye(X.shape[1]) / V0
    Vb = linalg.inv(P); m = Vb @ (Xi.T @ y); return rng.multivariate_normal(m, (Vb + Vb.T) / 2)
def chain(y, X, H, U, warm, V0, iters, rng, z0):
    p = len(z0); z = z0.copy(); lp = loglik(z, y, X, H, U, warm, V0) + log_prior(z); out = np.empty((iters, p)); S = np.diag([0.1] * p) ** 2; acc = 0
    for i in range(iters):
        if i >= 200 and i % 100 == 0: S = np.cov(out[i // 4:i].T) * 2.38 ** 2 / p + 1e-6 * np.eye(p)
        zp = rng.multivariate_normal(z, S); lpp = log_prior(zp)
        if np.isfinite(lpp):
            lpp += loglik(zp, y, X, H, U, warm, V0)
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
    Z = R[["lws", "H", "L"]]; Z = (Z - Z.mean()) / Z.std(); X = pd.concat([S, Mo, Z], axis=1)
    return R, y, X, 1.0
HOOK.design = design
def transform(y, tr):
    if not OPT["yj"]: lam = 1.0; yt = y.copy()
    else: _, lam = stats.yeojohnson(y[tr]); yt = stats.yeojohnson(y, lmbda=lam)
    mu, sd = yt[tr].mean(), yt[tr].std(); return (yt - mu) / sd, lam, sd
def run(D, xy, Hcols, Lcols, iters=10000, chains=4, seed=8903, tag="x"):
    rng = np.random.default_rng(seed); sites = [s for s in REC if f"e_{s}" in D]
    R, yraw, Xdf, _ = HOOK.design(D, sites, Hcols, Lcols); X = Xdf.values
    wk = R.day.dt.to_period("W-SUN"); weeks = wk.unique(); hold = set(rng.choice(weeks, max(1, int(OPT["holdout"] * len(weeks))), replace=False))
    te = np.array([w in hold for w in wk]); tr = ~te; y, lam, ysd = transform(yraw, tr)
    if OPT["season"] and (R.month.between(4, 9).all() or not R.month.between(4, 9).any()): OPT["season"] = False; print("one season only: seasonal nugget off")
    sk_raw, sk_t = float(stats.skew(yraw[tr])), float(stats.skew(y[tr])); warm = R.month.between(4, 9).values
    P = np.array([xy[sites[j]] for j in R.site]); Hd = np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1))
    t = (R.day - R.day.min()).dt.days.values.astype(float); Ud = np.abs(t[:, None] - t[None, :])
    I = np.ix_(tr, tr); V0 = 10.0; z0 = np.array([0.0, -0.5, math.log(0.3), math.log(0.2), 0.0, 0.0, -0.5]); C = []
    for k in range(chains):
        out, a = chain(y[tr], X[tr], Hd[I], Ud[I], warm[tr], V0, iters, rng, z0 + rng.normal(0, 0.2, 7)); C.append(out[iters // 2:])
        print(f"chain {k + 1}: acceptance {a:.2f}", flush=True)
    C = np.array(C); act = [i for i in range(7) if OPT["season"] or i != 6]
    diag = {NAMES[i]: rhat_ess(np.array([to_theta(z)[i] for z in C.reshape(-1, 7)]).reshape(C.shape[:2])) for i in act}
    flat = C.reshape(-1, 7); idx = rng.choice(len(flat), min(400, len(flat)), replace=False)
    B = np.array([beta_draw(z, y[tr], X[tr], Hd[I], Ud[I], warm[tr], V0, rng) for z in flat[idx]])
    jH, jL = list(Xdf.columns).index("H"), list(Xdf.columns).index("L"); cover = []
    for z, b in zip(flat[idx[:100]], B[:100]):
        K = cov(z, Hd, Ud, warm); r = y - X @ b; Ktt, Ket = K[I], K[np.ix_(te, tr)]; Lc = linalg.cholesky(Ktt, lower=True)
        mu = X[te] @ b + Ket @ linalg.cho_solve((Lc, True), r[tr]); var = np.diag(K[np.ix_(te, te)]) - (Ket * linalg.cho_solve((Lc, True), Ket.T).T).sum(1)
        cover.append(np.abs(y[te] - mu) <= 1.96 * np.sqrt(np.maximum(var, 1e-12)))
    cov95 = float(np.mean(cover)) if te.any() else np.nan
    low = []; wk_all = wk.values
    for z, b in zip(flat[idx[:12]], B[:12]):
        K = cov(z, Hd, Ud, warm); r = y - X @ b
        for w in weeks:
            o = wk_all == w; n = ~o; Ln = linalg.cholesky(K[np.ix_(n, n)], lower=True); Kon = K[np.ix_(o, n)]
            mu = X[o] @ b + Kon @ linalg.cho_solve((Ln, True), r[n]); var = np.diag(K[np.ix_(o, o)]) - (Kon * linalg.cho_solve((Ln, True), Kon.T).T).sum(1)
            for wm, hit in zip(warm[o], np.abs(y[o] - mu) <= 1.96 * np.sqrt(np.maximum(var, 1e-12))): low.append((wm, hit))
    LW = pd.DataFrame(low, columns=["warm", "hit"]); lw = LW.groupby("warm").hit.mean()
    ok = all(v[0] <= 1.01 and v[1] >= 400 for v in diag.values()) and 0.90 <= cov95 <= 0.98
    prH = float((B[:, jH] > 0).mean()); prL = float((B[:, jL] > 0).mean()); th = np.array([to_theta(z) for z in flat])
    flag = any(not (0.85 <= v <= 0.99) for v in lw.values)
    verdict = ((("FREIGHT-LINKED" if prH >= 0.95 else "UNRESOLVED") + (" [LOWO season FLAG]" if flag else "")) if ok else "CHECKS-FAILED (no verdict)")
    S = dict(tag=tag, n=len(y), n_train=int(tr.sum()), weeks_held=len(hold), yj_lambda=lam, skew_raw=sk_raw, skew_transformed=sk_t,
             beta_H_med=float(np.median(B[:, jH])), beta_H_lo=float(np.percentile(B[:, jH], 2.5)), beta_H_hi=float(np.percentile(B[:, jH], 97.5)), Pr_betaH_pos=prH,
             beta_L_med=float(np.median(B[:, jL])), Pr_betaL_pos=prL, b_sep_med=float(np.median(th[:, 5])), b_lo=float(np.percentile(th[:, 5], 2.5)), b_hi=float(np.percentile(th[:, 5], 97.5)),
             tau_ratio_warm_cool=float(np.median(th[:, 6] / th[:, 1])), coverage95=cov95, lowo_cool=float(lw.get(False, np.nan)), lowo_warm=float(lw.get(True, np.nan)),
             checks_pass=ok, verdict=verdict, **{f"rhat_{k}": v[0] for k, v in diag.items()}, **{f"ess_{k}": v[1] for k, v in diag.items()})
    return S, th, B
def selftest():
    rng = np.random.default_rng(11); days = pd.date_range("2024-01-01", periods=84); xy = {"woodville": np.array([0.0, 0.0]), "hudson": np.array([1.5, 1.0]), "ogeecheeton": np.array([3.0, -1.0])}
    dow = days.dayofweek.values; Hd = np.where(dow < 5, 3000, 700) * rng.lognormal(0, .1, len(days)); Ld = np.where(dow < 5, 20000, 15000) * rng.lognormal(0, .1, len(days))
    P = np.array([xy[s] for s in REC for _ in days]); tt = np.tile(np.arange(len(days)), 3).astype(float)
    K = gneiting(np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)), np.abs(tt[:, None] - tt[None]), 0.6, 0.5, 0.3, 0.5, 0.8) + 1e-8 * np.eye(len(tt))
    eta = linalg.cholesky(K, lower=True) @ rng.normal(size=len(tt)); zH = (Hd - Hd.mean()) / Hd.std()
    D = pd.DataFrame(index=days); D["lws"] = rng.normal(1, .3, len(days)); D["H"] = Hd; D["L"] = Ld
    for j, s in enumerate(REC):
        lat = 0.5 * zH + eta[j * len(days):(j + 1) * len(days)] + rng.normal(0, .3, len(days)); D[f"e_{s}"] = np.exp(0.6 * lat)
    res = {}
    for nm, o in (("v0.1 form", dict(yj=False, season=False, rotate=False)), ("v0.2 form", dict(yj=True, season=True, rotate=True))):
        OPT.update(o); S, _, _ = run(D, xy, {s: "H" for s in REC}, {s: "L" for s in REC}, iters=700, chains=2, tag=nm); res[nm] = S
    OPT.update(yj=True, season=True, rotate=True)
    orig = HOOK.design
    def des(*args):
        R_, y_, X_, s_ = orig(*args); X_ = X_.copy(); X_["L"] = 0.0; return R_, y_, X_, s_
    HOOK.design = des
    try: S1, _, _ = run(D, xy, {s: "H" for s in REC}, {s: "L" for s in REC}, iters=300, chains=1, tag="zero")
    finally: HOOK.design = orig
    assert abs(S1["beta_L_med"]) < 3 * 10 ** 0.5 and HOOK.design is design, S1
    a, b = res["v0.1 form"], res["v0.2 form"]
    assert abs(b["skew_transformed"]) < abs(a["skew_transformed"]) and b["Pr_betaH_pos"] >= 0.95, (a, b)
    print("selftest ok: planted skewed excess (skew %.2f): v0.2 Yeo-Johnson lambda %.2f -> skew %.2f; Pr(beta_H>0) %.3f (v0.1 form %.3f); "
          "LOWO coverage cool/warm %.2f/%.2f (v0.1 form %.2f/%.2f); zeroed-class hook works; short chains, so the R-hat/ESS gate is reported, not asserted"
          % (a["skew_raw"], b["yj_lambda"], b["skew_transformed"], b["Pr_betaH_pos"], a["Pr_betaH_pos"], b["lowo_cool"], b["lowo_warm"], a["lowo_cool"], a["lowo_warm"]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649"); ap.add_argument("--weights")
    ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--iters", type=int, default=10000); ap.add_argument("--chains", type=int, default=4)
    ap.add_argument("--tag", default="no2"); ap.add_argument("--classes", action="store_true"); ap.add_argument("--no-yj", action="store_true"); ap.add_argument("--no-season", action="store_true")
    ap.add_argument("--no-rotate", action="store_true"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    OPT.update(yj=not a.no_yj, season=not a.no_season, rotate=not a.no_rotate)
    import importlib; j1 = importlib.import_module("hh_l1_joint"); cl = importlib.import_module("hh_l1_classes")
    if not hasattr(j1, "CODE"): sys.exit("hh_l1_joint.py is v0.1: run python patch_l1_v011.py first")
    D, xy, Hc, Lc = cl.build(j1, a); os.makedirs("met", exist_ok=True); pd.set_option("display.width", 240)
    if a.classes:
        def fits_run(D_, xy_, Hc_, Lc_, it, ch, tag): return run(D_, xy_, Hc_, Lc_, it, ch, tag=tag)
        HOOK.run = fits_run; T = cl.fits(HOOK, D, xy, Hc, Lc, a.iters, a.chains, a.tag); T.to_csv(f"met/l1_classes2_{a.tag}_v1.csv", index=False)
        print(T.drop(columns=[c for c in T.columns if c.startswith(("rhat_", "ess_"))]).T.to_string()); print("class verdict:", T.class_verdict.iloc[0])
    else:
        S, th, B = run(D, xy, Hc, Lc, a.iters, a.chains, tag=a.tag); pd.DataFrame([S]).to_csv(f"met/l1_joint2_{a.tag}_v1.csv", index=False); print(pd.Series(S).to_string())
