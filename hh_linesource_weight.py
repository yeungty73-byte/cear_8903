#!/usr/bin/env python
r"""hh_linesource_weight.py v0.1 (2026-10-16, CEAR v1.0.27). Finite-line-source dilution weight for the counted-road exposure, after
Venkatram & Horst (2006), Atmos. Environ. 40, 2401-2408 (READING_NOTES DE). For a receptor at (Xr, Yr) in the road's frame (X normal to the
road, Y along it, road from Y1 to Y2), ground-level source and receptor, wind at angle theta to the road normal, the Gaussian line-source
integral (their Eq. 3) is
    C/q = int_{Y1}^{Y2} dYs / (pi U sy(xr) sz(xr)) * exp(-yr^2 / (2 sy(xr)^2)),   xr = Xr cos th - (Yr - Ys) sin th,  yr = (Yr - Ys) cos th + Xr sin th   (their Eq. 1; the OCR drops the minus signs).
Three evaluations are provided and compared: EXACT (numerical, n point sources; the paper's reference), HV (their Eq. 10, prefactor q/(sqrt(2 pi) U cos th sz): sz at the effective
distance Xr/cos th, sy at the end-point distances, erf limits with the downwind-segment rule of their Eq. 11) and LE (Calder-Esplin, their
Eq. 5: both sigmas at Xr/cos th). Plume spreads: Briggs (1973) urban curves by Pasquill class (A-B, C, D, E-F). Only xr > 0 contributes.
Assumptions carried into the TeX panel: Gaussian crosswind profile; steady wind within the hour; ground-level release; no deposition or
chemistry (PM2.5 mass over 1-6 km: both < 6 %, tab in 8.4.5); sigma curves from Briggs urban. Validity (paper, Fig. 3 and 5): HV error < 1 %
except |theta| -> 90 deg or normalised concentration < 1e-2; LE error > 1 % beyond 60-70 deg. Our receptors sit at Xr/L = 1-6 for 1 km
segments, outside the paper's 0.01-1 L range, so the hourly weight uses EXACT on segments <= 250 m and reports HV beside it (contrast rule).
Usage:  python hh_linesource_weight.py --selftest
        python hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met/route_lines_by_station_v2.jsonl --wdcol drct --wscol ws_ms --classcol pg_class
Writes met/hh_linesource_weight_hourly_v1.csv (receptor, station, hour, w_exact, w_hv, w_le, theta_deg, arrived) and a summary to stdout."""
import sys, os, json, argparse, numpy as np, pandas as pd
from math import erf
BRIGGS = {"AB": (lambda x: 0.32 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.24 * x * np.sqrt(1 + 0.001 * x)),
          "C":  (lambda x: 0.22 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.20 * x),
          "D":  (lambda x: 0.16 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.14 * x / np.sqrt(1 + 0.0003 * x)),
          "EF": (lambda x: 0.11 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.08 * x / np.sqrt(1 + 0.0015 * x))}
CLASS = {1: "AB", 2: "AB", 3: "C", 4: "D", 5: "EF", 6: "EF"}
def exact(Xr, Yr, Y1, Y2, th, U, cls="D", n=2000):
    sy, sz = BRIGGS[cls]; Ys = np.linspace(Y1, Y2, n); dY = (Y2 - Y1) / (n - 1)
    xr = Xr * np.cos(th) - (Yr - Ys) * np.sin(th); yr = (Yr - Ys) * np.cos(th) + Xr * np.sin(th)
    ok = xr > 1.0; c = np.zeros(n); c[ok] = np.exp(-yr[ok] ** 2 / (2 * sy(xr[ok]) ** 2)) / (np.pi * U * sy(xr[ok]) * sz(xr[ok]))
    return float(np.trapz(c, dx=dY))
