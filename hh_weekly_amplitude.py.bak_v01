# hh_weekly_amplitude.py v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 11). The weekly-cycle amplitude, by receptor and by counted road, as the exposure contrast the hourly foundation forced:
# hh_align_joint v0.3/v0.4 showed that the hour-level heavy-count response was in the main the weekday cycle shared by counts and receptor PM2.5. That cycle is itself the first
# quantity to compare across neighbourhoods -- and, once the Savannah HOLC polygons are indexed (Mapping Inequality, University of Richmond; acquisition planned, not fetched), across
# HOLC grades -- because it is the part of exposure that follows the working week of the corridor rather than the weather.
# Rules written before the run:
#   E1  amplitude A_s = mean(weekday anomaly) - mean(weekend anomaly) of receptor s, on the hour x month anomaly (Eq. 6, excess_* columns; weekend flag NOT in the cell, since the
#       cycle is the object); the same A_r for each road's hourly heavy count, standardised within the record so A_r is in count-sd units.
#   E2  posterior by Bayesian bootstrap over ISO weeks (Rubin 1981 Dirichlet weights on week blocks; weeks are the exchangeable units, as in J5); 95 per cent interval and Pr(A > 0);
#       grade by the manuscript rule; D14 applies: an exposure contrast, not an attribution.
#   E3  the receptor contrast is A_s - A_tybee (Tybee as the regional reference, so the regional weekday cycle is removed and the corridor's own remains), same bootstrap draws.
#   E4  a receptor-by-road ratio A_s / A_r is NOT formed: the two are in different units and a ratio of two posteriors with intervals near zero is not a quantity (W2b principle).
#   E5  the HOLC grade column (--holc path,receptor:grade,...) is optional; when supplied, receptors are grouped by grade and the between-grade difference of A_s - A_tybee is drawn
#       inside the same bootstrap; without it the tool prints the per-receptor table only. Savannah is among the 202 HOLC-mapped cities (Lane et al. 2022).
# Usage: python hh_weekly_amplitude.py [--hourly hh_hourly_v2.csv] [--stations 510649,510107,510129] [--B 2000] [--holc og:D,hh:D,wv:C]      python hh_weekly_amplitude.py --selftest
import os, sys, glob, argparse, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
def grade(p): return "NO_VARIATION" if np.isnan(p) else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"
def week_means(x, wend, week):
    """per-week weekday mean, weekend mean and counts of x (NaN-safe)."""
    d = pd.DataFrame(dict(x=x, wend=wend, week=week)).dropna(subset=["x"])
    g = d.groupby(["week", "wend"]).x.agg(["mean", "count"]).unstack("wend")
    return g
def bb_amplitude(x, wend, week, B, rng):
    g = week_means(x, wend, week)
    if g.shape[1] < 4 or len(g) < 4: return dict(A=np.nan, lo=np.nan, hi=np.nan, pr_pos=np.nan, n_weeks=int(len(g))), None
    m_wd, m_we = g[("mean", False)].values, g[("mean", True)].values; n_wd, n_we = g[("count", False)].values, g[("count", True)].values
    ok = ~np.isnan(m_wd) & ~np.isnan(m_we); m_wd, m_we, n_wd, n_we = m_wd[ok], m_we[ok], n_wd[ok], n_we[ok]; W = len(m_wd)
    if W < 4: return dict(A=np.nan, lo=np.nan, hi=np.nan, pr_pos=np.nan, n_weeks=W), None
    g_ = rng.dirichlet(np.ones(W), B)                                    # E2: Rubin gaps over weeks
    draws = (g_ * n_wd * m_wd).sum(1) / (g_ * n_wd).sum(1) - (g_ * n_we * m_we).sum(1) / (g_ * n_we).sum(1)
    return dict(A=float(np.median(draws)), lo=float(np.percentile(draws, 2.5)), hi=float(np.percentile(draws, 97.5)), pr_pos=float((draws > 0).mean()), n_weeks=W), draws
