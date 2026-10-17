#!/usr/bin/env python
r"""hh_linesource_weight.py v0.1.1 (2026-10-16, CEAR v1.0.27). Finite-line-source dilution weight for the counted-road exposure, after
Venkatram & Horst (2006), Atmos. Environ. 40, 2401-2408 (READING_NOTES DE). For a receptor at (Xr, Yr) in the road's frame (X normal to the
road, Y along it, road from Y1 to Y2), ground-level source and receptor, wind at angle theta to the road normal, the Gaussian line-source
integral (their Eq. 3) is
    C/q = int_{Y1}^{Y2} dYs / (pi U sy(xr) sz(xr)) * exp(-yr^2 / (2 sy(xr)^2)),   xr = Xr cos th - (Yr - Ys) sin th,  yr = (Yr - Ys) cos th + Xr sin th   (their Eq. 1; the OCR drops the minus signs).
EXACT (numerical, the paper's reference), HV (their Eq. 10-11: sz at Xr/cos th, sy at the end-point distances, erf limits, downwind-segment
rule) and LE (Calder-Esplin, Eq. 5: both sigmas at Xr/cos th; prefactor q/(sqrt(2 pi) U cos th sz)). Briggs (1973) urban curves by Pasquill class.
Only xr > 0 contributes. Assumptions (TeX panel v7.100bt): Gaussian crosswind; steady wind within the hour; ground-level release; no removal
over 1-6 km; Briggs urban sigmas. Validity (paper Figs. 3, 5): HV < 1 % error to 60 deg; receptors here sit at Xr/L >= 1, outside the tested
0.01-1 L, so the hourly weight uses EXACT on segments <= 250 m and reports HV beside it.
v0.1.1: numpy 2 (trapezoid), receptor file = met/receptor_polygon_geometry_v1.csv (polygon, centroid_lat, centroid_lon; polygon name mapped to
og/hh/wv/ws by substring), vectorised hour loop over unique (wind direction 1 deg, speed 0.5 m/s, class) cells.
Usage:  python hh_linesource_weight.py --selftest
        python hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met/route_lines_by_station_v2.jsonl --receptors met/receptor_polygon_geometry_v1.csv --wdcol drct --wscol ws_ms --classcol pg_class
Writes met/hh_linesource_weight_hourly_v1.csv (receptor, station, hour, w_exact, w_hv, w_le, arrived) and a summary to stdout."""
import sys, os, json, argparse, numpy as np, pandas as pd
from math import erf
try: from scipy.special import erf as verf
except Exception: verf = np.vectorize(erf)
trap = getattr(np, "trapezoid", None) or getattr(np, "trapz")
BRIGGS = {"AB": (lambda x: 0.32 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.24 * x * np.sqrt(1 + 0.001 * x)),
          "C":  (lambda x: 0.22 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.20 * x),
          "D":  (lambda x: 0.16 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.14 * x / np.sqrt(1 + 0.0003 * x)),
          "EF": (lambda x: 0.11 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.08 * x / np.sqrt(1 + 0.0015 * x))}
CLASS = {1: "AB", 2: "AB", 3: "C", 4: "D", 5: "EF", 6: "EF"}
NAMES = {"og": ("ogeechee", "og"), "hh": ("hudson", "hh"), "wv": ("woodville", "wv"), "ws": ("west savannah", "west_savannah", "ws")}
def exact(Xr, Yr, Y1, Y2, th, U, cls="D", n=2000):
    sy, sz = BRIGGS[cls]; Ys = np.linspace(Y1, Y2, n); dY = (Y2 - Y1) / (n - 1)
    xr = Xr * np.cos(th) - (Yr - Ys) * np.sin(th); yr = (Yr - Ys) * np.cos(th) + Xr * np.sin(th)
    ok = xr > 1.0; c = np.zeros(n); c[ok] = np.exp(-yr[ok] ** 2 / (2 * sy(xr[ok]) ** 2)) / (np.pi * U * sy(xr[ok]) * sz(xr[ok]))
    return float(trap(c, dx=dY))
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
    """seg: ((lon,lat),(lon,lat)); rec: (lon,lat). Returns Xr (m, receptor side), Yr, Y1=0, Y2=L and the bearing (deg) of the road normal that points at the receptor."""
    R = 6371000.0; lat0 = np.radians((seg[0][1] + seg[1][1]) / 2)
    xy = lambda p: np.array([np.radians(p[0]) * R * np.cos(lat0), np.radians(p[1]) * R])
    a, b, r = xy(seg[0]), xy(seg[1]), xy(rec); d = b - a; L = np.linalg.norm(d); e = d / L; nrm = np.array([e[1], -e[0]])
    Xr = float(np.dot(r - a, nrm)); Yr = float(np.dot(r - a, e))
    if Xr < 0: Xr, nrm = -Xr, -nrm
    return Xr, Yr, 0.0, float(L), (np.degrees(np.arctan2(nrm[0], nrm[1])) + 360) % 360
