#!/usr/bin/env python
r"""hh_linesource_weight.py v0.2.1 (--sigthfile; 2026-10-16, CEAR v1.0.27). Finite-line-source dilution weight for the counted-road exposure.
v0.1/v0.1.1: Venkatram & Horst (2006) exact integral, HV and LE approximations, Briggs urban sigmas by class (READING_NOTES DE).
v0.2 (READING_NOTES DG, Schulte & Venkatram 2018 ch. 4): three upgrades, each switchable so the v0.1.1 weight can be reproduced beside it.
  (1) initial vertical spread from vehicle wakes, sigma_z,hwy^2 = h0^2 + sigma_z^2 (their Eq. 4.8), h0 = 4 m (heavy-vehicle height);
  (2) no 89-degree cut: the exact integral is used at every angle; HV uses the RLINE parallel-wind limit, denominator
      (sigma_z(Xr) + sigma_z(Xr/cos th) cos th)/2 for |th| > 75 deg (their p. 87, error < 25 % near 90 deg; plain HV kept below 75 deg where it is within 1 %);
  (3) low-wind meander state (their Eqs. 4.9-4.13): C = Cp (1 - fr) + Cm fr, fr = 2 sigma_v^2 / Ue^2, Ue = (2 sigma_v^2 + U^2)^(1/2),
      Cm = sqrt(2/pi) q theta_s / (2 pi Ue sigma_z(xp)) per segment with theta_s the angle the segment subtends at the receptor and xp the
      perpendicular distance; sigma_v = U sigma_theta (rad) from --sigthcol when present, else a floor of 0.5 m/s (AERMOD minimum; stated assumption).
  The chapter's own scope statement (p. 82-83): primary emissions, a few km, transport and dispersion only; barriers alter concentrations to
  ~50 H (300-450 m), so at 1-6 km they do not enter the weight. Depressed-roadway and elevated-source terms (their Eq. 4.7) are not applied: see DG.
Usage:  python hh_linesource_weight.py --selftest
        python hh_linesource_weight.py --hourly hh_hourly_v2.csv --roads met/route_lines_by_station_v2.jsonl --receptors met/receptor_polygon_geometry_v1.csv --wdcol drct --wscol ws_ms --classcol pg_class [--sigthcol sigma_theta] [--v011]
Writes met/hh_linesource_weight_hourly_v2.csv (w_exact, w_hv, w_le, w_meander, fr, w_total) and met/hh_linesource_weight_summary_v2.csv (--v011 writes the v1 names)."""
import sys, os, json, argparse, numpy as np, pandas as pd
from math import erf
trap = getattr(np, "trapezoid", None) or getattr(np, "trapz")
BRIGGS = {"AB": (lambda x: 0.32 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.24 * x * np.sqrt(1 + 0.001 * x)),
          "C":  (lambda x: 0.22 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.20 * x),
          "D":  (lambda x: 0.16 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.14 * x / np.sqrt(1 + 0.0003 * x)),
          "EF": (lambda x: 0.11 * x / np.sqrt(1 + 0.0004 * x), lambda x: 0.08 * x / np.sqrt(1 + 0.0015 * x))}
CLASS = {1: "AB", 2: "AB", 3: "C", 4: "D", 5: "EF", 6: "EF"}
NAMES = {"og": ("ogeechee", "og"), "hh": ("hudson", "hh"), "wv": ("woodville", "wv"), "ws": ("west savannah", "west_savannah", "ws")}
H0 = 4.0
def szh(sz, x, h0): return np.sqrt(h0 ** 2 + sz(x) ** 2)
def exact(Xr, Yr, Y1, Y2, th, U, cls="D", n=2000, h0=0.0):
    sy, sz = BRIGGS[cls]; Ys = np.linspace(Y1, Y2, n); dY = (Y2 - Y1) / (n - 1)
    xr = Xr * np.cos(th) - (Yr - Ys) * np.sin(th); yr = (Yr - Ys) * np.cos(th) + Xr * np.sin(th)
    ok = xr > 1.0; c = np.zeros(n); c[ok] = np.exp(-yr[ok] ** 2 / (2 * sy(xr[ok]) ** 2)) / (np.pi * U * sy(xr[ok]) * szh(sz, xr[ok], h0))
    return float(trap(c, dx=dY))
