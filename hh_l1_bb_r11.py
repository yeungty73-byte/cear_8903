#!/usr/bin/env python
r"""hh_l1_bb_r11.py v0.1 (2026-10-18, CEAR v1.0.29) -- one-class fits beside the joint Bayesian-bootstrap fit for L1 (class robustness).
Why: in the joint fit the light-vehicle coefficient is negative (Pr(beta_L > 0) 0.01-0.22) while heavy and light volumes correlate
(VIF 2.5), so the heavy-truck verdict could owe part of its size to suppression. The verdict is class-robust only if heavy trucks alone
give the same sign. Input: met/l1_design_<tag>_v1.csv written by hh_l1_bb.py (no Drakewell or weight files are needed again).
Fits (pooled with site effects, and each receptor), identical Dirichlet week-block weights, blocks of 2 weeks where the adjacent-week
residual correlation of the joint fit exceeds 0.2 in magnitude (the joint fit's rule), >= 30 blocks required:
  joint  : y ~ site + month + log wind + H~ + L~        H-only : drop L~        L-only : drop H~
Rule (fixed before the run): CLASS-ROBUST-BB :<=> Pr(beta_H > 0) >= 0.95 in joint AND H-only;
  SUPPRESSION-SUSPECT :<=> the posterior medians of beta_H in joint and H-only differ in sign; otherwise UNRESOLVED.
Also reported: the H-only to joint ratio of medians (how much of the joint size depends on holding cars fixed).
Usage: python hh_l1_bb_r11.py --design met/l1_design_no2_v1.csv --tag no2 [--B 4000]  |  --selftest"""
import argparse, os, sys
import numpy as np, pandas as pd
def X_of(R, cols):
    Z = R[cols]; Z = (Z - Z.mean()) / Z.std()
    X = pd.concat([pd.get_dummies(R.site, prefix="s").astype(float), pd.get_dummies(R.month, prefix="m", drop_first=True).astype(float), Z], axis=1)
    X = X.loc[:, X.std() > 0] if R.site.nunique() > 1 else X.loc[:, (X.std() > 0) | X.columns.isin(cols)]
    if R.site.nunique() == 1: X.insert(0, "const", 1.0)
    return X
def draws(R, cols, B, rng, block):
    X = X_of(R, cols); Xv, y = X.values, R.y.values; wks = np.array(sorted(R.wk.unique())); g = R.wk.map({w: i // block for i, w in enumerate(wks)}).values; nb = g.max() + 1
    out = np.empty((B, len(cols)))
    for k in range(B):
        sw = np.sqrt(rng.dirichlet(np.ones(nb))[g]); b = np.linalg.lstsq(Xv * sw[:, None], y * sw, rcond=None)[0]; out[k] = [b[list(X.columns).index(c)] for c in cols]
    return out, nb
def adjacent_corr(R):
    X = X_of(R, ["lws", "H", "L"]); res = R.y.values - X.values @ np.linalg.lstsq(X.values, R.y.values, rcond=None)[0]
    wm = pd.Series(res).groupby(R.wk.values).mean().sort_index().values; return float(np.corrcoef(wm[:-1], wm[1:])[0, 1])
def run(R, B=4000, seed=8903):
    rng = np.random.default_rng(seed); rows = []
    for label, sub in [("pooled", R)] + [(s, R[R.site == s]) for s in sorted(R.site.unique())]:
        sub = sub.reset_index(drop=True); r1 = adjacent_corr(sub); block = 2 if abs(r1) > 0.2 else 1
        J, nb = draws(sub, ["lws", "H", "L"], B, rng, block); Ho, _ = draws(sub, ["lws", "H"], B, rng, block); Lo, _ = draws(sub, ["lws", "L"], B, rng, block)
        bj, bh, bl = J[:, 1], Ho[:, 1], Lo[:, 1]; pj, ph = float((bj > 0).mean()), float((bh > 0).mean())
        v = "TOO-THIN" if nb < 30 else ("CLASS-ROBUST-BB" if pj >= 0.95 and ph >= 0.95 else ("SUPPRESSION-SUSPECT" if np.sign(np.median(bj)) != np.sign(np.median(bh)) else "UNRESOLVED"))
        rows.append(dict(fit=label, n=len(sub), blocks=nb, block_weeks=block, adjacent_week_corr=r1, joint_beta_H_med=float(np.median(bj)), joint_Pr_H_pos=pj,
                         joint_beta_L_med=float(np.median(J[:, 2])), joint_Pr_L_pos=float((J[:, 2] > 0).mean()), Honly_beta_H_med=float(np.median(bh)),
                         Honly_lo=float(np.percentile(bh, 2.5)), Honly_hi=float(np.percentile(bh, 97.5)), Honly_Pr_H_pos=ph, ratio_Honly_to_joint=float(np.median(bh) / np.median(bj)),
                         Lonly_beta_L_med=float(np.median(bl)), Lonly_Pr_L_pos=float((bl > 0).mean()), verdict=v))
    return pd.DataFrame(rows)
def selftest():
    rng = np.random.default_rng(3); days = pd.date_range("2024-01-01", periods=420); dow = days.dayofweek.values
    H = np.where(dow < 5, 3000, 600) * rng.lognormal(0, .15, 420); L = 0.6 * (H - H.mean()) / H.std() * 900 + 18000 + rng.normal(0, 700, 420)
    rows = []
    for s in ("a", "b", "c"):
        e = 0.4 * (H - H.mean()) / H.std() - 0.25 * (L - L.mean()) / L.std() + np.convolve(rng.normal(size=440), np.ones(4) / 4, "same")[:420] + rng.gamma(1.3, .5, 420)
        rows.append(pd.DataFrame(dict(site=s, day=days, y=e, lws=rng.normal(1, .3, 420), H=H, L=L)))
    R = pd.concat(rows, ignore_index=True); R["month"] = R.day.dt.month; R["wk"] = R.day.dt.to_period("W-SUN").astype(str)
    T = run(R, B=400).set_index("fit"); p = T.loc["pooled"]
    assert p.verdict == "CLASS-ROBUST-BB" and p.joint_Pr_L_pos < 0.05 and 0 < p.ratio_Honly_to_joint < 1, T
    zH = (H - H.mean()) / H.std(); zL = 0.8 * zH + 0.6 * rng.normal(size=420); R2 = R.copy(); R2["L"] = np.tile(18000 + 900 * zL, 3)
    R2["y"] = np.tile(0.2 * zH - 0.6 * zL, 3) + rng.normal(0, .3, len(R2)); q = run(R2, B=400).set_index("fit").loc["pooled"]
    assert q.verdict == "SUPPRESSION-SUSPECT", q
    print("selftest ok: planted heavy effect with a negative light term -> %s (joint %.3f, heavy-only %.3f, ratio %.2f); suppression fixture (heavy term positive only beside cars) -> %s"
          % (p.verdict, p.joint_Pr_H_pos, p.Honly_Pr_H_pos, p.ratio_Honly_to_joint, q.verdict))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--design"); ap.add_argument("--tag", default="no2"); ap.add_argument("--B", type=int, default=4000); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.design: selftest(); sys.exit()
    R = pd.read_csv(a.design, parse_dates=["day"]); R["wk"] = R.wk.astype(str); T = run(R, a.B)
    os.makedirs("met", exist_ok=True); T.to_csv(f"met/l1_bb_r11_{a.tag}_v1.csv", index=False); pd.set_option("display.width", 260); print(T.round(4).to_string(index=False))
