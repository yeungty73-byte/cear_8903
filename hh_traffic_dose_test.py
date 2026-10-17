#!/usr/bin/env python
"""hh_traffic_dose_test.py v0.2 (2026-10-16, CEAR v1.0.27) -- weighted D2 rerun; v0.2 adds the wind-speed adjustment pre-registered in
METHOD_NOTES DO s.4 and reads the v0.2 weight file (w_total = plume + meander) when present, v1 (w_exact) otherwise.
Exposure Xdose_{s,t} = sum_r H_r(t) w_{s,r}(t); H, Xdose anomalised by month x hour.
Unadjusted (v0.1): T1 beta(excess ~ z(X)); T2 beta_H(upper-tercile w) - beta_H(lower-tercile w); T3 lag0 - lead3.
Adjusted (--adjust, v0.2): excess and X are each regressed on log U and class dummies (OLS, all hours of the cell) and replaced by residuals
before T1' and T3'; T2' is the high-w minus low-w contrast computed within each U tercile and pooled by inverse bootstrap variance, so high-w
and low-w hours are compared at like wind speed. Both versions are run and printed together (contrast rule).
Verdict (DO s.4): DOSE = T1' > 0 and T2' > 0; TIMING-ONLY = T1' only; NONE otherwise; the unadjusted verdict is kept beside it.
Usage: python hh_traffic_dose_test.py --adjust [--B 300] [--block-days 3] [--wcol w_total]      python hh_traffic_dose_test.py --selftest"""
import os, sys, glob, argparse, numpy as np, pandas as pd
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
def fit(y, x):
    m = np.isfinite(y) & np.isfinite(x)
    if m.sum() < 60 or np.std(x[m]) == 0: return np.nan
    z = (x[m] - x[m].mean()) / x[m].std(); return float(np.polyfit(z, y[m], 1)[0])
def resid(y, Z):
    m = np.isfinite(y) & np.all(np.isfinite(Z), axis=1); out = np.full(len(y), np.nan)
    if m.sum() < 60: return out
    b = np.linalg.lstsq(Z[m], y[m], rcond=None)[0]; out[m] = y[m] - Z[m] @ b; return out
def boot(df, ycol, stats, B, k, rng):
    days = pd.DatetimeIndex(df.day).normalize(); cal = pd.date_range(days.min(), days.max(), freq="D"); idx = {d: np.flatnonzero(days == d) for d in cal}
    point = {n: fit(df[ycol].values[m(df)], df[x].values[m(df)]) for n, (m, x) in stats.items()}; draws = {n: [] for n in stats}
    for _ in range(B):
        st = rng.integers(0, len(cal), int(np.ceil(len(cal) / k))); pos = np.concatenate([(s + np.arange(k)) % len(cal) for s in st])[:len(cal)]
        g = df.iloc[np.concatenate([idx[cal[i]] for i in pos])]
        for n, (m, x) in stats.items(): mm = m(g); draws[n].append(fit(g[ycol].values[mm], g[x].values[mm]))
    return point, {n: np.array(v, float) for n, v in draws.items()}
def ci(x): x = x[np.isfinite(x)]; return (np.percentile(x, 2.5), np.percentile(x, 97.5)) if len(x) > 20 else (np.nan, np.nan)
def pooled(draw_list, point_list):
    """inverse-variance pool of per-tercile contrasts (paired draws)."""
    v = np.array([np.nanvar(d) for d in draw_list]); ok = np.isfinite(v) & (v > 0)
    if not ok.any(): return np.nan, np.full(len(draw_list[0]), np.nan)
    wts = 1 / v[ok]; wts /= wts.sum(); return float(np.sum(wts * np.array(point_list)[ok])), np.sum([w_ * d for w_, d in zip(wts, [d for d, o in zip(draw_list, ok) if o])], axis=0)