def hv(Xr, Yr, Y1, Y2, th, U, cls="D"):
    sy, sz = BRIGGS[cls]; ct = np.cos(th)
    if abs(ct) < 1e-6 or Xr <= 0: return np.nan
    xeff = Xr / ct; szE = sz(xeff); t = []
    for Yi in (Y1, Y2):
        xi = Xr * ct - (Yr - Yi) * np.sin(th); yi = (Yr - Yi) * ct + Xr * np.sin(th)
        t.append((np.inf if th > 0 else -np.inf) if xi <= 0 else yi / (np.sqrt(2) * sy(xi)))
    t1, t2 = t; e = lambda v: float(np.sign(v)) if np.isinf(v) else erf(v)
    return abs(e(t1) - e(t2)) / (np.sqrt(2 * np.pi) * U * szE * ct)
def le(Xr, Yr, Y1, Y2, th, U, cls="D"):
    sy, sz = BRIGGS[cls]; ct = np.cos(th)
    if abs(ct) < 1e-6 or Xr <= 0: return np.nan
    xeff = Xr / ct; syE, szE = sy(xeff), sz(xeff)
    u = [((Yr - Yi) * ct + Xr * np.sin(th)) / (np.sqrt(2) * syE) for Yi in (Y1, Y2)]
    return abs(erf(u[0]) - erf(u[1])) / (np.sqrt(2 * np.pi) * U * szE * ct)
def road_frame(seg, rec):
    """seg: ((lon,lat),(lon,lat)); rec: (lon,lat). Returns Xr (m, signed, receptor side), Yr, Y1=0, Y2=L and the road normal bearing (deg)."""
    R = 6371000.0; lat0 = np.radians((seg[0][1] + seg[1][1]) / 2)
    xy = lambda p: np.array([np.radians(p[0]) * R * np.cos(lat0), np.radians(p[1]) * R])
    a, b, r = xy(seg[0]), xy(seg[1]), xy(rec); d = b - a; L = np.linalg.norm(d); e = d / L; nrm = np.array([e[1], -e[0]])
    Xr = float(np.dot(r - a, nrm)); Yr = float(np.dot(r - a, e))
    if Xr < 0: Xr, nrm = -Xr, -nrm
    bearing = (np.degrees(np.arctan2(nrm[0], nrm[1])) + 360) % 360
    return Xr, Yr, 0.0, float(L), bearing
def split(coords, maxlen=250.0):
    R = 6371000.0; out = []
    for p, q in zip(coords, coords[1:]):
        lat0 = np.radians((p[1] + q[1]) / 2); dx = np.radians(q[0] - p[0]) * R * np.cos(lat0); dy = np.radians(q[1] - p[1]) * R; L = np.hypot(dx, dy)
        k = max(1, int(np.ceil(L / maxlen)))
        for i in range(k): out.append(((p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k), (p[0] + (q[0] - p[0]) * (i + 1) / k, p[1] + (q[1] - p[1]) * (i + 1) / k)))
    return out
def weights_for_hour(segs, rec, wd_from_deg, U, cls):
    """Sum over segments of C/q for unit emission per metre; wind FROM wd (met convention). theta = angle between the wind vector and the
    road normal pointing toward the receptor; the segment contributes only if the wind blows from road to receptor (|theta| < 90)."""
    tot = dict(exact=0.0, hv=0.0, le=0.0); arrived = False; wind_to = (wd_from_deg + 180) % 360
    for seg in segs:
        Xr, Yr, Y1, Y2, bn = road_frame(seg, rec); th = np.radians(((wind_to - bn) + 180) % 360 - 180)
        if abs(th) >= np.radians(89.0): continue
        arrived = True; tot["exact"] += exact(Xr, Yr, Y1, Y2, th, U, cls, n=400); h = hv(Xr, Yr, Y1, Y2, th, U, cls); l = le(Xr, Yr, Y1, Y2, th, U, cls)
        tot["hv"] += 0.0 if np.isnan(h) else h; tot["le"] += 0.0 if np.isnan(l) else l
    return tot, arrived
