# hh_align_joint.py v0.4 (J10 three-way grade, J11 placebo reference saved and finite-cell centre; patch_align_joint_v04) -- v0.3 (J7 whole-week placebo, J8 weekend-class anomaly, J9 dropped-draw count; patch_align_joint_v03) -- v0.2 (J5 week block, J6 placebo-calibrated grade; patch_align_joint_v02) -- v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 7). The counts-to-receptor foundation re-estimated jointly, replacing the summary-level pooling of hh_align_pool.py v0.1
# (whose A2 hierarchy treated the three roads as independent evidence although they share every receptor hour, and whose A3 lag profile ignored the covariance between lag estimates).
# Inputs are the hour-level files of hh_diurnal_align.py v0.1.2: hh_hourly_v2.csv (anomaly columns excess_*) and the Drakewell station files (hourly heavy count, Eq. 6 treatment).
# Rules written before the run:
#   J1  one day-block bootstrap draw resamples days with replacement ONCE per (receptor, window) and, inside that draw, fits beta for every (road, lag) on the same resampled hours;
#       the B x (roads x lags) draw matrix therefore carries the cross-road and cross-lag covariance that the data impose (Bertrand, Duflo and Mullainathan 2004: resample whole
#       cluster vectors, keep the dependence; Lahiri 2003 block bootstrap).
#   J2  the pooled road quantity is the equal-weight mean over roads within a draw (no hierarchy: roads sharing hours are not exchangeable independent studies); Pr(mean > 0) over
#       draws is graded by the manuscript rule (>= 0.975 SUPPORTED_POS, <= 0.025 SUPPORTED_NEG, else UNRESOLVED; D14: a sign, not a cause).
#   J3  the lag profile is beta(0) - beta(3) computed INSIDE each draw (so the covariance between the two lags is honoured); Pr(decline) = share of draws with a positive difference.
#   J4  A1's normal summary is retired; intervals are percentile intervals of the joint draws. Size check: --placebo shifts H by a random integer number of days per draw (BDM placebo laws);
#       the share of placebo draws graded supported is the empirical size, reported beside the result.
# Usage: python hh_align_joint.py [--B 400] [--stations 510649,510107,510129] [--placebo 200]      python hh_align_joint.py --selftest
import os, sys, glob, argparse, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def ols_slope(x, y):
    xm = x - x.mean(); d = (xm * xm).sum()
    return np.nan if d == 0 else float((xm * (y - y.mean())).sum() / d)
def joint_draws(a, Hz, day, B, rng, blocks=None):
    """blocks: optional (n,) block labels replacing day (J5: ISO week)."""
    if blocks is not None: day = blocks
    """a: receptor anomaly (n,), Hz: dict (road, lag) -> standardised lagged count (n,), day: (n,) day labels. Returns dict key -> (B,) draws (J1)."""
    keys = list(Hz); days = np.unique(day); idx = {d: np.where(day == d)[0] for d in days}; out = {k: np.empty(B) for k in keys}; joint_draws.dropped = 0
    for b in range(B):
        ix = np.concatenate([idx[days[i]] for i in rng.choice(len(days), len(days), replace=True)])
        for k in keys:
            m = ~np.isnan(a[ix]) & ~np.isnan(Hz[k][ix]); ok = m.sum() > 60; out[k][b] = ols_slope(Hz[k][ix][m], a[ix][m]) if ok else np.nan; joint_draws.dropped += int(not ok)
    return out
def grade(p): return "NO_VARIATION" if np.isnan(p) else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"
def summarise(draws, roads, lags):
    rows = []
    for lag in lags:
        M = np.column_stack([draws[(r, lag)] for r in roads]); pooled = np.nanmean(M, 1)
        rows.append(dict(lag_h=lag, roads=len(roads), mu=np.nanmedian(pooled), lo=np.nanpercentile(pooled, 2.5), hi=np.nanpercentile(pooled, 97.5), pr_pos=np.nanmean(pooled > 0), grade=grade(np.nanmean(pooled > 0))))
    d = np.nanmean(np.column_stack([draws[(r, 0)] for r in roads]), 1) - np.nanmean(np.column_stack([draws[(r, max(lags))] for r in roads]), 1)
    prof = dict(decline_med=float(np.nanmedian(d)), decline_lo=float(np.nanpercentile(d, 2.5)), decline_hi=float(np.nanpercentile(d, 97.5)), pr_decline=float(np.nanmean(d > 0)))
    return pd.DataFrame(rows), prof
