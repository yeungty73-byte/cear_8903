#!/usr/bin/env python
"""hh_bridge_neutral_log.py v0.1 (2026-10-15, CEAR v1.0.24) -- the remedy for the assumption-register row `neutral-slice linearity in X'.
hh_bridge_neutral v0.1.2's decile check found the receptor response concave in X at og, hh and wv (lower-five-decile slopes 35-186, upper-five
2-3), which is the y ~ log10 X relation tab:bridge found on all hours (met/hh_bridge_decile_v1.csv: decile-mean R^2 on log10 X 0.9 at og
against 0.5 linear). A linear slope on a concave relation is a scale-dependent summary, so the neutral-slice verdict is re-run on the scale
on which the relation is linear: x = log10(X + x0), x0 = the median X of the lowest decile (1e-4 by default), the same tercile-ratio rule, and
the same decile check applied on the log scale (pre-registered pass: lower-five / upper-five decile slopes within a factor of 2 of each other).
Imports hh_bridge_neutral for the slice construction (analyse) and hh_bridge_stability for the kernel, exactly as hh_bridge_neutral.main does.
Outputs: met/hh_bridge_neutral_log_v1.csv, met/hh_bridge_neutral_log_summary_v1.csv.
Usage: python hh_bridge_neutral_log.py [--umin 5] [--z0 0.3] [--B 400] [--x0 1e-4]   python hh_bridge_neutral_log.py --selftest
"""
import os, sys, glob, argparse, numpy as np, pandas as pd
def build(a):
    import hh_bridge_neutral as N, hh_bridge_stability as Bst
    hourly = os.environ.get("HH_HOURLY", "hh_hourly_v2.csv")
    f516 = os.environ.get("HH_F516") or (sorted(glob.glob("open_data/000000510129*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510129*.csv")))[0]
    f649 = os.environ.get("HH_F649") or (sorted(glob.glob("open_data/000000510649*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510649*.csv")))[0]
    h = pd.read_csv(hourly, parse_dates=["hour_utc"]); h["ws_r"] = h.ws_ms.round(1); h["dr_r"] = ((h.drct / 10).round() * 10) % 360
    hl = h.hour_utc.dt.tz_convert("America/New_York").dt.tz_localize(None); h["H_i516"] = hl.map(Bst.hourly_heavy(f516)); h["H_louis"] = hl.map(Bst.hourly_heavy(f649))
    hd = Bst.kernel("tools/hh_dispersion.py"); z0k = a.z0 if a.z0 else Bst.Z0
    cells = h.dropna(subset=["ws_ms", "drct", "pg_class"])[["ws_r", "dr_r", "pg_class"]].drop_duplicates().values; keys = list(zip(h.ws_r, h.dr_r, h.pg_class))
    PHI = {(float(w), float(d), int(p)): {(sn, rn): hd.phi(sg, rc, max(float(w), 0.3), float(d), int(p), z0k, zs=1.0) for sn, sg in Bst.SEG.items() for rn, rc in Bst.REC.items()} for w, d, p in cells if int(p) == 4}
    look = lambda k, sn, rn: (PHI[(k[0], k[1], int(k[2]))][(sn, rn)] if k[2] == k[2] and (k[0], k[1], int(k[2])) in PHI else np.nan)
    xcols = {}
    for rn in Bst.REC:
        p1 = np.array([look(k, "i516", rn) for k in keys]); p2 = np.array([look(k, "louis", rn) for k in keys])
        X = 1e6 * (p1 * h.H_i516.values + p2 * h.H_louis.values) / 3600 / 1000; h[f"X_{rn}"] = X; h[f"LX_{rn}"] = np.log10(X + a.x0); xcols[rn] = f"LX_{rn}"
    return h, xcols, z0k, N, Bst
def decile_check(h, sites, exc, xcols, umin):
    rows = []
    neu = (h.pg_class == 4) & (h.ws_ms >= umin) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    for s in sites:
        d = h.loc[neu & h[exc[s]].notna() & h[xcols[s]].notna(), [xcols[s], exc[s]]]
        if len(d) < 100: continue
        d["dec"] = pd.qcut(d[xcols[s]], 10, labels=False, duplicates="drop"); g = d.groupby("dec").agg(x=(xcols[s], "median"), y=(exc[s], "mean"))
        lo = np.polyfit(g.x.values[:5], g.y.values[:5], 1)[0]; hi = np.polyfit(g.x.values[-5:], g.y.values[-5:], 1)[0]
        rows.append(dict(site=s, scale="log10", dec_slope_lo=round(lo, 3), dec_slope_hi=round(hi, 3), ratio=round(hi / lo, 2) if lo else np.nan, linear_on_log=bool(lo and 0.5 <= hi / lo <= 2.0)))
    return pd.DataFrame(rows)
def main(a):
    h, xcols, z0k, N, Bst = build(a)
    allc = pd.read_csv("met/hh_bridge_stability_slopes_v1.csv") if os.path.exists("met/hh_bridge_stability_slopes_v1.csv") else None
    T, S = N.analyse(h, list(Bst.SITES), Bst.EXC, xcols, a.umin, z0k, a.B, allc); D = decile_check(h, list(Bst.SITES), Bst.EXC, xcols, a.umin)
    S = S.merge(D, on="site", how="left"); S["scale"] = "log10(X + %g)" % a.x0; T["scale"] = "log10"
    os.makedirs("met", exist_ok=True); T.to_csv("met/hh_bridge_neutral_log_v1.csv", index=False); S.to_csv("met/hh_bridge_neutral_log_summary_v1.csv", index=False)
    print(f"neutral slice on log10(X + {a.x0}): Turner D, ws >= {a.umin}, z0 = {z0k}; slopes in ug/m3 per decade of X"); print(T.to_string(index=False)); print(S.to_string(index=False))
def selftest():
    rng = np.random.default_rng(5); n = 3000; X = rng.gamma(1.2, 0.01, n); y = 0.8 * np.log10(X + 1e-4) + rng.normal(0, 0.3, n)
    h = pd.DataFrame(dict(hour_utc=pd.date_range("2025-07-15", periods=n, freq="h", tz="UTC"), ws_ms=rng.uniform(5, 9, n), pg_class=4, smoke=False, calm=False, LX_og=np.log10(X + 1e-4), excess_ogeecheeton=y))
    D = decile_check(h, ["og"], {"og": "excess_ogeecheeton"}, {"og": "LX_og"}, 5.0); r = D.iloc[0]
    assert r.linear_on_log and 0.6 < r.dec_slope_lo < 1.0 and 0.6 < r.dec_slope_hi < 1.0, r.to_dict(); print("selftest ok:", r.to_dict())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--umin", type=float, default=5.0); ap.add_argument("--z0", type=float, default=0.0); ap.add_argument("--B", type=int, default=400); ap.add_argument("--x0", type=float, default=1e-4); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