def split(coords, maxlen=250.0):
    R = 6371000.0; out = []
    for p, q in zip(coords, coords[1:]):
        lat0 = np.radians((p[1] + q[1]) / 2); dx = np.radians(q[0] - p[0]) * R * np.cos(lat0); dy = np.radians(q[1] - p[1]) * R; L = np.hypot(dx, dy)
        k = max(1, int(np.ceil(L / maxlen)))
        for i in range(k): out.append(((p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k), (p[0] + (q[0] - p[0]) * (i + 1) / k, p[1] + (q[1] - p[1]) * (i + 1) / k)))
    return out
def weights_for_hour(segs, rec, wd_from_deg, U, cls):
    """Sum over segments of C/q (unit emission per metre); wind FROM wd (met convention); theta from the road normal that points at the receptor; a segment contributes only if |theta| < 89 deg."""
    tot = dict(exact=0.0, hv=0.0, le=0.0); arrived = False; wind_to = (wd_from_deg + 180) % 360
    for seg in segs:
        Xr, Yr, Y1, Y2, bn = road_frame(seg, rec); th = np.radians(((wind_to - bn) + 180) % 360 - 180)
        if abs(th) >= np.radians(89.0): continue
        arrived = True; tot["exact"] += exact(Xr, Yr, Y1, Y2, th, U, cls, n=120); h = hv(Xr, Yr, Y1, Y2, th, U, cls); l = le(Xr, Yr, Y1, Y2, th, U, cls)
        tot["hv"] += 0.0 if np.isnan(h) else h; tot["le"] += 0.0 if np.isnan(l) else l
    return tot, arrived
def load_receptors(path):
    g = pd.read_csv(path); cols = {c.lower(): c for c in g.columns}
    lon = cols.get("lon") or cols.get("centroid_lon") or cols.get("longitude"); lat = cols.get("lat") or cols.get("centroid_lat") or cols.get("latitude")
    name = cols.get("site") or cols.get("polygon") or cols.get("name")
    if not (lon and lat and name): sys.exit("receptor file needs name/polygon/site + lon/centroid_lon + lat/centroid_lat; has: " + ", ".join(g.columns))
    rec = {}
    for r in g.itertuples():
        nm = str(getattr(r, name)).lower(); key = next((k for k, pats in NAMES.items() if any(p in nm for p in pats)), None)
        if key and key not in rec: rec[key] = (float(getattr(r, lon)), float(getattr(r, lat)))
    if not rec: sys.exit("no polygon name matched og/hh/wv/ws; names: " + "; ".join(map(str, g[name])))
    return rec