def dow_demean(x, month, hod, wend):
    """J8: remove the (month, hour-of-day, weekend) cell mean from x (NaN-safe)."""
    s = pd.Series(np.asarray(x, float)); return (s - s.groupby([np.asarray(month), np.asarray(hod), np.asarray(wend)]).transform("mean")).values
def grade3(g2, pcal, size):
    """J10: stated only if posterior supported, p_cal <= 0.025 and size <= 0.08."""
    if g2 == "SUPPORTED_POS" and pcal == pcal and pcal <= 0.025 and size <= 0.08: return "SUPPORTED_POS"
    if g2 == "SUPPORTED_NEG" and pcal == pcal and pcal >= 0.975 and size <= 0.08: return "SUPPORTED_NEG"
    return "UNRESOLVED"
def blocks_of(day, block):
    import pandas as pd
    d = pd.to_datetime(pd.Series(day)); return (d.dt.isocalendar().year.astype(int) * 100 + d.dt.isocalendar().week.astype(int)).values if block == "week" else d.values
def calibrate(obs, ref):
    ref = np.asarray(ref, float); ref = ref[~np.isnan(ref)]
    if len(ref) < 20 or np.isnan(obs): return np.nan, "NO_REFERENCE"
    p = float((ref >= obs).mean()); return p, ("SUPPORTED_POS" if p <= 0.025 else "SUPPORTED_NEG" if p >= 0.975 else "UNRESOLVED")
