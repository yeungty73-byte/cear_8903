# hh_weekly_amplitude.py v0.3 (E6 weekly-structure decomposition: mean part and profile part; patch_weekly_amplitude_v03) -- v0.2 (K5 A-B channel rule hour by hour; dayofweek repair; patch_weekly_amplitude_v02) -- v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 11). The weekly-cycle amplitude, by receptor and by counted road, as the exposure contrast the hourly foundation forced:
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
def ab_mask(A, B, abs_lim=5.0, rel_lim=0.61):
    """K5: True where the hour passes Barkjohn's channel rule (NaN channels fail)."""
    A = np.asarray(A, float); B = np.asarray(B, float); d = np.abs(A - B); s = np.abs(A + B)
    with np.errstate(divide="ignore", invalid="ignore"): rel = np.where(s > 0, 2 * d / s, np.inf)
    return (~np.isnan(A)) & (~np.isnan(B)) & ((d < abs_lim) | (rel < rel_lim))
def week_keys(idx):
    """dayofweek and ISO-week labels from a tz-aware DatetimeIndex, as arrays (the turn-11 repair)."""
    loc = idx.tz_convert(TZ); wend = np.asarray(loc.dayofweek >= 5); iso = loc.isocalendar(); week = np.asarray(iso.year.astype(int) * 100 + iso.week.astype(int))
    return loc, wend, week
def cell_component(x, hod, wend):
    """E6: the (hour-of-day x weekend) cell-mean component of x (NaN-safe), and the mean part alone (weekday mean on weekdays, weekend mean on weekends)."""
    s = pd.Series(np.asarray(x, float)); c = s.groupby([np.asarray(hod), np.asarray(wend)]).transform("mean").values; m = s.groupby(np.asarray(wend)).transform("mean").values
    return c, m
def e6_decompose(Hz, a_, hod, wend, week, B, rng):
    """E6: Cov(c_H, c_a)/Var(Hz) by week-block Bayesian bootstrap, split into mean and profile parts. Returns dict of medians, intervals and the week count."""
    ok = ~np.isnan(Hz) & ~np.isnan(a_); Hz, a_, hod, wend, week = Hz[ok], a_[ok], np.asarray(hod)[ok], np.asarray(wend)[ok], np.asarray(week)[ok]
    cH, mH = cell_component(Hz, hod, wend); ca, ma = cell_component(a_, hod, wend); vH = np.var(Hz)
    if vH == 0 or len(Hz) < 24 * 14: return dict(whole=np.nan, mean_part=np.nan, profile_part=np.nan, lo=np.nan, hi=np.nan, n_weeks=int(len(set(week))))
    wk = pd.factorize(week)[0]; W = wk.max() + 1; g_ = rng.dirichlet(np.ones(W), B); w_h = g_[:, wk] * len(Hz) / W   # per-hour weights, mean 1
    cell = pd.factorize(pd.Series(hod).astype(str) + "_" + pd.Series(wend).astype(str))[0]; K = cell.max() + 1; M = np.zeros((len(Hz), K)); M[np.arange(len(Hz)), cell] = 1.0
    wcl = pd.factorize(wend)[0]; M2 = np.zeros((len(Hz), 2)); M2[np.arange(len(Hz)), wcl] = 1.0
    def comp(x, Mx):
        num = (w_h * x) @ Mx; den = w_h @ Mx; return (num / np.where(den > 0, den, np.nan))[:, np.argmax(Mx, 1)]   # within-draw weighted cell means, mapped back to hours (B x n)
    def wcov(U, V): mu = (w_h * U).sum(1, keepdims=True) / w_h.sum(1, keepdims=True); mv = (w_h * V).sum(1, keepdims=True) / w_h.sum(1, keepdims=True); return (w_h * (U - mu) * (V - mv)).sum(1) / w_h.sum(1)
    CH, CA, MH, MA = comp(Hz, M), comp(a_, M), comp(Hz, M2), comp(a_, M2)
    whole = wcov(CH, CA) / vH; meanp = wcov(MH, MA) / vH; prof = whole - meanp
    q = lambda d: (float(np.median(d)), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5)))
    wm, wl, wh = q(whole); mm, _, _ = q(meanp); pm, pl, ph = q(prof)
    return dict(whole=wm, lo=wl, hi=wh, mean_part=mm, profile_part=pm, profile_lo=pl, profile_hi=ph, pr_profile_pos=float((prof > 0).mean()), n_weeks=int(W))
