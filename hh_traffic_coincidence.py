#!/usr/bin/env python
"""hh_traffic_coincidence.py v0.2 (2026-10-16, CEAR v1.0.25; --block-days) -- the foundation test the TeX lacked: do hours of more counted heavy
traffic coincide with hours of more receptor PM2.5 excess *in the geometry only dispersion produces*?
Axioms tested (fixed before the run; literature/METHOD_NOTES_v1_add_CZ.md):
  D1 timing     beta(lag 0) > 0 over all hours (interval excludes zero)
  D2 direction  beta(Up) - beta(Down) > 0 (paired day-block interval excludes zero), Up/Down = +-45 deg cones about the bearing
                from receptor s to station r (wind FROM direction)
  D3 causality  beta(Up, lag 0) - beta(Up, lead 3) > 0 (paired interval excludes zero): traffic three hours later must not predict now
  D4 range      beta(Up, stable) > beta(Up, unstable)  (reported, not part of the verdict: the proxy for class is coarse)
Verdict per (s, r): DISPERSION = D1 & D2 & D3; TIMING-ONLY = D1 & not D2; NONE = not D1; PORT-OVERLAP flags cells whose Up cone shares
bearings with the port sector [320, 020], where a positive D2 cannot separate the road from the terminal.
Inputs: hh_hourly_v2.csv (hour_utc, smoke, calm, ws_ms, a wind-direction column, win, excess_*), Drakewell station files as read by
hh_diurnal_align.hourly_heavy (same H construction: daily FHWA 8-13 x all-vehicle hourly share, minus month-by-hour mean).
Receptor coordinates: trilaterated from met/drakewell_station_geometry_v1.csv (km_og, km_hh, km_wv), residual printed.
Outputs: met/hh_traffic_coincidence_v1.csv (all betas), met/hh_traffic_coincidence_verdict_v1.csv, stdout tables.
Usage: python hh_traffic_coincidence.py [--B 300] [--wdcol NAME]     python hh_traffic_coincidence.py --selftest"""
import os, sys, glob, argparse, numpy as np, pandas as pd
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
BLOCK_DAYS = 1
PORT = (320, 20); WDC = ["wd_deg", "wdir_deg", "wind_dir", "wdir", "wd", "dir_deg", "drct", "wd_ksav", "ksav_wd"]
def angdist(a, b): d = np.abs((np.asarray(a, float) - b) % 360); return np.minimum(d, 360 - d)
def in_port(x): return (x >= PORT[0]) | (x <= PORT[1])
def hav(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2); dl = np.radians(np.asarray(lon2) - lon1)
    return 2 * 6371.0 * np.arcsin(np.sqrt(np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2))
def bearing(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2); dl = np.radians(lon2 - lon1)
    return float((np.degrees(np.arctan2(np.sin(dl) * np.cos(p2), np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl))) + 360) % 360)
def trilaterate(G):
    from scipy.optimize import least_squares
    G = G[G.lat.notna() & G.km_og.notna()].astype({"lat": float, "lon": float}); out = {}
    for s in ("og", "hh", "wv"):
        f = lambda v: hav(v[0], v[1], G.lat.values, G.lon.values) - G["km_" + s].astype(float).values
        sol = least_squares(f, [G.lat.mean(), G.lon.mean()]); out[s] = (sol.x[0], sol.x[1], float(np.sqrt(np.mean(sol.fun ** 2))))
    return out
def fit(a, h):
    m = np.isfinite(a) & np.isfinite(h)
    if m.sum() < 60 or np.std(h[m]) == 0: return np.nan
    hz = (h[m] - h[m].mean()) / h[m].std(); return float(np.polyfit(hz, a[m], 1)[0])