def selftest():
    L = 1000.0; U = 3.0; E = lambda *a: exact(*a, n=20000)
    c0 = E(10.0, 500.0, 0.0, L, 0.0, U, "D"); c45 = E(10.0, 500.0, 0.0, L, np.radians(45), U, "D")
    assert abs(c45 / c0 - 1) < 0.08, (c0, c45)                                   # Calder (paper Fig. 2): near the road the concentration barely depends on the angle
    worst = max(abs(hv(Xr, 500.0, 0.0, L, np.radians(th), U, "D") / E(Xr, 500.0, 0.0, L, np.radians(th), U, "D") - 1) for Xr in (100.0, 500.0) for th in (-60, -30, 0, 30, 60))
    assert worst < 0.01, worst                                                  # HV within 1 % for |theta| <= 60 deg at 0.1 L and 0.5 L (paper Fig. 3)
    e, h, l = (f(500.0, 500.0, 0.0, L, np.radians(60), U, "D") for f in (E, hv, le))
    assert abs(h / e - 1) < 0.01 < abs(l / e - 1), (e, h, l)                      # LE overpredicts at large angles, HV does not (paper Figs. 2-3)
    e2, l2 = E(500.0, 0.0, 0.0, L, np.radians(-30), U, "D"), le(500.0, 0.0, 0.0, L, np.radians(-30), U, "D")
    assert l2 / max(e2, 1e-30) > 10, (e2, l2)                                     # LE has no downwind-segment rule (paper Eq. 11); HV does
    segs = split([(-81.17, 32.08), (-81.16, 32.08)], 250.0); rec = (-81.165, 32.09)
    tot, arr = weights_for_hour(segs, rec, 180.0, U, "D"); tot2, arr2 = weights_for_hour(segs, rec, 0.0, U, "D")
    assert arr and tot["exact"] > 0 and not arr2 and tot2["exact"] == 0, (tot, arr, tot2, arr2)   # south wind carries the road to a receptor to its north; a north wind does not
    print("selftest ok: Calder ratio C(45)/C(0) = %.3f; HV worst error %.4f for |theta|<=60; at (0.5L, mid, 60 deg) HV err %.3f vs LE err %.2f; LE/exact = %.0f where the segment is downwind; %d segments; arrival logic ok" % (c45 / c0, worst, abs(h / e - 1), abs(l / e - 1), l2 / max(e2, 1e-30), len(segs)))
def main(a):
    h = pd.read_csv(a.hourly, low_memory=False); roads = [json.loads(l) for l in open(a.roads, encoding="utf-8") if l.strip()]
    rec = {}
    if a.receptors and os.path.exists(a.receptors):
        g = pd.read_csv(a.receptors); rec = {r.site: (float(r.lon), float(r.lat)) for r in g.itertuples()}
    if not rec: sys.exit("receptor coordinates needed: --receptors CSV with site,lon,lat (met/receptor_polygon_geometry_v1.csv or met/hh_source_geometry_v1.csv)")
    tcol = next((c for c in ("hour_utc", "hour", "time", "ts") if c in h.columns), None); rows = []
    for st in roads:
        segs = split([tuple(c) for c in st["coords"]], a.maxlen); sid = str(st.get("station"))
        for s, rc in rec.items():
            for r in h.itertuples():
                wd, U, pg = getattr(r, a.wdcol, np.nan), getattr(r, a.wscol, np.nan), getattr(r, a.classcol, 4)
                if not (np.isfinite(wd) and np.isfinite(U)) or U < 0.5: continue
                tot, arr = weights_for_hour(segs, rc, float(wd), float(U), CLASS.get(int(pg) if np.isfinite(pg) else 4, "D"))
                rows.append(dict(receptor=s, station=sid, hour=getattr(r, tcol) if tcol else r.Index, w_exact=tot["exact"], w_hv=tot["hv"], w_le=tot["le"], arrived=arr))
    W = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); W.to_csv("met/hh_linesource_weight_hourly_v1.csv", index=False)
    print(W.groupby(["receptor", "station"]).agg(hours=("hour", "size"), arrived_share=("arrived", "mean"), w_exact_mean=("w_exact", "mean"), w_hv_over_exact=("w_hv", lambda x: x.sum() / max(W.loc[x.index, "w_exact"].sum(), 1e-12))).round(4).to_string())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--hourly"); ap.add_argument("--roads", default="met/route_lines_by_station_v2.jsonl")
    ap.add_argument("--receptors", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--classcol", default="pg_class"); ap.add_argument("--maxlen", type=float, default=250.0)
    a = ap.parse_args(); selftest() if a.selftest or not a.hourly else main(a)