def run(a):
    from hh_diurnal_align import hourly_heavy
    h = pd.read_csv(a.hourly); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index(); loc = h.index.tz_convert(TZ)
    h = h[~h.smoke.astype(bool)]; loc, wend, week = week_keys(h.index); kept = {}
    if a.ab_clean:
        for s, col in EXC.items():
            site = col.replace("excess_", "")
            if col in h and f"pm25a_{site}" in h and f"pm25b_{site}" in h:
                ok = ab_mask(h[f"pm25a_{site}"].values, h[f"pm25b_{site}"].values); kept[s] = float(ok[h[col].notna().values].mean()) if h[col].notna().any() else float("nan")
                h.loc[~ok, col] = np.nan
        print("[K5] A-B channel rule, hourly: kept share " + ", ".join(f"{s} {v:.3f}" for s, v in kept.items()))
    rng = np.random.default_rng(17); rows = []; draws = {}; E6 = []; Hz_by = {}
    for s, col in EXC.items():
        if col in h: r, d = bb_amplitude(h[col].values.astype(float), wend, week, a.B, rng); rows.append(dict(series=s, kind="receptor PM2.5 anomaly, ug m-3", ab_kept=round(kept.get(s, float("nan")), 4), **r, grade=grade(r["pr_pos"]))); draws[s] = d
    if "excess_tybee" in h: r, d = bb_amplitude(h["excess_tybee"].values.astype(float), wend, week, a.B, rng); rows.append(dict(series="ty", kind="reference PM2.5 anomaly, ug m-3", **r, grade=grade(r["pr_pos"]))); draws["ty"] = d
    else:
        ty = h["pm25_tybee"].values.astype(float) if "pm25_tybee" in h else None
        if ty is not None:
            m = pd.Series(ty).groupby([loc.month, loc.hour]).transform("mean").values; r, d = bb_amplitude(ty - m, wend, week, a.B, rng); rows.append(dict(series="ty", kind="reference PM2.5 anomaly from pm25_tybee, hour x month demeaned, ug m-3", **r, grade=grade(r["pr_pos"]))); draws["ty"] = d
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(f"{st}: no station file"); continue
        H = hourly_heavy(fs[0]).reindex(h.index); Hz = ((H - H.groupby([loc.month, loc.hour]).transform("mean")) / H.std()).values
        r, d = bb_amplitude(Hz, wend, week, a.B, rng); rows.append(dict(series=st, kind="heavy count anomaly, sd units", **r, grade=grade(r["pr_pos"]))); draws[st] = d; Hz_by[st] = Hz
    for st, Hz in Hz_by.items():
        for s, col in EXC.items():
            if col in h:
                e = e6_decompose(Hz, h[col].values.astype(float), loc.hour, wend, week, max(a.B // 4, 300), rng); E6.append(dict(road=st, receptor=s, **e))
    if E6:
        E6d = pd.DataFrame(E6).round(4); E6d.to_csv("met/weekly_structure_e6_v1.csv", index=False); print("[E6] weekly-structure contribution to beta (ug m-3 per sd), whole = mean part + profile part, week-block bootstrap:"); print(E6d.to_string(index=False))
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
def selftest_v03():
    """E6 fixture: count and receptor share a weekend-specific diurnal shape with NO weekday-weekend mean difference in the receptor; mean part must sit near 0, profile part positive, and whole must equal the direct OLS drop (beta on the hour x month anomaly minus beta on the hour x month x weekend anomaly) within bootstrap error."""
    rng = np.random.default_rng(31); nd = 364; n = 24 * nd; day = np.repeat(np.arange(nd), 24); hod = np.tile(np.arange(24), nd); wend = (day % 7) >= 5; week = day // 7
    shape = np.where(wend, np.sin(2 * np.pi * (hod - 6) / 24), np.sin(2 * np.pi * (hod - 14) / 24))       # the diurnal peak moves between weekdays and weekends
    H = 1.5 * shape + np.where(wend, -1.0, 0.4) + rng.normal(0, 1, n); Hz = (H - H.mean()) / H.std()
    a_ = 0.3 * shape + rng.normal(0, 1, n)                                                                   # receptor: same shape, zero mean difference, no hourly response
    e = e6_decompose(Hz, a_, hod, wend, week, 400, rng)
    def ols(x, y): xm = x - x.mean(); return float((xm * (y - y.mean())).sum() / (xm * xm).sum())
    cH, _ = cell_component(Hz, hod, wend); ca, _ = cell_component(a_, hod, wend); direct = ols(Hz, a_) - ols(Hz - cH, a_ - ca)
    assert abs(e["mean_part"]) < 0.02 and e["profile_part"] > 0.05 and e["pr_profile_pos"] > 0.975, e
    assert abs(e["whole"] - direct) < 0.02, (e["whole"], direct)
    print(f"selftest v0.3 passed: E6 whole {e['whole']:.3f} [{e['lo']:.3f}, {e['hi']:.3f}] against the direct OLS drop {direct:.3f}; mean part {e['mean_part']:.3f}, profile part {e['profile_part']:.3f} [{e['profile_lo']:.3f}, {e['profile_hi']:.3f}] on a fixture with no mean difference and a shared weekend diurnal shape")
def selftest_v02():
    """K5 fixture and the dayofweek repair: a real tz-aware index yields array keys; a receptor whose B channel drifts loses the drifted hours and its amplitude is recovered from the kept hours."""
    idx = pd.date_range("2025-06-02", periods=24 * 70, freq="h", tz="UTC"); loc, wend, week = week_keys(idx)
    assert isinstance(wend, np.ndarray) and isinstance(week, np.ndarray) and wend.dtype == bool and len(set(week)) >= 10, (type(wend), type(week))
    rng = np.random.default_rng(12); n = len(idx); A = 8 + rng.normal(0, 1, n); B = A + rng.normal(0, 0.5, n); drift = np.zeros(n, bool); drift[n // 2:] = True; B[drift] += 12
    ok = ab_mask(A, B); assert ok[:n // 2].mean() > 0.98 and ok[n // 2:].mean() < 0.02, (ok[:n // 2].mean(), ok[n // 2:].mean())
    x = np.where(wend, -0.5, 0.5) + rng.normal(0, 1, n); x_bad = x.copy(); x_bad[drift] += np.where(wend[drift], 3.0, -3.0)   # the drifted half carries a reversed cycle
    r_all, _ = bb_amplitude(x_bad, wend, week, 800, rng); xm = x_bad.copy(); xm[~ok] = np.nan; r_kept, _ = bb_amplitude(xm, wend, week, 800, rng)
    assert abs(r_kept["A"] - 1.0) < 0.3 and r_all["A"] < 0.3, (r_all, r_kept)
    print(f"selftest v0.2 passed: week keys are arrays from a tz-aware index ({len(set(week))} ISO weeks); A-B rule keeps {ok[:n // 2].mean():.3f} of clean hours and {ok[n // 2:].mean():.3f} of drifted hours; amplitude on all hours {r_all['A']:.3f} against {r_kept['A']:.3f} on kept hours (true 1.0)")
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
    ap = argparse.ArgumentParser(); ap.add_argument("--hourly", default="hh_hourly_v2.csv"); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--B", type=int, default=2000); ap.add_argument("--holc", default=""); ap.add_argument("--no-ab-clean", dest="ab_clean", action="store_false"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--selftest-v02", action="store_true"); ap.add_argument("--selftest-v03", action="store_true"); a = ap.parse_args(); selftest_v03() if a.selftest_v03 else selftest_v02() if a.selftest_v02 else selftest() if a.selftest else run(a)
