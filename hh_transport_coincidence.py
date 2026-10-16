#!/usr/bin/env python
r"""hh_transport_coincidence.py v0.1.2 (2026-10-16, CEAR v1.0.25) -- coincidence in the dispersion sense: the receptor at hour t is compared
with the traffic of the hour its air actually crossed the road, found by a back-trajectory through the hourly wind field, not with traffic
at a fixed lag inside a fixed cone. Delay and circulation enter through the trajectory: a wind that turns between hours bends it.
Back-trajectory: from receptor s at the end of hour t, step back in dt minutes; in hour t-j the air moved toward theta+180 at u, so going
back moves the parcel toward theta (upwind) by u*dt. Arrival: first step whose distance to road r is <= r0 (a polyline from --roads, else the
counting station with radius r0). tau_{s,r,t} = elapsed time; emission hour e = t - floor(tau). Horizon T_max hours.
Tests, fixed before the run (literature/METHOD_NOTES_v1_add_DC.md):
  T1 arrival   beta_arr  = slope of eps_{s,t} on z(H_{r,e}) over arrived hours; interval > 0
  T2 contrast  beta_arr - beta_not, beta_not = slope on z(H_{r,t}) over hours whose trajectory never meets the road; interval > 0
  T3 order     beta_arr - beta_lead, beta_lead = slope on z(H_{r,e+3}) over arrived hours (traffic three hours after the air passed); > 0
  T4 delay     beta_arr - beta_fix, beta_fix = slope on z(H_{r,t}) over arrived hours (fixed lag 0); reported, not in the verdict
Verdict: DISPERSION = T1 & T2 & T3; TIMING-ONLY = T1 & not T2; NONE = not T1. Paired circular block bootstrap of k days (--block-days).
Usage: python hh_transport_coincidence.py [--block-days 3] [--B 300] [--r0 300] [--tmax 3] [--wdcol drct] [--wscol ws_ms] [--roads FILE.jsonl]
       python hh_transport_coincidence.py --selftest"""
import os, sys, glob, json, argparse, numpy as np, pandas as pd
import functools; print = functools.partial(print, flush=True)
LAST = {}
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}; R_E = 6371000.0
def to_xy(lat, lon, lat0, lon0): return np.radians(np.asarray(lon) - lon0) * R_E * np.cos(np.radians(lat0)), np.radians(np.asarray(lat) - lat0) * R_E
def seg_dist(px, py, xs, ys):
    """distance from points (px, py) to polyline (xs, ys); a single vertex is a point."""
    if len(xs) == 1: return np.hypot(px - xs[0], py - ys[0])
    d = np.full(np.shape(px), np.inf)
    for i in range(len(xs) - 1):
        ax, ay, bx, by = xs[i], ys[i], xs[i + 1], ys[i + 1]; vx, vy = bx - ax, by - ay; L2 = vx * vx + vy * vy or 1e-9
        u = np.clip(((px - ax) * vx + (py - ay) * vy) / L2, 0, 1); d = np.minimum(d, np.hypot(px - (ax + u * vx), py - (ay + u * vy)))
    return d
def arrival(theta, u, road_xy, rec_xy, r0=300.0, tmax=3, dt_min=5):
    """theta, u: hourly arrays (wind FROM, deg; m/s), index 0 = earliest hour. Returns tau hours (nan if no arrival within tmax) per hour.
    v0.1.2: all hours advance together (vectorised); same steps, same stopping rule as the per-hour loop of v0.1.1."""
    n = len(theta); tau = np.full(n, np.nan); steps = int(60 / dt_min); xs, ys = road_xy
    th = np.radians(np.asarray(theta, float)); uu = np.asarray(u, float)
    if seg_dist(np.array([rec_xy[0]]), np.array([rec_xy[1]]), xs, ys)[0] <= r0: return np.zeros(n)
    x = np.full(n, float(rec_xy[0])); y = np.full(n, float(rec_xy[1])); alive = np.ones(n, bool); idx = np.arange(n); el = 0.0
    for j in range(tmax):
        h = np.clip(idx - j, 0, n - 1); thj, uj = th[h], uu[h]
        alive &= (idx - j >= 0) & np.isfinite(thj) & np.isfinite(uj)
        dx = np.where(alive, np.sin(thj) * uj * dt_min * 60, 0.0); dy = np.where(alive, np.cos(thj) * uj * dt_min * 60, 0.0)
        for _ in range(steps):
            el += dt_min / 60; a = np.flatnonzero(alive)
            if a.size == 0: return tau
            x[a] += dx[a]; y[a] += dy[a]; hit = seg_dist(x[a], y[a], xs, ys) <= r0
            tau[a[hit]] = el; alive[a[hit]] = False
    return tau