def run(a):
    from hh_diurnal_align import hourly_heavy, zscore, TZ, EXC
    h = pd.read_csv("hh_hourly_v2.csv"); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; h["wkday"] = h.day.dt.dayofweek < 5; h["wend"] = ~h.wkday
    roads = {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if fs:
            H = hourly_heavy(fs[0]).reindex(h.index); roads[st] = dow_demean(H.values, h.month, h.hod, h.wend) if a.dow else (H - H.groupby([h.month, h.hod]).transform("mean")).values; print(f"{st}: {os.path.basename(fs[0])}" + (" (J8 weekend-class anomaly)" if a.dow else ""))
        else: print(f"{st}: no station file")
    rng = np.random.default_rng(11); lags = [0, 1, 2, 3]; P, Q, Z = [], [], []
    for w in ["all", "weekday", "ctrl25", "pre26", "post26"]:
        g = h if w == "all" else (h[h.wkday] if w == "weekday" else h[h.win == w])
        if len(g) < 200: continue
        gi = h.index.get_indexer(g.index)
        for s, col in EXC.items():
            if col not in g or g[col].notna().sum() < 60: continue
            a_ = dow_demean(g[col].values, g.month, g.hod, g.wend) if a.dow else g[col].values.astype(float); day = blocks_of(g.day.values, a.block)
            Hz = {(r, l): zscore(pd.Series(np.roll(roads[r], l)[gi])).values for r in roads for l in lags}
            dr = joint_draws(a_, Hz, day, a.B, rng); drop_share = joint_draws.dropped / max(a.B * len(Hz), 1); T, prof = summarise(dr, list(roads), lags); T["receptor"] = s; T["window"] = w; T["dropped_share"] = round(drop_share, 4)
            if drop_share > 0.10: T["grade"] = "NO_VARIATION"; print(f"[{w} {s}] J9: {drop_share:.1%} of draws had under 61 paired hours -> NO_VARIATION")
            P.append(T)
            Q.append(dict(receptor=s, window=w, **prof))
            if a.placebo:
                hits = 0; ref0 = []; refd = []
                for _ in range(a.placebo):
                    sh = (int(rng.integers(1, 9)) * a.placebo_step if a.placebo_step > 1 else int(rng.integers(3, 60))) * 24; Hp = {(r, 0): zscore(pd.Series(np.roll(roads[r], sh)[gi])).values for r in roads}
                    Hp.update({(r, 3): zscore(pd.Series(np.roll(roads[r], sh + 3)[gi])).values for r in roads})
                    dp = joint_draws(a_, Hp, day, max(a.B // 4, 50), rng); pooled = np.nanmean(np.column_stack([dp[(r, 0)] for r in roads]), 1); p = np.nanmean(pooled > 0)
                    hits += int(grade(p) != "UNRESOLVED"); ref0.append(float(np.nanmedian(pooled))); refd.append(float(np.nanmedian(pooled - np.nanmean(np.column_stack([dp[(r, 3)] for r in roads]), 1))))
                pc0, gc0 = calibrate(float(T.loc[T.lag_h == 0, "mu"].iloc[0]), ref0); pcd, gcd = calibrate(prof["decline_med"], refd)
                g3 = grade3(str(T.loc[T.lag_h == 0, "grade"].iloc[0]), pc0, hits / a.placebo)
                obs_c = float(np.nanmedian(ref0)); se_c = float(np.nanstd(ref0) / np.sqrt(max(len(ref0), 1))); flag = "shared slow structure remains" if abs(obs_c) > 2 * se_c else "placebo centre at zero"
                sfx0 = ("" if a.block == "day" else "_week") + (f"_s{a.placebo_step}" if a.placebo_step != 1 else "") + ("_dow" if a.dow else ""); os.makedirs("met", exist_ok=True)
                pd.DataFrame(dict(ref_lag0=ref0, ref_decline=refd)).round(5).to_csv(f"met/align_joint_placebo_ref_{w}_{s}{sfx0}.csv", index=False)
                print(f"[{w} {s}] J10 three-way: posterior {T.loc[T.lag_h == 0, 'grade'].iloc[0]}, p_cal {pc0:.3f}, size {hits / a.placebo:.3f} -> {g3}; J11 placebo centre {obs_c:.3f} (se {se_c:.3f}) -> {flag}")
                Z.append(dict(receptor=s, window=w, block=a.block, placebo_step=a.placebo_step, dow=int(a.dow), placebo_draws=a.placebo, size=hits / a.placebo, ref0_median=float(np.nanmedian(ref0)), grade3=g3, centre_se=se_c, centre_flag=flag, p_cal_lag0=pc0, grade_cal_lag0=gc0, p_cal_decline=pcd, grade_cal_decline=gcd))
                print(f"[{w} {s}] J6 calibrated: lag-0 p_cal {pc0:.3f} {gc0}; decline p_cal {pcd:.3f} {gcd}; size {hits / a.placebo:.3f}; placebo centre {float(np.nanmedian(ref0)):.3f} (block {a.block}, step {a.placebo_step} d, dow {int(a.dow)})")
            print(f"[{w} {s}] " + T[["lag_h", "mu", "lo", "hi", "pr_pos", "grade"]].round(3).to_string(index=False).replace(chr(10), " | ") + f" || beta0-beta3 {prof['decline_med']:.3f} [{prof['decline_lo']:.3f}, {prof['decline_hi']:.3f}] Pr(decline) {prof['pr_decline']:.3f}")
    os.makedirs("met", exist_ok=True); sfx = ("" if a.block == "day" else "_week") + (f"_s{a.placebo_step}" if a.placebo_step != 1 else "") + ("_dow" if a.dow else ""); pd.concat(P).round(4).to_csv(f"met/align_joint_v1{sfx}.csv", index=False); pd.DataFrame(Q).round(4).to_csv(f"met/align_joint_v1_lagprofile{sfx}.csv", index=False)
    if Z: pd.DataFrame(Z).round(4).to_csv(f"met/align_joint_v1_placebo_size{sfx}.csv", index=False); print(pd.DataFrame(Z).to_string(index=False))
def selftest_v04():
    """J10/J11 fixture: grade3 refuses a J6-only support and a J2-only support; two independent series demeaned in the same (hour, weekend) cells give a placebo centre at zero (the finite-cell hypothesis of the first draft is thereby refuted and no correction is applied)."""
    assert grade3("SUPPORTED_POS", 0.0, 0.2) == "UNRESOLVED" and grade3("UNRESOLVED", 0.0, 0.0) == "UNRESOLVED" and grade3("SUPPORTED_POS", 0.01, 0.05) == "SUPPORTED_POS" and grade3("SUPPORTED_NEG", 0.99, 0.02) == "SUPPORTED_NEG"
    rng = np.random.default_rng(44); nd = 420; n = 24 * nd; day = np.repeat(np.arange(nd), 24); hod = np.tile(np.arange(24), nd); wend = (day % 7) >= 5; month = np.zeros(n, int)
    a = dow_demean(rng.normal(0, 1, n) + np.where(wend, -0.5, 0.2), month, hod, wend)
    H = rng.normal(0, 1, n) + np.where(wend, -1.0, 0.4); cs = []
    for _ in range(300):
        sh = int(rng.integers(1, 9)) * 7 * 24; x = dow_demean(np.roll(H, sh), month, hod, wend); z = (x - x.mean()) / x.std(); cs.append(ols_slope(z, a))
    obs = float(np.median(cs)); se = float(np.std(cs) / np.sqrt(len(cs)))
    assert abs(obs) < 3 * se + 0.01, f"J11: independent series demeaned in the same cells should centre at zero, got {obs:.4f} (se {se:.4f})"
    print(f"selftest v0.4 passed: grade3 three-way rule holds on four cases; two independent cell-demeaned series with a shared weekday cycle removed give a placebo centre {obs:.4f} (se {se:.4f}), so the negative centres in the data are structure, not demeaning")
def selftest_v03():
    """J7/J8 fixture: count and receptor share a weekday cycle, no hourly response; mixed-step placebos without weekend demeaning must inflate the size above 0.10; whole-week placebos with it must hold 0.08 or under (week blocks throughout)."""
    rng = np.random.default_rng(33); nd = 280; n = 24 * nd; day = np.repeat(np.arange(nd), 24); wk = day // 7; dow = day % 7; hod = np.tile(np.arange(24), nd); wend = dow >= 5
    cyc = np.where(wend, -1.0, 0.4)[:]; H = cyc + np.repeat(rng.normal(0, 0.5, nd), 24) + rng.normal(0, 0.5, n); roads = {"A": H, "B": H + rng.normal(0, 0.3, n)}
    a = 0.6 * cyc + 0.4 * np.repeat(rng.normal(0, 1, nd), 24) + rng.normal(0, 1, n)
    def dm(x): return x if not SELF_DOW else dow_demean(x, np.zeros(n, int), hod, wend)
    def size(step, use_dow):
        global SELF_DOW; SELF_DOW = use_dow; aa = dm(a); hits = 0
        for _ in range(60):
            sh = (int(rng.integers(1, 9)) * step if step > 1 else int(rng.integers(3, 60))) * 24
            Hp = {}
            for r in roads:
                x = dm(np.roll(roads[r], sh)); Hp[(r, 0)] = (x - x.mean()) / x.std()
            dp = joint_draws(aa, Hp, day, 60, rng, blocks=wk); pooled = np.nanmean(np.column_stack([dp[(r, 0)] for r in roads]), 1); hits += int(grade(np.nanmean(pooled > 0)) != "UNRESOLVED")
        return hits / 60
    s_old, s_new = size(1, False), size(7, True)
    assert s_old > 0.10, f"J7/J8 fixture: mixed-step placebos without weekend demeaning should inflate the size, got {s_old:.3f}"
    assert s_new <= 0.08, f"J7/J8: whole-week placebos with weekend demeaning should hold the size, got {s_new:.3f}"
    print(f"selftest v0.3 passed: size with mixed-step placebos and no weekend class {s_old:.3f} -> whole-week placebos with weekend class {s_new:.3f} (week blocks)")
SELF_DOW = False
def selftest_v02():
    """J5/J6 fixture: a receptor with a week-long common shock and no response (beta = 0). Placebo size under day blocks must exceed 0.10; under week blocks it must fall by at least half."""
    rng = np.random.default_rng(21); nd = 280; n = 24 * nd; day = np.repeat(np.arange(nd), 24); wk = day // 7
    base = rng.normal(0, 1, n); roads = {r: base + rng.normal(0, 0.3, n) for r in ("A", "B")}
    shock = np.repeat(rng.normal(0, 1, nd // 7 + 1), 24 * 7)[:n]; a = 0.8 * shock + 0.3 * np.repeat(rng.normal(0, 1, nd), 24) + rng.normal(0, 1, n)
    Hbase = np.repeat(rng.normal(0, 1, nd // 7 + 1), 24 * 7)[:n]; roads = {r: Hbase + v for r, v in roads.items()}   # the count carries the same weekly rhythm, as a corridor does
    def size(blk):
        hits = 0
        for _ in range(60):
            sh = int(rng.integers(3, 60)) * 24; Hp = {(r, 0): ((np.roll(roads[r], sh) - np.roll(roads[r], sh).mean()) / np.roll(roads[r], sh).std()) for r in roads}
            dp = joint_draws(a, Hp, day, 60, rng, blocks=blk); pooled = np.nanmean(np.column_stack([dp[(r, 0)] for r in roads]), 1); hits += int(grade(np.nanmean(pooled > 0)) != "UNRESOLVED")
        return hits / 60
    sd, sw = size(day), size(wk)
    assert sd > 0.10, f"J5 fixture: day-block size should be inflated, got {sd:.3f}"
    assert sw <= 0.5 * sd, f"J5: week block should at least halve the size, day {sd:.3f} week {sw:.3f}"
    p, g = calibrate(0.5, np.r_[np.zeros(99), 0.6]); assert g == "SUPPORTED_POS" and p <= 0.025, (p, g)
    p2, g2 = calibrate(0.0, rng.normal(0, 1, 100)); assert g2 == "UNRESOLVED", (p2, g2)
    print(f"selftest v0.2 passed: placebo size day {sd:.3f} -> week {sw:.3f}; J6 calibration grades a far-tail observation supported and a central one unresolved")
def selftest():
    rng = np.random.default_rng(5); n = 24 * 150; day = np.repeat(np.arange(150), 24)
    base = rng.normal(0, 1, n); roads = {r: base + rng.normal(0, 0.3, n) for r in ("A", "B", "C")}      # three counts of one corridor: shared signal, small own noise
    a = 0.15 * base + 0.6 * np.repeat(rng.normal(0, 1, 150), 24) + rng.normal(0, 1, n)                 # receptor: true beta 0.15 at lag 0 plus a day-level common shock
    Hz = {(r, l): (np.roll(roads[r], l) - np.roll(roads[r], l).mean()) / np.roll(roads[r], l).std() for r in roads for l in (0, 3)}
    dr = joint_draws(a, Hz, day, 300, rng); T, prof = summarise(dr, list(roads), [0, 3])
    M = np.column_stack([dr[(r, 0)] for r in roads]); rho = np.corrcoef(M.T); off = rho[np.triu_indices(3, 1)]
    sd_joint = np.nanstd(M.mean(1)); sd_indep = np.sqrt((np.nanvar(M, 0)).sum()) / 3
    assert off.min() > 0.6, f"J1: shared-hour roads must co-move across draws, got {off}"
    assert sd_joint > 1.5 * sd_indep, f"J2: the joint pooled sd ({sd_joint:.4f}) must exceed the independence sd ({sd_indep:.4f})"
    assert T.loc[T.lag_h == 0, "grade"].iloc[0] == "SUPPORTED_POS" and prof["pr_decline"] > 0.95, (T, prof)
    print(f"selftest passed: cross-road draw correlation {off.round(2)}; pooled sd joint {sd_joint:.4f} vs independence {sd_indep:.4f} (ratio {sd_joint / sd_indep:.2f}); lag-0 mean {T.mu.iloc[0]:.3f} [{T.lo.iloc[0]:.3f}, {T.hi.iloc[0]:.3f}] SUPPORTED_POS; Pr(decline) {prof['pr_decline']:.3f}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=400); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--placebo", type=int, default=0); ap.add_argument("--block", choices=["day", "week"], default="day"); ap.add_argument("--placebo-step", dest="placebo_step", type=int, default=7); ap.add_argument("--dow", action="store_true"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--selftest-v02", action="store_true"); ap.add_argument("--selftest-v03", action="store_true"); ap.add_argument("--selftest-v04", action="store_true"); a = ap.parse_args(); selftest_v04() if a.selftest_v04 else selftest_v03() if a.selftest_v03 else selftest_v02() if a.selftest_v02 else selftest() if a.selftest else run(a)
