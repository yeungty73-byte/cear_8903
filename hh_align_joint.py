# hh_align_joint.py v0.1 -- 2026-10-23 CEAR v1.0.34 (turn 7). The counts-to-receptor foundation re-estimated jointly, replacing the summary-level pooling of hh_align_pool.py v0.1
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
def joint_draws(a, Hz, day, B, rng):
    """a: receptor anomaly (n,), Hz: dict (road, lag) -> standardised lagged count (n,), day: (n,) day labels. Returns dict key -> (B,) draws (J1)."""
    keys = list(Hz); days = np.unique(day); idx = {d: np.where(day == d)[0] for d in days}; out = {k: np.empty(B) for k in keys}
    for b in range(B):
        ix = np.concatenate([idx[days[i]] for i in rng.choice(len(days), len(days), replace=True)])
        for k in keys:
            m = ~np.isnan(a[ix]) & ~np.isnan(Hz[k][ix]); out[k][b] = ols_slope(Hz[k][ix][m], a[ix][m]) if m.sum() > 60 else np.nan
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
def run(a):
    from hh_diurnal_align import hourly_heavy, zscore, TZ, EXC
    h = pd.read_csv("hh_hourly_v2.csv"); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; h["wkday"] = h.day.dt.dayofweek < 5
    roads = {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if fs:
            H = hourly_heavy(fs[0]).reindex(h.index); roads[st] = (H - H.groupby([h.month, h.hod]).transform("mean")).values; print(f"{st}: {os.path.basename(fs[0])}")
        else: print(f"{st}: no station file")
    rng = np.random.default_rng(11); lags = [0, 1, 2, 3]; P, Q, Z = [], [], []
    for w in ["all", "weekday", "ctrl25", "pre26", "post26"]:
        g = h if w == "all" else (h[h.wkday] if w == "weekday" else h[h.win == w])
        if len(g) < 200: continue
        gi = h.index.get_indexer(g.index)
        for s, col in EXC.items():
            if col not in g or g[col].notna().sum() < 60: continue
            a_ = g[col].values.astype(float); day = g.day.values
            Hz = {(r, l): zscore(pd.Series(np.roll(roads[r], l)[gi])).values for r in roads for l in lags}
            dr = joint_draws(a_, Hz, day, a.B, rng); T, prof = summarise(dr, list(roads), lags); T["receptor"] = s; T["window"] = w; P.append(T)
            Q.append(dict(receptor=s, window=w, **prof))
            if a.placebo:
                hits = 0
                for _ in range(a.placebo):
                    sh = int(rng.integers(3, 60)) * 24; Hp = {(r, 0): zscore(pd.Series(np.roll(roads[r], sh)[gi])).values for r in roads}
                    dp = joint_draws(a_, Hp, day, max(a.B // 4, 50), rng); pooled = np.nanmean(np.column_stack([dp[(r, 0)] for r in roads]), 1); p = np.nanmean(pooled > 0)
                    hits += int(grade(p) != "UNRESOLVED")
                Z.append(dict(receptor=s, window=w, placebo_draws=a.placebo, size=hits / a.placebo))
            print(f"[{w} {s}] " + T[["lag_h", "mu", "lo", "hi", "pr_pos", "grade"]].round(3).to_string(index=False).replace(chr(10), " | ") + f" || beta0-beta3 {prof['decline_med']:.3f} [{prof['decline_lo']:.3f}, {prof['decline_hi']:.3f}] Pr(decline) {prof['pr_decline']:.3f}")
    os.makedirs("met", exist_ok=True); pd.concat(P).round(4).to_csv("met/align_joint_v1.csv", index=False); pd.DataFrame(Q).round(4).to_csv("met/align_joint_v1_lagprofile.csv", index=False)
    if Z: pd.DataFrame(Z).to_csv("met/align_joint_v1_placebo_size.csv", index=False); print(pd.DataFrame(Z).to_string(index=False))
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
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=400); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--placebo", type=int, default=0); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else run(a)
