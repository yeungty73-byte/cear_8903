r"""hh_so2_cp_two_sites.py v0.1 -- 2026-10-12 CEAR v1.0.19
Single-break change-point posterior for the monthly SO2 record at BOTH Chatham analysers (0021 downtown, 1002 west side),
from met/so2_monthly_0021_1002_v1.csv (cut from the regional AQS consolidation, 2017-01..2026-08).
  (a) p99 of the month's hours, log scale -- robust to the zero offset hh_so2_offset.py documented; exact marginal likelihood,
      Normal with unknown mean and variance per segment (reference prior), flat prior on the break month.
  (b) share of hours >= MDL (2 ppb) as a binomial count -- the statistic the offset contaminates; reported beside (a), not relied on.
Outputs met/so2_cp_two_sites_v1.csv and a stdout block.
"""
import numpy as np, pandas as pd
from scipy.special import gammaln, betaln
A = B = 0.5
def seg_normal(x):
    n = len(x)
    if n < 2: return -np.inf
    ss = ((x - x.mean()) ** 2).sum()
    return -0.5 * np.log(n) + gammaln((n - 1) / 2) - ((n - 1) / 2) * np.log(ss / 2 + 1e-12) - (n - 1) / 2 * np.log(np.pi)
def seg_binom(k, n): return betaln(A + k.sum(), B + (n - k).sum()) - betaln(A, B)
def posterior(site, m, stat):
    m = m.sort_values("ym").reset_index(drop=True)
    if stat == "p99":
        x = np.log(np.clip(m.p99.values, 0.3, None)); idx = list(range(2, len(x) - 1))
        ll = np.array([seg_normal(x[:c]) + seg_normal(x[c:]) for c in idx]); l0 = seg_normal(x)
    else:
        n = m.n.values.astype(int); k = np.rint(n * m.share_ge_mdl.fillna(0).values).astype(int); idx = list(range(1, len(n)))
        ll = np.array([seg_binom(k[:c], n[:c]) + seg_binom(k[c:], n[c:]) for c in idx]); l0 = seg_binom(k, n)
    p = np.exp(ll - ll.max()); p /= p.sum()
    out = pd.DataFrame({"site": site, "stat": stat, "first_month_new_regime": [m.ym.iloc[c] for c in idx], "log_marginal_relative": ll - ll.max(), "posterior": p})
    return out, (np.logaddexp.reduce(ll) - np.log(len(ll)) - l0) / np.log(10)
def main(path="met/so2_monthly_0021_1002_v1.csv"):
    d = pd.read_csv(path); rows = []
    for site, g in d.groupby("site"):
        for stat in ("p99", "share_ge_mdl"):
            o, lbf = posterior(site, g, stat); o["log10_BF_break_vs_none"] = lbf; rows.append(o)
            top = o.sort_values("posterior", ascending=False).head(3)
            print(f"\n== {site}  stat={stat}  log10 BF(one break vs none) = {lbf:.2f}"); print(top[["first_month_new_regime", "posterior"]].to_string(index=False))
    pd.concat(rows, ignore_index=True).to_csv("met/so2_cp_two_sites_v1.csv", index=False); print("\nwrote met/so2_cp_two_sites_v1.csv")
if __name__ == "__main__":
    import sys; main(*sys.argv[1:2])
