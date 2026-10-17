#!/usr/bin/env python
r"""hh_l1_gate.py v0.1 (2026-10-17, CEAR v1.0.29) -- assumption gate for the L1 joint model, run BEFORE any MCMC (rules before runs).
Every row: assumption -> statistic -> threshold -> action if violated. Thresholds fixed here, before the real data are seen.
 G1 geometry      three receptor centroids found                                    else: stop (no distance matrix)
 G2 weights       each receptor code (wv, hh, og) present in the weight file          else: stop (receptor silently dropped)
 G3 sample        >= 100 receptor-days per receptor after joins                       else: stop
 G4 collinearity  VIF(H, L) = 1 / (1 - r^2) < 10 per receptor (daily volumes)          else: report one-class fits only (rule R11)
 G5 marginal      |skew(e_s)| <= 1 (Gaussian GP likelihood on standardised excess)    else: FLAG; posterior read beside the class regression
 G6 full symmetry max over pairs |r(e_s,d , e_s',d+1) - r(e_s,d+1 , e_s',d)| <= 0.10   else: FLAG; the Gneiting family is fully symmetric
                  (Gneiting 2002, eq. 5: violated under prevailing winds)              (b absorbs advection; b reported as a range)
 G7 stationarity  |mean(e_s | first half) - mean(e_s | second half)| <= 0.5 sd(e_s)  else: FLAG; add a year term before the run
Usage: python hh_l1_gate.py --daily met/weekend_daily_no2_v1.csv [--weights met/hh_linesource_weight_hourly_v2.csv]
                            [--drakewell DIR] [--geom met/receptor_polygon_geometry_v1.csv] --tag no2   |  --selftest
Writes met/l1_gate_<tag>_v1.csv; last line 'GATE PASS' or 'GATE STOP' (G1-G3) with FLAGS listed."""
import argparse, glob, os, sys
import numpy as np, pandas as pd
from scipy import stats
REC = ("woodville", "hudson", "ogeecheeton"); CODE = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
def geom_ok(path):
    for g in (path, "met/receptor_polygon_geometry_v1.csv", "met/polygon_geometry_v1.csv"):
        if g and os.path.exists(g):
            G = pd.read_csv(g); n = G.polygon.astype(str).str.lower()
            return {s: bool(n.str.contains(s[:6]).any()) for s in REC}, g
    return {s: False for s in REC}, None
def weight_codes(path):
    if not path or not os.path.exists(path): return None
    r = pd.read_csv(path, usecols=["receptor"]).receptor.astype(str).str.lower().unique()
    return {s: (s in r or CODE[s] in r) for s in REC}
def volumes(folder, stations):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder or "", "0000*.csv"))):
        st = os.path.basename(f)[6:12]
        if st not in stations: continue
        d = pd.read_csv(f)
        if "Statistic" not in d.columns or "F8" not in d.columns: continue
        d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["d"] = pd.to_datetime(d.Statistic)
        num = lambda c: d[c].apply(pd.to_numeric, errors="coerce").sum(axis=1)
        d["H"] = num([f"F{i}" for i in range(8, 14)]); d["L"] = num([f"F{i}" for i in range(1, 4)]); rows.append(d.groupby("d")[["H", "L"]].sum())
    return pd.concat(rows).groupby(level=0).sum() if rows else None
