# hh_align_pool.py v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 6). The counts-to-receptor foundation, read from met/hh_diurnal_align_v1.csv (hh_diurnal_align.py v3:
# beta = ug/m3 of receptor PM2.5 per sd of the hourly heavy count at one TADA road, by receptor, window and lag 0-3 h, with its 95 per cent interval and Pr(beta > 0)).
# Rules written before the run:
#   A1  each cell's interval is treated as a normal summary with sd = (hi - lo) / 3.92 (the cells are Bayesian-bootstrap intervals; the normal summary is the one assumption).
#   A2  within (receptor, window, lag) the three roads are pooled by a normal-normal hierarchical model: beta_r ~ N(mu, tau^2 + sd_r^2), flat prior on mu, half-normal(0.1) on tau,
#       posterior over a grid; the pooled grade follows the manuscript rule: Pr(mu > 0) >= 0.975 SUPPORTED_POS, <= 0.025 SUPPORTED_NEG, else UNRESOLVED (D14: a sign, not a cause).
#   A3  the lag profile is summarised per (receptor, window) by the sign of beta(3) - beta(0), averaged over roads with Monte Carlo draws under A1: Pr(decline) is the dispersion signature
#       (a receptor response that peaks at lag 0 and decays with lag is what a nearby line source gives; a flat or rising profile is not).
#   A4  windows with an empty cell (hh in pre26) pool the roads that exist and say so.
# Usage: python hh_align_pool.py [--csv met\hh_diurnal_align_v1.csv] [--out met\align_pool_v1.csv]      python hh_align_pool.py --fixture
import argparse, os, sys, numpy as np, pandas as pd
def pool(b, s, tau_scale=0.1, grid=801, draws=4000, seed=7):
    b = np.asarray(b, float); s = np.asarray(s, float); k = len(b)
    if k == 0: return dict(mu=np.nan, lo=np.nan, hi=np.nan, pr_pos=np.nan, tau=np.nan, k=0)
    taus = np.linspace(0, 0.5, 51); mus = np.linspace(b.min() - 3 * s.max(), b.max() + 3 * s.max(), grid)
    logp = np.empty((len(taus), len(mus)))
    for i, t in enumerate(taus):
        v = s ** 2 + t ** 2; logp[i] = -0.5 * (((mus[None, :] - b[:, None]) ** 2) / v[:, None]).sum(0) - 0.5 * np.log(v).sum() - 0.5 * (t / tau_scale) ** 2
    p = np.exp(logp - logp.max()); p /= p.sum(); pm = p.sum(0); pt = p.sum(1)
    cdf = np.cumsum(pm); mu_med = mus[np.searchsorted(cdf, 0.5)]; lo = mus[np.searchsorted(cdf, 0.025)]; hi = mus[np.searchsorted(cdf, 0.975)]
    return dict(mu=mu_med, lo=lo, hi=hi, pr_pos=float(pm[mus > 0].sum()), tau=float((taus * pt).sum()), k=k)
def grade(p): return "NO_VARIATION" if np.isnan(p) else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"
def run(a):
    D = pd.read_csv(a.csv).dropna(subset=["beta"]); D["sd"] = (D.hi - D.lo) / 3.92; rows = []
    for (rec, win, lag), g in D.groupby(["receptor", "window", "lag_h"]):
        r = pool(g.beta, g.sd); rows.append(dict(receptor=rec, window=win, lag_h=lag, roads=int(r["k"]), mu=r["mu"], lo=r["lo"], hi=r["hi"], pr_pos=r["pr_pos"], tau=r["tau"], grade=grade(r["pr_pos"])))
    P = pd.DataFrame(rows).round(3); rng = np.random.default_rng(3); prof = []
    for (rec, win), g in D.groupby(["receptor", "window"]):
        g0, g3 = g[g.lag_h == 0], g[g.lag_h == 3]
        if not len(g0) or not len(g3): continue
        d = (rng.normal(g3.beta.values[None, :], g3.sd.values[None, :], (4000, len(g3))).mean(1) - rng.normal(g0.beta.values[None, :], g0.sd.values[None, :], (4000, len(g0))).mean(1))
        prof.append(dict(receptor=rec, window=win, beta0=g0.beta.mean(), beta3=g3.beta.mean(), decline_med=float(np.median(-d)), pr_decline=float((d < 0).mean())))
    Q = pd.DataFrame(prof).round(3); os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True); P.to_csv(a.out, index=False); Q.to_csv(a.out.replace(".csv", "_lagprofile.csv"), index=False)
    print("[A2] pooled across roads, lag 0:"); print(P[P.lag_h == 0].to_string(index=False)); print("[A3] lag profile, beta(3) - beta(0) averaged over roads, Pr(decline):"); print(Q.to_string(index=False)); return P, Q
def fixture():
    r = pool([0.2, 0.18, 0.22], [0.05, 0.05, 0.05]); assert abs(r["mu"] - 0.2) < 0.02 and r["pr_pos"] > 0.999, r
    r2 = pool([0.2, -0.2], [0.05, 0.05]); assert 0.1 < r2["pr_pos"] < 0.9 and r2["tau"] > 0.1, r2
    r3 = pool([0.03, -0.02, 0.01], [0.1, 0.1, 0.1]); assert grade(r3["pr_pos"]) == "UNRESOLVED", r3
    print("fixture passed: concordant roads pool to a supported mean; opposed roads widen tau and stay unresolved; three noisy nulls stay unresolved")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv", default=os.path.join("met", "hh_diurnal_align_v1.csv")); ap.add_argument("--out", default=os.path.join("met", "align_pool_v1.csv")); ap.add_argument("--fixture", action="store_true"); a = ap.parse_args()
    fixture() if a.fixture else run(a)