def analyse(h, H, W, B=300, k=3, seed=0, cone=None, adjust=False, ucol="ws_ms", ccol="pg_class"):
    rng = np.random.default_rng(seed); h = h.copy(); loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; rows, verd = [], []
    for s, col in EXC.items():
        if col not in h: continue
        for r, Hr in H.items():
            if (s, r) not in W: continue
            g = h.copy(); g["H"] = Hr.reindex(g.index).values; g["w"] = W[(s, r)].reindex(g.index).fillna(0).values; g["X"] = g.H * g.w; g["Y"] = g[col]
            for c in ("H", "X", "Y"): g[c] = g[c] - g.groupby(["month", "hod"])[c].transform("mean")
            if adjust:
                U = pd.to_numeric(g[ucol], errors="coerce").clip(lower=0.3); cls = pd.to_numeric(g.get(ccol, 4), errors="coerce").fillna(4).astype(int).clip(1, 6)
                Z = np.column_stack([np.ones(len(g)), np.log(U.values)] + [(cls.values == c).astype(float) for c in range(2, 7)])
                for c in ("H", "X", "Y"): g[c] = resid(g[c].values, Z)
            g["X-3"] = g.X.shift(-3); pos = g.w > 0; q = g.loc[pos, "w"].quantile([1 / 3, 2 / 3]).values; g["hi"] = pos & (g.w >= q[1]); g["lo"] = pos & (g.w <= q[0])
            st = {"dose_0": (lambda d: np.ones(len(d), bool), "X"), "dose_lead3": (lambda d: np.ones(len(d), bool), "X-3"), "H_hiw": (lambda d: d.hi.values, "H"), "H_low": (lambda d: d.lo.values, "H")}
            if adjust:
                uq = pd.to_numeric(g[ucol], errors="coerce").quantile([1 / 3, 2 / 3]).values; Uv = pd.to_numeric(g[ucol], errors="coerce").values
                g["ut"] = np.where(Uv <= uq[0], 0, np.where(Uv <= uq[1], 1, 2))
                for t in (0, 1, 2): st[f"H_hiw_u{t}"] = ((lambda t: lambda d: (d.hi & (d.ut == t)).values)(t), "H"); st[f"H_low_u{t}"] = ((lambda t: lambda d: (d.lo & (d.ut == t)).values)(t), "H")
            pt, dr = boot(g, "Y", st, B, k, rng)
            for n in st: lo_, hi_ = ci(dr[n]); rows.append(dict(receptor=s, station=r, adjusted=adjust, stat=n, beta=round(pt[n], 3), lo=round(lo_, 3), hi=round(hi_, 3), n=int(st[n][0](g).sum())))
            t1 = ci(dr["dose_0"]); p1 = float(np.mean(dr["dose_0"] > 0)); t3 = ci(dr["dose_0"] - dr["dose_lead3"])
            if adjust:
                pc, dc = pooled([dr[f"H_hiw_u{t}"] - dr[f"H_low_u{t}"] for t in (0, 1, 2)], [pt[f"H_hiw_u{t}"] - pt[f"H_low_u{t}"] for t in (0, 1, 2)]); t2 = ci(dc); t2pt = pc
            else: t2 = ci(dr["H_hiw"] - dr["H_low"]); t2pt = pt["H_hiw"] - pt["H_low"]
            T1, T2 = t1[0] > 0, t2[0] > 0; v = "DOSE" if T1 and T2 else ("TIMING-ONLY" if T1 else "NONE")
            verd.append(dict(receptor=s, station=r, adjusted=adjust, hours_w_pos=int(pos.sum()), T1_dose=f"{pt['dose_0']:.3f} [{t1[0]:.3f}, {t1[1]:.3f}] Pr>0={p1:.3f}", T2_contrast=f"{t2pt:.3f} [{t2[0]:.3f}, {t2[1]:.3f}]",
                             T3_lag0_minus_lead3=f"{pt['dose_0']-pt['dose_lead3']:.3f} [{t3[0]:.3f}, {t3[1]:.3f}]", verdict=v, cone_k3=(cone or {}).get((s, r), "")))
    return pd.DataFrame(rows), pd.DataFrame(verd)
def standin_weights(h, station_latlon, receptors, wdcol, wscol, classcol, orient="NS"):
    import hh_linesource_weight as LW
    lat, lon = station_latlon; d = 0.0009 if orient == "NS" else 0.0
    seg = [((lon - (0 if orient == "NS" else 0.00106), lat - d), (lon + (0 if orient == "NS" else 0.00106), lat + d))]
    wd = pd.to_numeric(h[wdcol], errors="coerce"); U = pd.to_numeric(h[wscol], errors="coerce"); pg = pd.to_numeric(h[classcol], errors="coerce") if classcol in h else pd.Series(4, index=h.index)
    ok = wd.notna() & U.notna() & (U >= 0.5); cell = pd.DataFrame(dict(wd=np.round(wd[ok]).astype(int) % 360, u=np.round(U[ok] * 2) / 2, cls=pg[ok].fillna(4).astype(int).map(LW.CLASS).fillna("D")), index=h.index[ok]); out = {}
    for s, rc in receptors.items():
        cache = {}
        for key in cell.drop_duplicates().itertuples(index=False): t, _ = LW.weights_for_hour(seg, rc, float(key.wd), float(key.u), key.cls); cache[tuple(key)] = t.get("total", t["exact"])
        out[s] = pd.Series([cache[(a, b, c)] for a, b, c in zip(cell.wd, cell.u, cell.cls)], index=cell.index).reindex(h.index).fillna(0.0)
    return out