def run(a):
    from hh_diurnal_align import hourly_heavy
    h = pd.read_csv(a.hourly); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index(); loc = h.index.tz_convert(TZ)
    h = h[~h.smoke.astype(bool)]; loc = h.index.tz_convert(TZ); wend = (loc.dayofweek >= 5).values; iso = loc.isocalendar(); week = (iso.year.astype(int) * 100 + iso.week.astype(int)).values
    rng = np.random.default_rng(17); rows = []; draws = {}
    for s, col in EXC.items():
        if col in h: r, d = bb_amplitude(h[col].values.astype(float), wend, week, a.B, rng); rows.append(dict(series=s, kind="receptor PM2.5 anomaly, ug m-3", **r, grade=grade(r["pr_pos"]))); draws[s] = d
    if "excess_tybee" in h: r, d = bb_amplitude(h["excess_tybee"].values.astype(float), wend, week, a.B, rng); rows.append(dict(series="ty", kind="reference PM2.5 anomaly, ug m-3", **r, grade=grade(r["pr_pos"]))); draws["ty"] = d
    else:
        ty = h["pm25_tybee"].values.astype(float) if "pm25_tybee" in h else None
        if ty is not None:
            m = pd.Series(ty).groupby([loc.month, loc.hour]).transform("mean").values; r, d = bb_amplitude(ty - m, wend, week, a.B, rng); rows.append(dict(series="ty", kind="reference PM2.5 anomaly from pm25_tybee, hour x month demeaned, ug m-3", **r, grade=grade(r["pr_pos"]))); draws["ty"] = d
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(f"{st}: no station file"); continue
        H = hourly_heavy(fs[0]).reindex(h.index); Hz = ((H - H.groupby([loc.month, loc.hour]).transform("mean")) / H.std()).values
        r, d = bb_amplitude(Hz, wend, week, a.B, rng); rows.append(dict(series=st, kind="heavy count anomaly, sd units", **r, grade=grade(r["pr_pos"]))); draws[st] = d
    T = pd.DataFrame(rows).round(4); C = []
    if draws.get("ty") is not None:
        for s in EXC:
            if draws.get(s) is not None:
                dd = draws[s] - draws["ty"]; C.append(dict(contrast=f"{s} - ty", A=float(np.median(dd)), lo=float(np.percentile(dd, 2.5)), hi=float(np.percentile(dd, 97.5)), pr_pos=float((dd > 0).mean()), grade=grade(float((dd > 0).mean()))))
    if a.holc and C:
        gm = dict(kv.split(":") for kv in a.holc.split(",")); byg = {}
        for s in EXC:
            if draws.get(s) is not None and s in gm: byg.setdefault(gm[s], []).append(draws[s] - draws["ty"])
        grades = sorted(byg)
        for i in range(len(grades)):
            for j in range(i + 1, len(grades)):
                dd = np.mean(byg[grades[j]], 0) - np.mean(byg[grades[i]], 0)
                C.append(dict(contrast=f"HOLC {grades[j]} - {grades[i]} (E5)", A=float(np.median(dd)), lo=float(np.percentile(dd, 2.5)), hi=float(np.percentile(dd, 97.5)), pr_pos=float((dd > 0).mean()), grade=grade(float((dd > 0).mean()))))
    Cd = pd.DataFrame(C).round(4); os.makedirs("met", exist_ok=True); T.to_csv("met/weekly_amplitude_v1.csv", index=False); Cd.to_csv("met/weekly_amplitude_contrasts_v1.csv", index=False)
    pd.set_option("display.width", 200); print("[E1-E2] weekly-cycle amplitude, weekday minus weekend, Bayesian bootstrap over ISO weeks:"); print(T.to_string(index=False)); print("[E3/E5] contrasts against Tybee" + (" and between HOLC grades" if a.holc else "") + ":"); print(Cd.to_string(index=False) if len(Cd) else "(no reference series)")
def selftest():
    rng = np.random.default_rng(8); nd = 364; n = 24 * nd; day = np.repeat(np.arange(nd), 24); wend = (day % 7) >= 5; week = day // 7
    x = np.where(wend, -0.6, 0.4) + np.repeat(rng.normal(0, 0.5, nd), 24) + rng.normal(0, 1, n)       # true amplitude 1.0
    y = np.repeat(rng.normal(0, 0.5, nd), 24) + rng.normal(0, 1, n)                                     # true amplitude 0
    r1, d1 = bb_amplitude(x, wend, week, 1000, rng); r2, d2 = bb_amplitude(y, wend, week, 1000, rng)
    assert abs(r1["A"] - 1.0) < 0.15 and r1["lo"] > 0.5 and grade(r1["pr_pos"]) == "SUPPORTED_POS", r1
    assert r2["lo"] < 0 < r2["hi"] and grade(r2["pr_pos"]) == "UNRESOLVED", r2
    dd = d1 - d2; assert np.percentile(dd, 2.5) > 0.5, "E3 contrast should recover the amplitude difference"
    xm = x.copy(); xm[rng.random(n) < 0.3] = np.nan; r3, _ = bb_amplitude(xm, wend, week, 500, rng); assert abs(r3["A"] - 1.0) < 0.2 and r3["n_weeks"] == 52, r3
    print(f"selftest passed: amplitude {r1['A']:.3f} [{r1['lo']:.3f}, {r1['hi']:.3f}] recovered for a true 1.0; null series {r2['A']:.3f} [{r2['lo']:.3f}, {r2['hi']:.3f}] unresolved; E3 contrast lower bound {np.percentile(dd, 2.5):.3f}; 30 per cent missing hours leave {r3['n_weeks']} weeks and {r3['A']:.3f}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--hourly", default="hh_hourly_v2.csv"); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--B", type=int, default=2000); ap.add_argument("--holc", default=""); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else run(a)