def gate(D, geo, wc, V):
    R = []
    def add(g, a, stat, thr, ok, act):
        R.append(dict(gate=g, assumption=a, statistic=stat, threshold=thr, verdict="PASS" if ok else ("STOP" if g in ("G1", "G2", "G3") else "FLAG"), action="" if ok else act))
    add("G1", "receptor centroids", sum(geo.values()), "3", all(geo.values()), "stop: fix --geom")
    if wc is not None: add("G2", "weight codes wv,hh,og", sum(wc.values()), "3", all(wc.values()), "stop: receptor would be dropped")
    for s in REC:
        e = D.get(f"e_{s}"); n = int(e.notna().sum()) if e is not None else 0
        add("G3", f"receptor-days {s}", n, ">=100", n >= 100, "stop")
        if n < 30: continue
        sk = float(stats.skew(e.dropna())); add("G5", f"skew e_{s}", round(sk, 3), "|.|<=1", abs(sk) <= 1, "flag: read beside class regression")
        h = e.dropna(); half = len(h) // 2; dm = abs(h.iloc[:half].mean() - h.iloc[half:].mean()) / h.std()
        add("G7", f"half-mean shift {s} (sd units)", round(float(dm), 3), "<=0.5", dm <= 0.5, "flag: add year term")
        if V is not None:
            J = V.reindex(e.dropna().index).dropna()
            if len(J) > 30:
                r = J.H.corr(J.L); vif = 1 / (1 - r ** 2); add("G4", f"VIF(H,L) {s}", round(float(vif), 2), "<10", vif < 10, "one-class fits only")
    asym = []
    for i, a in enumerate(REC):
        for b in REC[i + 1:]:
            x, y = D.get(f"e_{a}"), D.get(f"e_{b}")
            if x is None or y is None: continue
            fwd = x.corr(y.shift(-1)); rev = x.shift(-1).corr(y); asym.append((f"{CODE[a]}-{CODE[b]}", abs(fwd - rev)))
    if asym:
        p, m = max(asym, key=lambda z: z[1]); add("G6", f"daily lead-lag asymmetry (max pair {p})", round(float(m), 3), "<=0.10", m <= 0.10, "flag: b reported as a range")
    return pd.DataFrame(R)
def selftest():
    rng = np.random.default_rng(5); idx = pd.date_range("2024-01-01", periods=400); D = pd.DataFrame(index=idx)
    z = rng.normal(size=401)
    D["e_woodville"] = z[1:] + rng.normal(0, .3, 400); D["e_hudson"] = z[1:] + rng.normal(0, .3, 400); D["e_ogeecheeton"] = z[:-1] + rng.normal(0, .3, 400)
    V = pd.DataFrame({"H": rng.normal(3000, 300, 400), "L": rng.normal(20000, 900, 400)}, index=idx)
    T = gate(D, {s: True for s in REC}, {"woodville": True, "hudson": True, "ogeecheeton": False}, V)
    assert (T[T.gate == "G2"].verdict == "STOP").all(), T
    assert (T[T.gate == "G6"].verdict == "FLAG").all(), T
    assert (T[T.gate == "G4"].verdict == "PASS").all() and (T[T.gate == "G5"].verdict == "PASS").all(), T
    D2 = D.copy(); D2["e_ogeecheeton"] = z[1:] + rng.normal(0, .3, 400); T2 = gate(D2, {s: True for s in REC}, {s: True for s in REC}, V)
    assert (T2.verdict == "PASS").all(), T2
    print("selftest ok: missing weight code -> STOP; planted one-day lead -> G6 FLAG (%.2f); symmetric fixture passes all %d gates" % (T[T.gate == "G6"].statistic.iloc[0], len(T2)))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--daily"); ap.add_argument("--weights"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649")
    ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--tag", default="no2"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.daily: selftest(); sys.exit()
    D = pd.read_csv(a.daily, index_col=0, parse_dates=True); geo, g = geom_ok(a.geom); print("geometry file:", g)
    T = gate(D, geo, weight_codes(a.weights), volumes(a.drakewell, set(a.stations.split(","))) if a.drakewell else None)
    os.makedirs("met", exist_ok=True); T.to_csv(f"met/l1_gate_{a.tag}_v1.csv", index=False); pd.set_option("display.width", 200); print(T.to_string(index=False))
    stop = (T.verdict == "STOP").any(); fl = T[T.verdict == "FLAG"].gate.tolist()
    print(("GATE STOP" if stop else "GATE PASS") + (" ; FLAGS " + ",".join(fl) if fl else ""))
