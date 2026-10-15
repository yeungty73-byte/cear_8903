#!/usr/bin/env python
"""hh_bridge_neutral.py v0.1.2 (decile linearity check on the neutral slice) (open_data/ lookup) (2026-10-15, CEAR v1.0.24) -- the neutral-hour-only refit of the counted-road bridge.
Why: tab:refit's within-class slope spread (three orders of magnitude) was attributed to the KSAV->Turner->Golder surface-layer bridge
(u_*, L) rather than to the traffic term. Stull p.718 gives u_* = k M(z_R)/ln(z_R/z_o) as exact only in neutral stability, and the p.750
worked example closes sigma_w = 1.25 u_* [1 - 0.5 z/h] (eq. 18.25c) from that u_* alone. So the neutral slice (Turner D, wind >= --umin)
is the one part of the record on which the kernel's surface-layer inputs are specified from KSAV and a roughness without a sonic: if the
receptor response to X_{s,t} is proportional across wind-speed terciles INSIDE that slice, the all-class spread is the bridge; if it still
spans decades there, the misfit is not u_*.
What it does: rebuilds X_{s,t} with tools/hh_dispersion.py v0.2 exactly as hh_bridge_stability.py does (its loader, geometry and
allocation are imported, not copied), restricts to smoke-free, non-calm, pg_class == 4 hours with ws >= umin, and per site reports
n, u_* and sigma_w (z0 = Z0 of the kernel; --z0 overrides) by wind-speed tercile, the OLS slope of excess on X per tercile, the
tercile slope ratio max/min, the pooled neutral slope with a day-block bootstrap interval (B = --B), and beside it the all-class tercile
ratio from met/hh_bridge_stability_slopes_v1.csv when present. Posterior reading: flat prior on the slope => the bootstrap interval is
read as a credible interval (the standing rule of tab:pool/tab:hac).
Outputs: met/hh_bridge_neutral_v1.csv (per site x tercile), met/hh_bridge_neutral_summary_v1.csv (per site).
Usage: python hh_bridge_neutral.py [--umin 5] [--z0 0.3] [--B 400]     python hh_bridge_neutral.py --selftest
"""
import os, sys, glob, math, argparse, numpy as np, pandas as pd
K = 0.4
def ustar(U, z0, zr=10.0): return K * np.asarray(U, float) / math.log(zr / z0)
def sigma_w(U, z0, z=2.0, h=1000.0): return 1.25 * ustar(U, z0) * (1 - 0.5 * z / h)
def block_boot(d, xcol, ycol, B, seed=0):
    rng = np.random.default_rng(seed); days = d.index.normalize() if isinstance(d.index, pd.DatetimeIndex) else pd.to_datetime(d["day"])
    g = {k: v for k, v in d.groupby(np.asarray(days))}; keys = list(g); out = []
    for _ in range(B):
        pick = rng.choice(len(keys), len(keys), replace=True); s = pd.concat([g[keys[i]] for i in pick])
        x = s[xcol].values; y = s[ycol].values
        if np.nanstd(x) > 0: out.append(np.polyfit(x, y, 1)[0])
    return np.percentile(out, [2.5, 97.5]) if out else (np.nan, np.nan)
