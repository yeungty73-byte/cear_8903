#!/usr/bin/env python
r"""hh_l1_bb.py v0.1 (2026-10-18, CEAR v1.0.29) -- L1 without a likelihood: the Bayesian bootstrap over weeks (Dirichlet weights).
Question it answers: does the weekly truck cycle move the NO2 excess, when no distribution is assumed for the excess at all?
Prior and posterior: the unknown joint distribution F of week-blocks (all receptor-days of one W-SUN week) gets a Dirichlet-process prior
  in the limit of zero concentration; the posterior is then F | data ~ sum_w pi_w delta_{week w}, pi ~ Dirichlet(1, ..., 1) (Rubin 1981;
  Ferguson 1973). The estimand is a functional of F, not a parameter of a likelihood:
  theta(F) = argmin_b E_F[(y - x'b)^2], x = (site, month effects, log wind speed, H~, L~ standardised), i.e. the linear projection.
  Each draw of pi gives one weighted least-squares solve; 4,000 draws give the posterior of beta_H, beta_L and beta_H + beta_L.
Assumptions, checked: BB1 week-blocks exchangeable: |corr of adjacent weekly mean residuals| <= 0.2, else blocks become two weeks (action);
  BB2 >= 30 blocks in every fit, else that fit is reported as too thin; BB3 support: the posterior puts mass only on observed weeks, so a
  regime absent from the record (a port closure, a hurricane week) cannot appear in it -- stated, not testable.
Rules (fixed before the run, same grades as tab:programme): FREIGHT-LINKED-BB :<=> Pr(beta_H > 0 | data) >= 0.95;
  TRAFFIC-LINKED-BB :<=> Pr(beta_H + beta_L > 0 | data) >= 0.95; otherwise unresolved. Fits: pooled (site effects), each receptor, each season.
Old method beside it: the GP models of hh_l1_joint_v2/v3 (likelihood-based), whose checks have failed on coverage.
Usage: python hh_l1_bb.py --daily met/weekend_daily_no2_v1.csv --drakewell DIR --weights met/hh_linesource_weight_hourly_v2.csv --tag no2 [--B 4000]
       python hh_l1_bb.py --selftest
Output: met/l1_bb_<tag>_v1.csv (one row per fit), met/l1_bb_<tag>_draws_v1.npz, met/l1_design_<tag>_v1.csv (the stacked design, for native analysis)."""
import argparse, os, sys
import numpy as np, pandas as pd
REC = ("woodville", "hudson", "ogeecheeton")
def stack(D, Hc, Lc):
    rows = []
    for s in REC:
        if f"e_{s}" not in D: continue
        d = D.dropna(subset=[f"e_{s}", "lws", Hc[s], Lc[s]])
        rows.append(pd.DataFrame(dict(site=s, day=d.index, y=d[f"e_{s}"].values, lws=d.lws.values, H=d[Hc[s]].values, L=d[Lc[s]].values)))
    R = pd.concat(rows, ignore_index=True); R["day"] = pd.to_datetime(R.day); R["month"] = R.day.dt.month; R["wk"] = R.day.dt.to_period("W-SUN").astype(str)
    return R
def design(R):
    Z = R[["lws", "H", "L"]]; Z = (Z - Z.mean()) / Z.std()
    X = pd.concat([pd.get_dummies(R.site, prefix="s").astype(float), pd.get_dummies(R.month, prefix="m", drop_first=True).astype(float), Z], axis=1)
    X = X.loc[:, X.std() > 0] if X.shape[1] > 1 else X
    if not any(c.startswith("s_") for c in X): X.insert(0, "const", 1.0)
    return X