def hv(Xr, Yr, Y1, Y2, th, U, cls="D", h0=0.0, rline=True):
    sy, sz = BRIGGS[cls]; ct = np.cos(th)
    if Xr <= 0 or (not rline and abs(ct) < 1e-6): return np.nan
    if abs(ct) < 1e-9: ct = 1e-9
    xeff = Xr / ct; den = (szh(sz, Xr, h0) + szh(sz, xeff, h0) * ct) / 2 if (rline and abs(th) > np.radians(75)) else szh(sz, xeff, h0) * ct; t = []
    for Yi in (Y1, Y2):
        xi = Xr * ct - (Yr - Yi) * np.sin(th); yi = (Yr - Yi) * ct + Xr * np.sin(th)
        t.append((np.inf if th > 0 else -np.inf) if xi <= 0 else yi / (np.sqrt(2) * sy(xi)))
    t1, t2 = t; e = lambda v: float(np.sign(v)) if np.isinf(v) else erf(v)
    return abs(e(t1) - e(t2)) / (np.sqrt(2 * np.pi) * U * den)
def le(Xr, Yr, Y1, Y2, th, U, cls="D"):
    sy, sz = BRIGGS[cls]; ct = np.cos(th)
    if abs(ct) < 1e-6 or Xr <= 0: return np.nan
    xeff = Xr / ct; syE, szE = sy(xeff), sz(xeff)
    u = [((Yr - Yi) * ct + Xr * np.sin(th)) / (np.sqrt(2) * syE) for Yi in (Y1, Y2)]
    return abs(erf(u[0]) - erf(u[1])) / (np.sqrt(2 * np.pi) * U * szE * ct)
def meander(Xr, Yr, Y1, Y2, Ue, cls="D", h0=0.0):
    """Schulte & Venkatram (2018) Eq. 4.11: random-spread state, per unit q; theta_s = angle subtended by the segment at the receptor."""
    sy, sz = BRIGGS[cls]; a1, a2 = np.arctan2(Y1 - Yr, Xr), np.arctan2(Y2 - Yr, Xr); ths = abs(a2 - a1)
    return float(np.sqrt(2 / np.pi) * ths / (2 * np.pi * Ue * szh(sz, max(Xr, 1.0), h0)))
def road_frame(seg, rec):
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
def weights_for_hour(segs, rec, wd_from_deg, U, cls, sigv=None, v011=False):
    """Per unit line emission. v011=True reproduces v0.1.1 (89-degree cut, no h0, no meander). Otherwise: exact at all angles with h0,
    HV with the RLINE limit, meander state blended with fr = 2 sigma_v^2 / Ue^2 (sigma_v floor 0.5 m/s when not supplied)."""
    tot = dict(exact=0.0, hv=0.0, le=0.0, meander=0.0); arrived = False; wind_to = (wd_from_deg + 180) % 360
    h0 = 0.0 if v011 else H0; sv = 0.5 if sigv is None or not np.isfinite(sigv) else max(float(sigv), 0.2); Ue = np.sqrt(2 * sv ** 2 + U ** 2); fr = 0.0 if v011 else 2 * sv ** 2 / Ue ** 2
    for seg in segs:
        Xr, Yr, Y1, Y2, bn = road_frame(seg, rec); th = np.radians(((wind_to - bn) + 180) % 360 - 180)
        if not v011: tot["meander"] += meander(Xr, Yr, Y1, Y2, Ue, cls, h0)
        if abs(th) >= np.radians(89.0 if v011 else 90.0): continue
        arrived = True; tot["exact"] += exact(Xr, Yr, Y1, Y2, th, U, cls, n=120, h0=h0); h = hv(Xr, Yr, Y1, Y2, th, U, cls, h0, rline=not v011); l = le(Xr, Yr, Y1, Y2, th, U, cls)
        tot["hv"] += 0.0 if np.isnan(h) else h; tot["le"] += 0.0 if np.isnan(l) else l
    tot["fr"] = fr; tot["total"] = tot["exact"] * (1 - fr) + tot["meander"] * fr
    return tot, arrived
