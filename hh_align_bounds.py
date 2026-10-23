# hh_align_bounds.py v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 7). Rule A5: dependence bounds on the equal-weight road mean of hh_diurnal_align_v1.csv cells.
# A1 (normal summary, sd = (hi - lo) / 3.92) is kept for this bound only; the mean of k roads has sd between sqrt(sum sd_r^2) / k (rho = 0) and mean(sd_r) (rho = 1).
# A grade stands only if it holds at rho = 1. Lag differences are NOT bounded here: positive cross-lag correlation narrows a difference, so the independence Pr(decline) of
# hh_align_pool v0.1 is neither an upper nor a lower bound without the joint draws (hh_align_joint.py).
import argparse, os, numpy as np, pandas as pd
from math import erf, sqrt
def Phi(z): return 0.5 * (1 + erf(z / sqrt(2)))
def grade(p): return "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"
def run(a):
    D = pd.read_csv(a.csv).dropna(subset=["beta"]); D["sd"] = (D.hi - D.lo) / 3.92; rows = []
    for (rec, win, lag), g in D.groupby(["receptor", "window", "lag_h"]):
        b, s, k = g.beta.values, g.sd.values, len(g); m = b.mean(); s0 = np.sqrt((s ** 2).sum()) / k; s1 = s.mean()
        rows.append(dict(receptor=rec, window=win, lag_h=lag, roads=k, mean=m, sd_rho0=s0, sd_rho1=s1, pr_pos_rho0=Phi(m / s0), pr_pos_rho1=Phi(m / s1), lo_rho1=m - 1.96 * s1, hi_rho1=m + 1.96 * s1))
    B = pd.DataFrame(rows).round(3); B["grade_rho0"] = B.pr_pos_rho0.map(grade); B["grade_rho1"] = B.pr_pos_rho1.map(grade)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True); B.to_csv(a.out, index=False)
    ch = B[B.grade_rho0 != B.grade_rho1]; print(B[B.lag_h == 0].to_string(index=False)); print(f"[A5] grades that change between rho=0 and rho=1: {len(ch)} of {len(B)} cells -> " + "; ".join(f"{r.receptor} {r.window} lag {r.lag_h}" for r in ch.itertuples()))
def fixture():
    D = pd.DataFrame(dict(road=[1, 2, 3], receptor="x", window="all", lag_h=0, beta=[0.2, 0.2, 0.2], lo=[-0.02, -0.02, -0.02], hi=[0.42, 0.42, 0.42]))
    s = (D.hi - D.lo) / 3.92; m = 0.2; p0, p1 = Phi(m / (np.sqrt((s ** 2).sum()) / 3)), Phi(m / s.mean())
    assert p0 > 0.99 and 0.90 < p1 < 0.975 and grade(p0) == "SUPPORTED_POS" and grade(p1) == "UNRESOLVED", (p0, p1)
    print("fixture passed: three identical cells graded supported under independence and unresolved under full dependence")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv", default=os.path.join("met", "hh_diurnal_align_v1.csv")); ap.add_argument("--out", default=os.path.join("met", "align_pool_bounds_v1.csv")); ap.add_argument("--fixture", action="store_true")
    a = ap.parse_args(); fixture() if a.fixture else run(a)