def analyse(h, sites, exc, xcols, umin, z0, B, allclass=None):
    rows, summ = [], []
    neu = (h.pg_class == 4) & (h.ws_ms >= umin) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    for s in sites:
        d = h.loc[neu & h[exc[s]].notna() & h[xcols[s]].notna()].copy()
        if len(d) < 60: summ.append(dict(site=s, n=len(d), note="fewer than 60 neutral hours")); continue
        d["day"] = d.hour_utc.dt.floor("D") if "hour_utc" in d else pd.to_datetime(d.index).floor("D")
        d["tercile"] = pd.qcut(d.ws_ms, 3, labels=["low", "mid", "high"], duplicates="drop")
        slopes = {}
        for tc, g in d.groupby("tercile", observed=True):
            if len(g) < 20 or np.std(g[xcols[s]]) == 0: continue
            b = np.polyfit(g[xcols[s]], g[exc[s]], 1)[0]; slopes[tc] = b
            rows.append(dict(site=s, tercile=str(tc), n=len(g), ws_mean=round(g.ws_ms.mean(), 2), ustar=round(float(ustar(g.ws_ms.mean(), z0)), 3),
                             sigma_w=round(float(sigma_w(g.ws_ms.mean(), z0)), 3), X_median=round(float(np.median(g[xcols[s]])), 5),
                             ols_slope=round(b, 3), pearson_r=round(np.corrcoef(g[xcols[s]], g[exc[s]])[0, 1], 3), slope_x_Xmedian=round(b * np.median(g[xcols[s]]), 3)))
        pos = [abs(v) for v in slopes.values() if v == v and v != 0]
        ratio = (max(pos) / min(pos)) if len(pos) >= 2 else np.nan
        b_all = np.polyfit(d[xcols[s]], d[exc[s]], 1)[0]; lo, hi = block_boot(d.set_index("day", drop=False), xcols[s], exc[s], B)
        dq = d.assign(dec=pd.qcut(d[xcols[s]].rank(method="first"), 10, labels=False)).groupby("dec").agg(x=(xcols[s], "median"), y=(exc[s], "mean"))
        b_lo = np.polyfit(dq.x.iloc[:5], dq.y.iloc[:5], 1)[0] if dq.x.iloc[:5].std() > 0 else np.nan; b_hi = np.polyfit(dq.x.iloc[5:], dq.y.iloc[5:], 1)[0] if dq.x.iloc[5:].std() > 0 else np.nan
        lr = (b_hi / b_lo) if (b_lo == b_lo and b_lo != 0) else np.nan; lin = "linear" if (lr == lr and 0.5 <= lr <= 2) else ("concave" if (lr == lr and lr < 0.5) else ("convex" if lr == lr else "n/a"))
        print(f"  {s} neutral-slice deciles (X median -> mean excess): " + "; ".join(f"{x:.4f}->{y:+.2f}" for x, y in zip(dq.x, dq.y)) + f" | slope lower five {b_lo:.2f}, upper five {b_hi:.2f}, ratio {lr:.2f} -> {lin}")
        ac = np.nan
        if allclass is not None and len(allclass):
            a = allclass[(allclass.site == s) & (allclass.kernel == "v0.2")]; v = a.ols_slope.abs(); v = v[v > 0]
            ac = (v.max() / v.min()) if len(v) >= 2 else np.nan
        summ.append(dict(site=s, n=len(d), umin=umin, z0=z0, slope=round(b_all, 3), lo=round(lo, 3), hi=round(hi, 3), excl0=bool(lo > 0 or hi < 0), dec_slope_lo=round(b_lo, 3) if b_lo == b_lo else np.nan, dec_slope_hi=round(b_hi, 3) if b_hi == b_hi else np.nan, linearity=lin,
                         tercile_ratio=round(ratio, 2) if ratio == ratio else np.nan, allclass_ratio=round(ac, 1) if ac == ac else np.nan,
                         verdict=("bridge" if (ratio == ratio and ac == ac and ratio < 3 and ac > 10) else "not u_*" if (ratio == ratio and ratio >= 10) else "undecided")))
    return pd.DataFrame(rows), pd.DataFrame(summ)
