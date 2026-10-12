"""hh_so2_offset.py v0.1 -- 2026-10-11 CEAR v1.0.17. Offset-robust re-reading of the SO2 record at AQS 1002 (follows hh_so2_episode_sector.py).
Finding it answers: met/so2_qualifier_audit_v1 shows the 1002 analyser never read below 1.0 ppb in 2024 (median 1.5, no hour <= 0) and reads
to -0.1 with 12% of hours <= 0 in 2025, so the share-above-MDL statistic carries a ~1 ppb zero offset across the 2024/2025 boundary.
Method: (1) monthly baseline b_m = 5th percentile of hourly SO2 (plume-free floor); (2) offset-corrected series y' = y - b_m; (3) statistics that
a 1 ppb offset cannot move: share of hours >= 10 ppb and p99, by month and by 10-degree bearing bin of the 1002 wind (episode months and quiet
months separately); (4) the episode-minus-quiet difference in share >= 10 ppb per bin with a 2000-rep day-block bootstrap (seed 8905).
Inputs: met/aqs_hourly/h_42401_*.csv.gz, h_61103_*, h_61104_* (as in hh_so2_episode_sector.py). Outputs: met/so2_offset_monthly_v1.csv
(month, n_h, baseline_p05, median, share_ge_mdl_raw, share_ge_mdl_corrected, share_ge_10, p99), met/so2_bearing10_v1.csv (regime x 10-deg bin:
n_h, mean_corrected, share_ge_10, p99, diff vs quiet_pre with interval). Reading rule: a bearing bin is a source only if its share >= 10 ppb
exceeds the quiet level by more than the interval AND its neighbours fall away on both sides; a uniform lift across bins is the offset.
Usage: python hh_so2_offset.py | python hh_so2_offset.py selftest
"""
import os, sys, numpy as np, pandas as pd
from hh_store import read_gz_glob
KT = 0.514444; TZ = "America/New_York"; MDL = 2.0; HI = 10.0; SEED = 8905; NBOOT = 2000
REGIMES = [("2024-01", "2024-08", "quiet_pre"), ("2024-09", "2025-02", "episode"), ("2025-03", "2025-07", "quiet_post"),
           ("2025-08", "2025-09", "layberth"), ("2025-10", "2026-08", "floor")]
def regime_of(ym):
    for a, b, lab in REGIMES:
        if a <= ym <= b: return lab
    return ""
def load():
    so = read_gz_glob("met/aqs_hourly/h_42401_*.csv.gz", dtype={"site": str}); ws = read_gz_glob("met/aqs_hourly/h_61103_*.csv.gz", dtype={"site": str}); wd = read_gz_glob("met/aqs_hourly/h_61104_*.csv.gz", dtype={"site": str})
    def hourly(d, site, scale=1.0):
        d = d[d.site == site].copy(); d["t"] = pd.to_datetime(d.datetime_gmt, utc=True); return pd.to_numeric(d.value, errors="coerce").groupby(d.t).mean() * scale
    return pd.DataFrame({"so2": hourly(so, "1002"), "ws": hourly(ws, "1002", KT), "wd": hourly(wd, "1002")})