def boot(df, ycol, stats, B, rng):
    """stats: dict name -> (mask_fn, hcol). Paired day-block bootstrap: every statistic is recomputed on the same resampled days."""
    days = df.day.values; ud = np.unique(days); idx = {d: np.where(days == d)[0] for d in ud}
    point = {k: fit(df[ycol].values[m(df)], df[h].values[m(df)]) for k, (m, h) in stats.items()}; draws = {k: [] for k in stats}
    for _ in range(B):
        g = df.iloc[np.concatenate([idx[ud[(s0 + j) % len(ud)]] for s0 in rng.integers(0, len(ud), -(-len(ud) // BLOCK_DAYS)) for j in range(BLOCK_DAYS)])]
        for k, (m, h) in stats.items(): mm = m(g); draws[k].append(fit(g[ycol].values[mm], g[h].values[mm]))
    return point, {k: np.array(v, float) for k, v in draws.items()}
def ci(x): x = x[np.isfinite(x)]; return (np.percentile(x, 2.5), np.percentile(x, 97.5)) if len(x) > 20 else (np.nan, np.nan)
def analyse(h, roads, geo, B=300, seed=0, wdcol="wd"):
    rng = np.random.default_rng(seed); h = h.copy(); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]
    h["stable"] = ((h.hod >= 20) | (h.hod <= 5)) & (h.ws_ms < 3); h["unstable"] = (h.hod >= 10) & (h.hod <= 15)
    rows, verdict = [], []
    for r, Hr in roads.items():
        h["H"] = Hr.reindex(h.index).values; h["H"] = h.H - h.groupby(["month", "hod"]).H.transform("mean")
        for L in (-3, -2, -1, 1, 2, 3): h[f"H{L:+d}"] = h.H.shift(L)
        for s, col in EXC.items():
            if col not in h or (s, r) not in geo: continue
            b = geo[(s, r)]; up = angdist(h[wdcol], b) < 45; dn = angdist(h[wdcol], (b + 180) % 360) < 45
            g = h.assign(up=up, dn=dn); cone = (b + np.arange(-45, 46)) % 360; port_ov = int(in_port(cone).sum())
            st = {"all_0": (lambda d: np.ones(len(d), bool), "H"), "up_0": (lambda d: d.up.values, "H"), "down_0": (lambda d: d.dn.values, "H"),
                  "up_lead3": (lambda d: d.up.values, "H-3"), "up_lag1": (lambda d: d.up.values, "H+1"),
                  "up_stable": (lambda d: (d.up & d.stable).values, "H"), "up_unstable": (lambda d: (d.up & d.unstable).values, "H")}
            pt, dr = boot(g, col, st, B, rng)
            for k in st: lo, hi = ci(dr[k]); rows.append(dict(road=r, receptor=s, stat=k, beta=round(pt[k], 3), lo=round(lo, 3), hi=round(hi, 3), n=int(st[k][0](g).sum())))
            d2 = ci(dr["up_0"] - dr["down_0"]); d3 = ci(dr["up_0"] - dr["up_lead3"]); d1 = ci(dr["all_0"]); d4 = ci(dr["up_stable"] - dr["up_unstable"])
            D1, D2, D3 = d1[0] > 0, d2[0] > 0, d3[0] > 0
            v = "DISPERSION" if D1 and D2 and D3 else ("TIMING-ONLY" if D1 and not D2 else ("NONE" if not D1 else "D2-ONLY"))
            verdict.append(dict(receptor=s, road=r, bearing=round(b), port_overlap_deg=port_ov, D1_lo=round(d1[0], 3), D2_up_minus_down=f"{pt['up_0']-pt['down_0']:.3f} [{d2[0]:.3f}, {d2[1]:.3f}]",
                                D3_lag0_minus_lead3=f"{pt['up_0']-pt['up_lead3']:.3f} [{d3[0]:.3f}, {d3[1]:.3f}]", D4_stable_minus_unstable=f"{pt['up_stable']-pt['up_unstable']:.3f} [{d4[0]:.3f}, {d4[1]:.3f}]",
                                verdict=v + (" (PORT-OVERLAP)" if port_ov and v == "DISPERSION" else "")))
    return pd.DataFrame(rows), pd.DataFrame(verdict)
def main(a):
    sys.path.insert(0, os.getcwd()); from hh_diurnal_align import hourly_heavy
    h = pd.read_csv("hh_hourly_v2.csv"); wd = a.wdcol or next((c for c in WDC if c in h.columns), None)
    if wd is None: sys.exit("no wind-direction column; candidates %s; columns with 'd': %s" % (WDC, [c for c in h.columns if "d" in c.lower()][:40]))
    G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); rec = trilaterate(G)
    for s, (la, lo, rm) in rec.items(): print(f"receptor {s}: {la:.5f}, {lo:.5f}  trilateration rmse {rm*1000:.0f} m")
    roads, geo = {}, {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(st, "no station file"); continue
        roads[st] = hourly_heavy(fs[0]); g = G[G.station == st].iloc[0]
        for s, (la, lo, _) in rec.items(): geo[(s, st)] = bearing(la, lo, float(g.lat), float(g.lon))
    R, V = analyse(h, roads, geo, a.B, wdcol=wd); os.makedirs("met", exist_ok=True)
    R.to_csv(f"met/hh_traffic_coincidence_k{BLOCK_DAYS}_v2.csv", index=False); V.to_csv(f"met/hh_traffic_coincidence_verdict_k{BLOCK_DAYS}_v2.csv", index=False); print("block days:", BLOCK_DAYS)
    pd.set_option("display.width", 250); print("wind-direction column:", wd); print(V.to_string(index=False)); print(R.pivot_table(index=["road", "receptor"], columns="stat", values="beta").to_string())
def selftest():
    rng = np.random.default_rng(3); t = pd.date_range("2025-06-01", periods=24 * 150, freq="h", tz="UTC"); loc = t.tz_convert(TZ)
    H = pd.Series(60 + 40 * np.exp(-((loc.hour - 8) / 2.5) ** 2) * (loc.dayofweek < 5) + rng.normal(0, 8, len(t)), index=t)
    wd = rng.uniform(0, 360, len(t)); ws = rng.gamma(2.0, 1.5, len(t)); Hd = H - H.groupby([loc.month, loc.hour]).transform("mean")
    up_a = angdist(wd, 180) < 45; shared = 0.01 * Hd.values
    h = pd.DataFrame(dict(hour_utc=t, smoke=False, calm=False, ws_ms=ws, wd=wd, win="all"))
    h["excess_ogeecheeton"] = 0.04 * Hd.values * up_a + rng.normal(0, 0.5, len(t))          # responds only when the road (bearing 180) is upwind
    h["excess_woodville"] = 0.03 * Hd.values + rng.normal(0, 0.5, len(t))                     # responds in every direction: shared clock
    h["excess_hudson"] = rng.normal(0, 0.5, len(t))                                            # no response
    R, V = analyse(h, {"X": H}, {("og", "X"): 180.0, ("wv", "X"): 180.0, ("hh", "X"): 180.0}, B=80)
    v = V.set_index("receptor").verdict
    assert v["og"].startswith("DISPERSION"), V; assert v["wv"] == "TIMING-ONLY", V; assert v["hh"] == "NONE", V
    assert angdist(350, 10) == 20 and in_port(np.array([330, 10, 100])).tolist() == [True, True, False]
    print("selftest ok:", v.to_dict())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=300); ap.add_argument("--wdcol"); ap.add_argument("--stations", default="510649,510107,510129")
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--block-days", type=int, default=1); a = ap.parse_args(); BLOCK_DAYS = a.block_days; selftest() if a.selftest else main(a)