def main(a):
    import hh_bridge_stability as Bst
    hourly = os.environ.get("HH_HOURLY", "hh_hourly_v2.csv")
    f516 = os.environ.get("HH_F516") or (sorted(glob.glob("open_data/000000510129*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510129*.csv")) + sorted(glob.glob("000000510129*.csv")))[0]
    f649 = os.environ.get("HH_F649") or (sorted(glob.glob("open_data/000000510649*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510649*.csv")) + sorted(glob.glob("000000510649*.csv")))[0]
    h = pd.read_csv(hourly, parse_dates=["hour_utc"]); h["ws_r"] = h.ws_ms.round(1); h["dr_r"] = ((h.drct / 10).round() * 10) % 360
    hl = h.hour_utc.dt.tz_convert("America/New_York").dt.tz_localize(None); h["H_i516"] = hl.map(Bst.hourly_heavy(f516)); h["H_louis"] = hl.map(Bst.hourly_heavy(f649))
    hd = Bst.kernel("tools/hh_dispersion.py"); z0k = a.z0 if a.z0 else Bst.Z0
    cells = h.dropna(subset=["ws_ms", "drct", "pg_class"])[["ws_r", "dr_r", "pg_class"]].drop_duplicates().values; keys = list(zip(h.ws_r, h.dr_r, h.pg_class))
    PHI = {(float(w), float(d), int(p)): {(sn, rn): hd.phi(sg, rc, max(float(w), 0.3), float(d), int(p), z0k, zs=1.0) for sn, sg in Bst.SEG.items() for rn, rc in Bst.REC.items()} for w, d, p in cells if int(p) == 4}
    look = lambda k, sn, rn: (PHI[(k[0], k[1], int(k[2]))][(sn, rn)] if k[2] == k[2] and (k[0], k[1], int(k[2])) in PHI else np.nan)
    xcols = {}
    for rn in Bst.REC:
        p1 = np.array([look(k, "i516", rn) for k in keys]); p2 = np.array([look(k, "louis", rn) for k in keys])
        h[f"X_{rn}"] = 1e6 * (p1 * h.H_i516.values + p2 * h.H_louis.values) / 3600 / 1000; xcols[rn] = f"X_{rn}"
    allc = pd.read_csv("met/hh_bridge_stability_slopes_v1.csv") if os.path.exists("met/hh_bridge_stability_slopes_v1.csv") else None
    T, S = analyse(h, list(Bst.SITES), Bst.EXC, xcols, a.umin, z0k, a.B, allc)
    os.makedirs("met", exist_ok=True); T.to_csv("met/hh_bridge_neutral_v1.csv", index=False); S.to_csv("met/hh_bridge_neutral_summary_v1.csv", index=False)
    print(f"neutral slice: Turner D, ws >= {a.umin} m/s, z0 = {z0k} m, kernel v0.2; smoke-free, non-calm"); print(T.to_string(index=False)); print(S.to_string(index=False))
def selftest():
    rng = np.random.default_rng(3); n = 4000; t = pd.date_range("2025-07-15", periods=n, freq="h", tz="UTC")
    ws = rng.uniform(1, 9, n); pg = rng.choice([2, 3, 4, 4, 4, 5], n); X = rng.gamma(2, 0.02, n)
    h = pd.DataFrame(dict(hour_utc=t, ws_ms=ws, pg_class=pg, smoke=False, calm=ws < 1.5, X_og=X, X_wv=X * 0.5))
    h["excess_ogeecheeton"] = 0.4 * X + rng.normal(0, 0.01, n); h["excess_woodville"] = np.where(ws < 5, 5.0, 0.05) * h.X_wv + rng.normal(0, 0.01, n)
    T, S = analyse(h, ["og", "wv"], {"og": "excess_ogeecheeton", "wv": "excess_woodville"}, {"og": "X_og", "wv": "X_wv"}, 3.0, 0.3, 60,
                   pd.DataFrame(dict(site=["og"] * 3 + ["wv"] * 3, kernel="v0.2", ols_slope=[0.01, 1, 30, 0.01, 1, 30])))
    og = S.set_index("site").loc["og"]; wv = S.set_index("site").loc["wv"]
    assert abs(og.slope - 0.4) < 0.03 and og.lo < 0.4 < og.hi and og.tercile_ratio < 1.5 and og.verdict == "bridge", og.to_dict()
    assert wv.tercile_ratio >= 10 and wv.verdict == "not u_*", wv.to_dict()
    assert abs(float(ustar(5.0, 0.3)) - 0.4 * 5 / math.log(10 / 0.3)) < 1e-9 and abs(float(sigma_w(10.0, 0.1, z=100, h=800)) - 1.02) < 0.01, "Stull p.750 check"
    print("selftest ok:", og.to_dict(), "|", wv.to_dict())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--umin", type=float, default=5.0); ap.add_argument("--z0", type=float, default=0.0); ap.add_argument("--B", type=int, default=400); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