def slope(a, h):
    m = np.isfinite(a) & np.isfinite(h)
    if m.sum() < 40 or np.std(h[m]) == 0: return np.nan
    return float(np.polyfit((h[m] - h[m].mean()) / h[m].std(), a[m], 1)[0])
def stats_of(g):
    arr = np.isfinite(g.tau.values)
    return dict(arr=slope(g.y.values[arr], g.He.values[arr]), not_=slope(g.y.values[~arr], g.H0.values[~arr]),
                lead=slope(g.y.values[arr], g.Hlead.values[arr]), fix=slope(g.y.values[arr], g.H0.values[arr]))
def boot(g, B, k, rng):
    ud = np.unique(g.day.values); idx = {d: np.where(g.day.values == d)[0] for d in ud}; out = []
    for _ in range(B):
        sel = np.concatenate([idx[ud[(s0 + j) % len(ud)]] for s0 in rng.integers(0, len(ud), -(-len(ud) // k)) for j in range(k)])
        out.append(stats_of(g.iloc[sel]))
    return pd.DataFrame(out)
def ci(x): x = np.asarray(x, float); x = x[np.isfinite(x)]; return (np.percentile(x, 2.5), np.percentile(x, 97.5)) if len(x) > 20 else (np.nan, np.nan)
def analyse_cell(df, ycol, H, road_xy, rec_xy, wd, ws, B, k, rng, r0, tmax):
    """df indexed by hourly UTC, sorted; H hourly anomaly series on the same index."""
    tau = arrival(df[wd].values, df[ws].values, road_xy, rec_xy, r0, tmax)
    e = np.arange(len(df)) - np.floor(np.nan_to_num(tau, nan=0)).astype(int); Hv = H.values
    He = np.where(np.isfinite(tau) & (e >= 0), Hv[np.clip(e, 0, len(Hv) - 1)], np.nan)
    Hl = np.where(np.isfinite(tau) & (e + 3 < len(Hv)), Hv[np.clip(e + 3, 0, len(Hv) - 1)], np.nan)
    g = pd.DataFrame(dict(y=df[ycol].values, He=He, H0=Hv, Hlead=Hl, tau=tau, day=df.day.values))
    g = g[df.keep.values]; LAST["g"] = g.assign(hour_utc=df.index[df.keep.values]); pt = stats_of(g); bt = boot(g, B, k, rng)
    T1 = ci(bt.arr); T2 = ci(bt.arr - bt.not_); T3 = ci(bt.arr - bt.lead); T4 = ci(bt.arr - bt.fix)
    v = "DISPERSION" if T1[0] > 0 and T2[0] > 0 and T3[0] > 0 else ("TIMING-ONLY" if T1[0] > 0 else "NONE")
    f = lambda p, c: f"{p:+.3f} [{c[0]:+.3f}, {c[1]:+.3f}]"
    return dict(arrived_share=round(float(np.isfinite(g.tau).mean()), 3), median_tau_h=round(float(np.nanmedian(g.tau)), 2) if np.isfinite(g.tau).any() else np.nan,
                T1_arr=f(pt["arr"], T1), T2_arr_minus_not=f(pt["arr"] - pt["not_"], T2), T3_arr_minus_lead=f(pt["arr"] - pt["lead"], T3), T4_arr_minus_fixed=f(pt["arr"] - pt["fix"], T4), verdict=v)
def main(a):
    sys.path.insert(0, os.getcwd()); from hh_diurnal_align import hourly_heavy; from hh_traffic_coincidence import trilaterate
    h = pd.read_csv("hh_hourly_v2.csv"); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    h = h[~h.index.duplicated()].asfreq("h"); loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h["keep"] = ~h.smoke.fillna(True).astype(bool) & ~h.calm.fillna(True).astype(bool)
    if a.hours: lo_, hi_ = map(int, a.hours.split("-")); h["keep"] &= (h.hod >= lo_) & (h.hod <= hi_)
    if a.umax: h["keep"] &= h[a.wscol] < a.umax
    G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); rec = trilaterate(G); lat0, lon0 = 32.08, -81.13
    roads = {}
    if a.roads and os.path.exists(a.roads):
        for line in open(a.roads, encoding="utf-8"):
            o = json.loads(line); st = str(o.get("station") or o.get("ref") or ""); cs = o.get("coords") or o.get("coordinates")
            if st and cs: roads[st] = to_xy([c[1] for c in cs], [c[0] for c in cs], lat0, lon0)
    rng = np.random.default_rng(0); rows = []
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(st, "no station file"); continue
        Hr = hourly_heavy(fs[0]).reindex(h.index); H = Hr - Hr.groupby([h.month, h.hod]).transform("mean")
        g = G[G.station == st].iloc[0]; rxy = roads.get(st) or to_xy([float(g.lat)], [float(g.lon)], lat0, lon0); geom = "polyline" if st in roads else "station point"
        for s, col in EXC.items():
            if col not in h: continue
            sxy = tuple(np.ravel(to_xy([rec[s][0]], [rec[s][1]], lat0, lon0)))
            r = analyse_cell(h, col, H, rxy, sxy, a.wdcol, a.wscol, a.B, a.block_days, rng, a.r0, a.tmax); r.update(receptor=s, station=st, geometry=geom); rows.append(r); print(r)
            if a.export_hourly: LAST["g"].to_csv(f"met/hh_transport_hourly_{s}_{st}{a.tag}_v1.csv", index=False)
    V = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); V.to_csv(f"met/hh_transport_coincidence_k{a.block_days}{a.tag}_v1.csv", index=False)
    pd.set_option("display.width", 250); print("block days:", a.block_days, "r0:", a.r0, "tmax:", a.tmax); print(V.to_string(index=False))
def selftest():
    rng = np.random.default_rng(5); n = 24 * 120; t = pd.date_range("2025-06-01", periods=n, freq="h", tz="UTC")
    theta = (180 + 60 * np.sin(np.arange(n) / 7.0) + rng.normal(0, 25, n)) % 360; u = rng.gamma(3, 1.0, n) + 0.5
    road = (np.array([-3000.0, 3000.0]), np.array([-2000.0, -2000.0])); rec = (0.0, 0.0)   # road 2 km south of the receptor, east-west
    z = rng.normal(0, 1, n); a_ = np.zeros(n)
    for i in range(1, n): a_[i] = 0.8 * a_[i - 1] + z[i]
    H = pd.Series(a_, index=t)
    tau = arrival(theta, u, road, rec, 300, 3); e = np.arange(n) - np.floor(np.nan_to_num(tau, nan=0)).astype(int)
    y = np.where(np.isfinite(tau) & (e >= 0), 0.5 * H.values[np.clip(e, 0, n - 1)], 0) + rng.normal(0, 0.5, n)
    df = pd.DataFrame(dict(wd=theta, ws=u, y=y, keep=True), index=t); df["day"] = t.tz_convert(TZ).normalize().tz_localize(None)
    r = analyse_cell(df, "y", H, road, rec, "wd", "ws", 80, 3, rng, 300, 3)
    df["y2"] = 0.4 * H.values + rng.normal(0, 0.5, n); r2 = analyse_cell(df, "y2", H, road, rec, "wd", "ws", 80, 3, rng, 300, 3)
    assert r["verdict"] == "DISPERSION", r; assert r2["verdict"] == "TIMING-ONLY", r2
    assert abs(arrival(np.array([180.0]), np.array([2000 / 3600 / 0.5]), road, rec, 1, 3)[0] - 0.5) < 0.09   # 2 km at 1.11 m/s ~ 0.5 h
    print("selftest ok: delayed plume ->", r["verdict"], "(arrived", r["arrived_share"], "median tau", r["median_tau_h"], "h); shared clock ->", r2["verdict"])
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=300); ap.add_argument("--block-days", type=int, default=3); ap.add_argument("--r0", type=float, default=300)
    ap.add_argument("--tmax", type=int, default=3); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--roads"); ap.add_argument("--hours"); ap.add_argument("--umax", type=float); ap.add_argument("--tag", default=""); ap.add_argument("--export-hourly", action="store_true")
    ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