def bb(R, B, rng, block=1):
    X = design(R); Xv, y = X.values, R.y.values; jH, jL = list(X.columns).index("H"), list(X.columns).index("L")
    wks = np.array(sorted(R.wk.unique())); bid = {w: i // block for i, w in enumerate(wks)}; g = R.wk.map(bid).values; nb = g.max() + 1
    b0 = np.linalg.lstsq(Xv, y, rcond=None)[0]; res = y - Xv @ b0
    wm = pd.Series(res).groupby(R.wk.values).mean().reindex(wks).values; r1 = float(np.corrcoef(wm[:-1], wm[1:])[0, 1]) if len(wm) > 3 else np.nan
    out = np.empty((B, 2))
    for k in range(B):
        w = rng.dirichlet(np.ones(nb))[g]; sw = np.sqrt(w); b = np.linalg.lstsq(Xv * sw[:, None], y * sw, rcond=None)[0]; out[k] = b[jH], b[jL]
    return out, r1, nb
def fit(R, B, rng, label):
    out, r1, nb = bb(R, B, rng, 1); block = 1
    if np.isfinite(r1) and abs(r1) > 0.2: out, r1b, nb = bb(R, B, rng, 2); block = 2
    bh, bl = out[:, 0], out[:, 1]; s = bh + bl; prH, prS = float((bh > 0).mean()), float((s > 0).mean())
    thin = nb < 30; v = "TOO-THIN" if thin else ("FREIGHT-LINKED-BB" if prH >= 0.95 else ("TRAFFIC-LINKED-BB" if prS >= 0.95 else "UNRESOLVED"))
    return dict(fit=label, n=len(R), blocks=nb, block_weeks=block, BB1_adjacent_week_corr=r1, beta_H_med=float(np.median(bh)), beta_H_lo=float(np.percentile(bh, 2.5)),
                beta_H_hi=float(np.percentile(bh, 97.5)), Pr_betaH_pos=prH, beta_L_med=float(np.median(bl)), Pr_betaL_pos=float((bl > 0).mean()),
                sum_med=float(np.median(s)), sum_lo=float(np.percentile(s, 2.5)), sum_hi=float(np.percentile(s, 97.5)), Pr_sum_pos=prS, Pr_H_gt_L=float((bh > bl).mean()), verdict=v), out
def run(R, B=4000, seed=8903):
    rng = np.random.default_rng(seed); rows, draws = [], {}
    warm = R.month.between(4, 9)
    for label, sub in [("pooled", R)] + [(s, R[R.site == s]) for s in REC if (R.site == s).any()] + [("pooled_cool", R[~warm]), ("pooled_warm", R[warm])]:
        if len(sub) < 20: continue
        S, out = fit(sub.reset_index(drop=True), B, rng, label); rows.append(S); draws[label] = out
    return pd.DataFrame(rows), draws
def selftest():
    rng = np.random.default_rng(7); days = pd.date_range("2024-01-01", periods=420); dow = days.dayofweek.values
    H = np.where(dow < 5, 3000, 600) * rng.lognormal(0, .15, 420); L = np.where(dow < 5, 20000, 15500) * rng.lognormal(0, .1, 420)
    D = pd.DataFrame(index=days); D["lws"] = rng.normal(1, .3, 420); D["H"] = H; D["L"] = L; reg = np.convolve(rng.normal(size=440), np.ones(5) / 5, "same")[:420]
    for s in REC: D[f"e_{s}"] = 0.3 * (H - H.mean()) / H.std() + reg + rng.gamma(1.2, 0.6, 420) - 0.7
    R = stack(D, {s: "H" for s in REC}, {s: "L" for s in REC}); T, dr = run(R, B=600)
    P = T.set_index("fit"); assert P.loc["pooled", "Pr_betaH_pos"] >= 0.95 and P.loc["pooled", "verdict"] == "FREIGHT-LINKED-BB", T
    D0 = D.copy()
    for s in REC: D0[f"e_{s}"] = reg + rng.gamma(1.2, 0.6, 420) - 0.7
    T0, _ = run(stack(D0, {s: "H" for s in REC}, {s: "L" for s in REC}), B=600); p0 = T0.set_index("fit").loc["pooled"]
    assert p0.verdict in ("UNRESOLVED", "TRAFFIC-LINKED-BB", "FREIGHT-LINKED-BB") and 0.02 < p0.Pr_sum_pos < 0.98 or p0.verdict == "UNRESOLVED", T0
    print("selftest ok: planted truck effect on a skewed, autocorrelated excess -> pooled Pr(beta_H>0) %.3f, %s (block %d wk, adjacent-week corr %.2f); "
          "null fixture -> Pr(sum>0) %.2f, %s" % (P.loc["pooled", "Pr_betaH_pos"], P.loc["pooled", "verdict"], P.loc["pooled", "block_weeks"], P.loc["pooled", "BB1_adjacent_week_corr"], p0.Pr_sum_pos, p0.verdict))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649"); ap.add_argument("--weights")
    ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--B", type=int, default=4000); ap.add_argument("--tag", default="no2"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    import importlib; j1 = importlib.import_module("hh_l1_joint"); cl = importlib.import_module("hh_l1_classes"); D, xy, Hc, Lc = cl.build(j1, a)
    R = stack(D, Hc, Lc); T, dr = run(R, a.B); os.makedirs("met", exist_ok=True)
    T.to_csv(f"met/l1_bb_{a.tag}_v1.csv", index=False); np.savez(f"met/l1_bb_{a.tag}_draws_v1.npz", **dr); R.to_csv(f"met/l1_design_{a.tag}_v1.csv", index=False)
    pd.set_option("display.width", 240); print(T.round(4).to_string(index=False))