def main(a):
    h = pd.read_csv(a.hourly, low_memory=False); roads = [json.loads(l) for l in open(a.roads, encoding="utf-8") if l.strip()]; rec = load_receptors(a.receptors)
    tcol = next((c for c in ("hour_utc", "hour", "time", "ts", "datetime") if c in h.columns), None)
    wd = pd.to_numeric(h[a.wdcol], errors="coerce"); U = pd.to_numeric(h[a.wscol], errors="coerce"); pg = pd.to_numeric(h[a.classcol], errors="coerce") if a.classcol in h else pd.Series(4, index=h.index)
    ok = wd.notna() & U.notna() & (U >= 0.5); cell = pd.DataFrame(dict(wd=np.round(wd[ok]).astype(int) % 360, u=np.round(U[ok] * 2) / 2, cls=pg[ok].fillna(4).astype(int).map(CLASS).fillna("D")))
    uniq = cell.drop_duplicates().reset_index(drop=True); print("hours", int(ok.sum()), "unique wind cells", len(uniq), flush=True); out = []
    for st in roads:
        segs = split([tuple(c) for c in st["coords"]], a.maxlen); sid = str(st.get("station"))
        for s, rc in rec.items():
            W = {}
            for r in uniq.itertuples(): tot, arr = weights_for_hour(segs, rc, float(r.wd), float(r.u), r.cls); W[(r.wd, r.u, r.cls)] = (tot["exact"], tot["hv"], tot["le"], arr)
            vals = np.array([W[(w_, u_, c_)] for w_, u_, c_ in zip(cell.wd, cell.u, cell.cls)], dtype=object)
            d = pd.DataFrame(dict(receptor=s, station=sid, hour=(h.loc[ok, tcol].values if tcol else h.index[ok]), w_exact=[v[0] for v in vals], w_hv=[v[1] for v in vals], w_le=[v[2] for v in vals], arrived=[v[3] for v in vals])); out.append(d)
            print(" ", sid, s, "segments", len(segs), "arrived share %.3f" % d.arrived.mean(), flush=True)
    W = pd.concat(out, ignore_index=True); os.makedirs("met", exist_ok=True); W.to_csv("met/hh_linesource_weight_hourly_v1.csv", index=False)
    g = W.groupby(["receptor", "station"]); S = pd.DataFrame(dict(hours=g.size(), arrived_share=g.arrived.mean(), w_exact_mean=g.w_exact.mean(), w_hv_over_exact=g.w_hv.sum() / g.w_exact.sum().clip(lower=1e-12), w_le_over_exact=g.w_le.sum() / g.w_exact.sum().clip(lower=1e-12)))
    S.round(4).to_csv("met/hh_linesource_weight_summary_v1.csv"); print(S.round(4).to_string())
def selftest():
    L = 1000.0; U = 3.0; E = lambda *a: exact(*a, n=20000)
    c0 = E(10.0, 500.0, 0.0, L, 0.0, U, "D"); c45 = E(10.0, 500.0, 0.0, L, np.radians(45), U, "D")
    assert abs(c45 / c0 - 1) < 0.08, (c0, c45)
    worst = max(abs(hv(Xr, 500.0, 0.0, L, np.radians(th), U, "D") / E(Xr, 500.0, 0.0, L, np.radians(th), U, "D") - 1) for Xr in (100.0, 500.0) for th in (-60, -30, 0, 30, 60))
    assert worst < 0.01, worst
    e, h, l = (f(500.0, 500.0, 0.0, L, np.radians(60), U, "D") for f in (E, hv, le)); assert abs(h / e - 1) < 0.01 < abs(l / e - 1), (e, h, l)
    e2, l2 = E(500.0, 0.0, 0.0, L, np.radians(-30), U, "D"), le(500.0, 0.0, 0.0, L, np.radians(-30), U, "D"); assert l2 / max(e2, 1e-30) > 10, (e2, l2)
    segs = split([(-81.17, 32.08), (-81.16, 32.08)], 250.0); rec = (-81.165, 32.09)
    tot, arr = weights_for_hour(segs, rec, 180.0, U, "D"); tot2, arr2 = weights_for_hour(segs, rec, 0.0, U, "D")
    assert arr and tot["exact"] > 0 and not arr2 and tot2["exact"] == 0, (tot, arr, tot2, arr2)
    print("selftest ok: Calder ratio C(45)/C(0) = %.3f; HV worst error %.4f for |theta|<=60; at (0.5L, mid, 60 deg) HV err %.3f vs LE err %.2f; LE/exact = %.0f where the segment is downwind; %d segments; arrival logic ok" % (c45 / c0, worst, abs(h / e - 1), abs(l / e - 1), l2 / max(e2, 1e-30), len(segs)))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--hourly"); ap.add_argument("--roads", default="met/route_lines_by_station_v2.jsonl")
    ap.add_argument("--receptors", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--classcol", default="pg_class"); ap.add_argument("--maxlen", type=float, default=250.0)
    a = ap.parse_args(); selftest() if a.selftest or not a.hourly else main(a)