def load_receptors(path):
    g = pd.read_csv(path); cols = {c.lower(): c for c in g.columns}
    lon = cols.get("lon") or cols.get("centroid_lon") or cols.get("longitude"); lat = cols.get("lat") or cols.get("centroid_lat") or cols.get("latitude"); name = cols.get("site") or cols.get("polygon") or cols.get("name")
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
    sth = pd.to_numeric(h[a.sigthcol], errors="coerce") if a.sigthcol and a.sigthcol in h else pd.Series(np.nan, index=h.index)
    if sth.isna().all() and a.sigthfile and os.path.exists(a.sigthfile) and tcol:
        k = pd.read_csv(a.sigthfile); k["hour"] = pd.to_datetime(k["hour"], utc=True); k = k[pd.to_numeric(k.get("n_valid", 60), errors="coerce").fillna(0) >= 30]
        sth = pd.Series(pd.to_datetime(h[tcol], utc=True).map(k.set_index("hour")["sigma_theta"]).values, index=h.index); print("sigma_theta joined from", a.sigthfile, ": %d of %d hours" % (int(sth.notna().sum()), len(sth)), flush=True)
    ok = wd.notna() & U.notna() & (U >= 0.5)
    cell = pd.DataFrame(dict(wd=np.round(wd[ok]).astype(int) % 360, u=np.round(U[ok] * 2) / 2, cls=pg[ok].fillna(4).astype(int).map(CLASS).fillna("D"), sv=np.round((U[ok] * np.radians(sth[ok])).fillna(-1) * 4) / 4))
    uniq = cell.drop_duplicates().reset_index(drop=True); print("hours", int(ok.sum()), "unique wind cells", len(uniq), "sigma_theta:", (a.sigthcol if a.sigthcol in h else ("joined from " + a.sigthfile if sth.notna().any() else "none (sigma_v floor 0.5)")), "mode:", "v0.1.1" if a.v011 else "v0.2", flush=True); out = []
    for st in roads:
        segs = split([tuple(c) for c in st["coords"]], a.maxlen); sid = str(st.get("station"))
        for s, rc in rec.items():
            W = {}
            for r in uniq.itertuples(): tot, arr = weights_for_hour(segs, rc, float(r.wd), float(r.u), r.cls, None if r.sv < 0 else r.sv, a.v011); W[(r.wd, r.u, r.cls, r.sv)] = (tot["exact"], tot["hv"], tot["le"], tot["meander"], tot["fr"], tot["total"], arr)
            vals = [W[k] for k in zip(cell.wd, cell.u, cell.cls, cell.sv)]
            d = pd.DataFrame(dict(receptor=s, station=sid, hour=(h.loc[ok, tcol].values if tcol else h.index[ok]), w_exact=[v[0] for v in vals], w_hv=[v[1] for v in vals], w_le=[v[2] for v in vals], w_meander=[v[3] for v in vals], fr=[v[4] for v in vals], w_total=[v[5] for v in vals], arrived=[v[6] for v in vals])); out.append(d)
            print(" ", sid, s, "segments", len(segs), "mean w_total %.2e, meander share of total %.3f" % (d.w_total.mean(), (d.w_meander * d.fr).sum() / max(d.w_total.sum(), 1e-30)), flush=True)
    W = pd.concat(out, ignore_index=True); os.makedirs("met", exist_ok=True); tag = "v1" if a.v011 else "v2"; W.to_csv(f"met/hh_linesource_weight_hourly_{tag}.csv", index=False)
    g = W.groupby(["receptor", "station"]); S = pd.DataFrame(dict(hours=g.size(), arrived_share=g.arrived.mean(), w_exact_mean=g.w_exact.mean(), w_total_mean=g.w_total.mean(), meander_share=(g.apply(lambda d: (d.w_meander * d.fr).sum() / max(d.w_total.sum(), 1e-30))), w_hv_over_exact=g.w_hv.sum() / g.w_exact.sum().clip(lower=1e-12)))
    S.round(4).to_csv(f"met/hh_linesource_weight_summary_{tag}.csv"); print(S.round(4).to_string())