def run(H, out=True):
    H = H.copy(); lt = H.index.tz_convert(TZ); H["ym"] = lt.strftime("%Y-%m"); H["day"] = lt.strftime("%Y-%m-%d"); H["regime"] = H.ym.map(regime_of)
    base = H.groupby("ym").so2.quantile(0.05).rename("baseline_p05"); H = H.join(base, on="ym"); H["so2c"] = H.so2 - H.baseline_p05
    M = H.groupby("ym").agg(n_h=("so2", "count"), baseline_p05=("baseline_p05", "first"), median=("so2", "median"),
                            share_ge_mdl_raw=("so2", lambda v: (v >= MDL).mean()), share_ge_10=("so2", lambda v: (v >= HI).mean()), p99=("so2", lambda v: v.quantile(.99)))
    M["share_ge_mdl_corrected"] = H.groupby("ym").so2c.apply(lambda v: (v >= MDL).mean()); M = M.reset_index()
    H["bin"] = (((H.wd + 5) % 360) // 10 * 10).where(H.ws >= 0.5, -1)
    D = H.dropna(subset=["so2", "bin"]); rows = []; rng = np.random.default_rng(SEED)
    q = D[D.regime == "quiet_pre"]
    for rg in [r[2] for r in REGIMES]:
        g = D[D.regime == rg]
        for b, gb in g.groupby("bin"):
            r = dict(regime=rg, bearing_bin=("calm" if b < 0 else int(b)), n_h=len(gb), mean_corrected=gb.so2c.mean(), share_ge_10=(gb.so2 >= HI).mean(), p99=gb.so2.quantile(.99))
            qb = q[q.bin == b]
            if rg != "quiet_pre" and len(gb) >= 48 and len(qb) >= 48:
                gd = gb.groupby("day").so2.apply(lambda v: (v >= HI).mean()); qd = qb.groupby("day").so2.apply(lambda v: (v >= HI).mean())
                r["diff_share10_vs_quiet"] = gd.mean() - qd.mean()
                bs = [rng.choice(gd.values, len(gd)).mean() - rng.choice(qd.values, len(qd)).mean() for _ in range(NBOOT)]
                r["diff_lo"], r["diff_hi"] = np.percentile(bs, [2.5, 97.5])
            rows.append(r)
    B = pd.DataFrame(rows)
    if out:
        os.makedirs("met", exist_ok=True); M.round(4).to_csv("met/so2_offset_monthly_v1.csv", index=False); B.round(4).to_csv("met/so2_bearing10_v1.csv", index=False)
    return M, B
def main():
    M, B = run(load()); pd.set_option("display.width", 220)
    print("== monthly baseline (p05), raw vs offset-corrected share >= MDL, share >= 10, p99"); print(M.round(3).to_string(index=False))
    print("\n== EPISODE by 10-deg bearing (1002 wind): share >= 10 ppb and p99, diff vs quiet_pre")
    print(B[B.regime == "episode"][["bearing_bin", "n_h", "mean_corrected", "share_ge_10", "p99", "diff_share10_vs_quiet", "diff_lo", "diff_hi"]].round(3).to_string(index=False))
def selftest():
    r = np.random.default_rng(2); t = pd.date_range("2024-01-01", "2025-07-31 23:00", freq="h", tz="UTC"); n = len(t)
    wd = r.uniform(0, 360, n); ws = r.gamma(2, 1.2, n); so2 = r.gamma(0.8, 0.5, n)
    ym = pd.Series(t.tz_convert(TZ).strftime("%Y-%m"), index=t).values
    so2 = so2 + np.where(ym < "2025-01", 1.2, 0.0)                              # a 1.2 ppb zero offset through 2024
    src = (ym >= "2024-09") & (ym <= "2025-02") & (np.abs(((wd - 30) + 180) % 360 - 180) <= 10) & (ws >= 0.5)
    so2[src] += r.gamma(3, 6, src.sum())                                        # a point source at bearing 30 during the episode
    M, B = run(pd.DataFrame({"so2": so2, "ws": ws, "wd": wd}, index=t), out=False)
    m24 = M[M.ym < "2025-01"]; assert m24.baseline_p05.min() > 0.9, m24.baseline_p05.min()
    assert (m24.share_ge_mdl_raw - m24.share_ge_mdl_corrected).mean() > 0.1
    e = B[(B.regime == "episode") & (B.bearing_bin != "calm")].set_index("bearing_bin")
    assert e.loc[30, "diff_lo"] > 0.3 and e.drop(index=[20, 30, 40]).diff_share10_vs_quiet.abs().max() < 0.05, e[["diff_share10_vs_quiet"]].T   # source spans 20-40 by construction
    print("selftest ok: offset recovered by p05 baseline; bearing-30 source recovered on share >= 10 with neighbours flat")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