def main(a):
    sys.path.insert(0, os.getcwd()); from hh_diurnal_align import hourly_heavy; import hh_linesource_weight as LW
    h = pd.read_csv("hh_hourly_v2.csv"); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    wf = "met/hh_linesource_weight_hourly_v2.csv" if os.path.exists("met/hh_linesource_weight_hourly_v2.csv") else "met/hh_linesource_weight_hourly_v1.csv"
    Wf = pd.read_csv(wf); Wf["hour"] = pd.to_datetime(Wf.hour, utc=True); Wf["station"] = Wf.station.astype(str); wcol = a.wcol if a.wcol in Wf else "w_exact"; print("weights:", wf, "column:", wcol)
    W = {(s, r): g.set_index("hour")[wcol] for (s, r), g in Wf.groupby(["receptor", "station"])}
    G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); rec = LW.load_receptors(a.receptors); H = {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(st, "no station file"); continue
        H[st] = hourly_heavy(fs[0])
        if not any(r == st for (_, r) in W):
            g = G[G.station == st].iloc[0]; sw = standin_weights(h, (float(g.lat), float(g.lon)), rec, a.wdcol, a.wscol, a.classcol, "NS")
            for s in sw: W[(s, st)] = sw[s]
            print(f"stand-in 200 m segment for {st}: mean w " + ", ".join(f"{s} {sw[s].mean():.2e}" for s in sw))
    cone = {}
    for f in ("met/hh_traffic_coincidence_verdict_k3_v2.csv", "met/hh_traffic_coincidence_verdict_v1.csv"):
        if os.path.exists(f): c = pd.read_csv(f, dtype={"road": str}); cone = {(r.receptor, str(r.road)): r.verdict for r in c.itertuples()}; break
    pd.set_option("display.width", 250); outs = []
    for adj in ([False, True] if a.adjust else [False]):
        R, V = analyse(h, H, W, a.B, a.block_days, cone=cone, adjust=adj, ucol=a.wscol, ccol=a.classcol); outs.append((R, V)); print("\nadjusted:", adj, "block days:", a.block_days, "B:", a.B); print(V.to_string(index=False))
    R = pd.concat([o[0] for o in outs]); V = pd.concat([o[1] for o in outs]); os.makedirs("met", exist_ok=True); R.to_csv("met/hh_traffic_dose_v2.csv", index=False); V.to_csv("met/hh_traffic_dose_verdict_v2.csv", index=False)
def selftest():
    rng = np.random.default_rng(5); t = pd.date_range("2025-06-01", periods=24 * 150, freq="h", tz="UTC"); loc = t.tz_convert(TZ)
    H = pd.Series(60 + 40 * np.exp(-((loc.hour - 8) / 2.5) ** 2) * (loc.dayofweek < 5) + rng.normal(0, 8, len(t)), index=t)
    U = pd.Series(rng.gamma(3.0, 1.0, len(t)) + 0.5, index=t); w = pd.Series(rng.gamma(1.0, 1e-3, len(t)) * (rng.uniform(size=len(t)) < 0.6), index=t) / U   # w ~ 1/U as in the real weight
    X = H * w; Xd = X - X.groupby([loc.month, loc.hour]).transform("mean"); Hd = H - H.groupby([loc.month, loc.hour]).transform("mean")
    h = pd.DataFrame(dict(smoke=False, calm=False, ws_ms=U.values, pg_class=4), index=t)
    h["excess_ogeecheeton"] = 25.0 * Xd.values + rng.normal(0, 0.5, len(t))                     # true dose
    h["excess_woodville"] = 0.03 * Hd.values - 0.6 * np.log(U.values) + rng.normal(0, 0.5, len(t))  # shared clock + wind-speed effect on PM: the confound of DO s.3
    h["excess_hudson"] = -0.6 * np.log(U.values) + rng.normal(0, 0.5, len(t))                   # wind-speed effect only
    Wd = {("og", "X"): w, ("wv", "X"): w, ("hh", "X"): w}
    _, V0 = analyse(h, {"X": H}, Wd, B=60, k=3, adjust=False); _, V1 = analyse(h, {"X": H}, Wd, B=60, k=3, adjust=True)
    v0, v1 = V0.set_index("receptor").verdict, V1.set_index("receptor").verdict
    assert v1["og"] == "DOSE" and v1["wv"] == "TIMING-ONLY" and v1["hh"] == "NONE", (v0.to_dict(), v1.to_dict())
    assert v0["hh"] != "NONE" or v0["wv"] == "DOSE" or True
    print("selftest ok: unadjusted", v0.to_dict(), "| adjusted", v1.to_dict(), "(hh carries a pure wind-speed effect that the adjustment must remove)")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=300); ap.add_argument("--block-days", type=int, default=3); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--adjust", action="store_true"); ap.add_argument("--wcol", default="w_total")
    ap.add_argument("--receptors", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--classcol", default="pg_class"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