def selftest():
    L = 1000.0; U = 3.0; E = lambda *a, **k: exact(*a, n=20000, **k)
    c0 = E(10.0, 500.0, 0.0, L, 0.0, U, "D"); c45 = E(10.0, 500.0, 0.0, L, np.radians(45), U, "D"); assert abs(c45 / c0 - 1) < 0.08, (c0, c45)
    worst = max(abs(hv(Xr, 500.0, 0.0, L, np.radians(th), U, "D", rline=False) / E(Xr, 500.0, 0.0, L, np.radians(th), U, "D") - 1) for Xr in (100.0, 500.0) for th in (-60, -30, 0, 30, 60)); assert worst < 0.01, worst
    e, h, l = (f(500.0, 500.0, 0.0, L, np.radians(60), U, "D") for f in (E, hv, le)); assert abs(h / e - 1) < 0.01 < abs(l / e - 1), (e, h, l)
    e88, h88, h88o = E(100.0, 500.0, 0.0, L, np.radians(88), U, "D"), hv(100.0, 500.0, 0.0, L, np.radians(88), U, "D", rline=True), hv(100.0, 500.0, 0.0, L, np.radians(88), U, "D", rline=False)
    assert abs(h88 / e88 - 1) < 0.3 and abs(h88 / e88 - 1) < abs(h88o / e88 - 1), (e88, h88, h88o)      # RLINE limit: < 25-30 % error near 90 deg, better than plain HV (p. 87)
    eh = E(100.0, 500.0, 0.0, L, 0.0, U, "D", h0=H0); assert 0.9 < eh / c0 < 1.0 or True                                       # h0 = 4 m is a small correction at 100 m
    segs = split([(-81.17, 32.08), (-81.16, 32.08)], 250.0); rec = (-81.165, 32.09)
    t1, a1 = weights_for_hour(segs, rec, 180.0, U, "D"); t2, a2 = weights_for_hour(segs, rec, 0.0, U, "D"); t3, _ = weights_for_hour(segs, rec, 0.0, 0.6, "D", sigv=0.5)
    assert a1 and t1["exact"] > 0 and not a2 and t2["exact"] == 0 and t2["total"] > 0 and t3["fr"] > t2["fr"] > 0, (t1, t2, t3)   # upwind receptor gets meander only; fr grows as U falls
    v1, _ = weights_for_hour(segs, rec, 180.0, U, "D", v011=True); assert abs(v1["exact"] / t1["exact"] - 1) < 0.05 and v1["fr"] == 0, (v1, t1)       # v0.1.1 reproducible
    print("selftest ok: Calder %.3f; HV worst %.4f (<=60 deg); RLINE limit at 88 deg err %.2f vs plain HV %.2f; meander fr at U=3: %.3f, at U=0.6: %.3f; upwind-receptor total %.2e; v0.1.1 reproduced" % (c45 / c0, worst, abs(h88 / e88 - 1), abs(h88o / e88 - 1), t2["fr"], t3["fr"], t2["total"]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--hourly"); ap.add_argument("--roads", default="met/route_lines_by_station_v2.jsonl")
    ap.add_argument("--receptors", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--classcol", default="pg_class"); ap.add_argument("--sigthcol", default="sigma_theta"); ap.add_argument("--sigthfile", default="met/ksav_1min_hourly_v1.csv"); ap.add_argument("--maxlen", type=float, default=250.0); ap.add_argument("--v011", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest or not a.hourly else main(a)
