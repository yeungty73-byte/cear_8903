#!/usr/bin/env python
"""hh_traffic_dose_test.py v0.1 (2026-10-16, CEAR v1.0.27) -- the weighted D2 rerun pre-registered in METHOD_NOTES DM s.3 and the v7.100bt panel.
Exposure: Xdose_{s,t} = sum_r H_r(t) * w_{s,r}(t), H_r the hourly heavy count at station r (hh_diurnal_align.hourly_heavy, as in
hh_traffic_coincidence.py), w from met/hh_linesource_weight_hourly_v1.csv (exact finite-line dilution, Venkatram & Horst 2006). Stations with
no route line (510649 Louisville Rd) get a 200 m stand-in segment at the station point (orientation N-S; E-W reported as a sensitivity), which
at >= 1 km behaves as a point source. Anomalies: Xdose and H minus their month-by-hour means (same construction as the cone test).
Tests, paired 3-day calendar-block bootstrap (B draws), one receptor at a time:
  T1 dose     beta(excess ~ z(Xdose), lag 0) > 0                      (interval excludes zero; Pr(beta>0) reported)
  T2 contrast beta_H(high-w hours) - beta_H(low-w hours) > 0         (upper vs lower tercile of w among w > 0: the direction test as dilution says it)
  T3 order    beta(Xdose lag 0) - beta(Xdose lead 3) > 0
Verdict (DM s.3): DOSE = T1 & T2 (& T3 reported); TIMING-ONLY = T1 & not T2; NONE = not T1. The cone verdict of hh_traffic_coincidence
(k = 3) is printed beside each cell (contrast rule). Outputs met/hh_traffic_dose_v1.csv, met/hh_traffic_dose_verdict_v1.csv.
Usage: python hh_traffic_dose_test.py [--B 300] [--block-days 3] [--stations 510649,510107,510129]      python hh_traffic_dose_test.py --selftest"""
import os, sys, glob, argparse, json, numpy as np, pandas as pd
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
def fit(y, x):
    m = np.isfinite(y) & np.isfinite(x)
    if m.sum() < 60 or np.std(x[m]) == 0: return np.nan
    z = (x[m] - x[m].mean()) / x[m].std(); return float(np.polyfit(z, y[m], 1)[0])
def boot(df, ycol, stats, B, k, rng):
    days = pd.DatetimeIndex(df.day).normalize(); cal = pd.date_range(days.min(), days.max(), freq="D"); idx = {d: np.flatnonzero(days == d) for d in cal}
    point = {n: fit(df[ycol].values[m(df)], df[x].values[m(df)]) for n, (m, x) in stats.items()}; draws = {n: [] for n in stats}
    for _ in range(B):
        st = rng.integers(0, len(cal), int(np.ceil(len(cal) / k))); pos = np.concatenate([(s + np.arange(k)) % len(cal) for s in st])[:len(cal)]
        g = df.iloc[np.concatenate([idx[cal[i]] for i in pos])]
        for n, (m, x) in stats.items(): mm = m(g); draws[n].append(fit(g[ycol].values[mm], g[x].values[mm]))
    return point, {n: np.array(v, float) for n, v in draws.items()}
def ci(x): x = x[np.isfinite(x)]; return (np.percentile(x, 2.5), np.percentile(x, 97.5)) if len(x) > 20 else (np.nan, np.nan)
def analyse(h, H, W, B=300, k=3, seed=0, cone=None):
    """h: hourly frame indexed by UTC hour with EXC columns, smoke, calm; H: {station: Series heavy count}; W: {(receptor, station): Series w}."""
    rng = np.random.default_rng(seed); h = h.copy(); loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour; h["month"] = loc.month
    h = h[~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool)]; rows, verd = [], []
    for s, col in EXC.items():
        if col not in h: continue
        for r, Hr in H.items():
            if (s, r) not in W: continue
            g = h.copy(); g["H"] = Hr.reindex(g.index).values; g["w"] = W[(s, r)].reindex(g.index).fillna(0).values; g["X"] = g.H * g.w
            for c in ("H", "X"): g[c] = g[c] - g.groupby(["month", "hod"])[c].transform("mean")
            g["X-3"] = g.X.shift(-3); pos = g.w > 0; q = g.loc[pos, "w"].quantile([1 / 3, 2 / 3]).values
            g["hi"] = pos & (g.w >= q[1]); g["lo"] = pos & (g.w <= q[0])
            st = {"dose_0": (lambda d: np.ones(len(d), bool), "X"), "dose_lead3": (lambda d: np.ones(len(d), bool), "X-3"), "H_hiw": (lambda d: d.hi.values, "H"), "H_low": (lambda d: d.lo.values, "H")}
            pt, dr = boot(g, col, st, B, k, rng)
            for n in st: lo_, hi_ = ci(dr[n]); rows.append(dict(receptor=s, station=r, stat=n, beta=round(pt[n], 3), lo=round(lo_, 3), hi=round(hi_, 3), n=int(st[n][0](g).sum())))
            t1 = ci(dr["dose_0"]); p1 = float(np.mean(dr["dose_0"] > 0)); t2 = ci(dr["H_hiw"] - dr["H_low"]); t3 = ci(dr["dose_0"] - dr["dose_lead3"])
            T1, T2 = t1[0] > 0, t2[0] > 0; v = "DOSE" if T1 and T2 else ("TIMING-ONLY" if T1 else "NONE")
            verd.append(dict(receptor=s, station=r, hours_w_pos=int(pos.sum()), T1_dose=f"{pt['dose_0']:.3f} [{t1[0]:.3f}, {t1[1]:.3f}] Pr>0={p1:.3f}", T2_hiw_minus_low=f"{pt['H_hiw']-pt['H_low']:.3f} [{t2[0]:.3f}, {t2[1]:.3f}]",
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
        for key in cell.drop_duplicates().itertuples(index=False): cache[tuple(key)] = LW.weights_for_hour(seg, rc, float(key.wd), float(key.u), key.cls)[0]["exact"]
        out[s] = pd.Series([cache[(a, b, c)] for a, b, c in zip(cell.wd, cell.u, cell.cls)], index=cell.index).reindex(h.index).fillna(0.0)
    return out
def main(a):
    sys.path.insert(0, os.getcwd()); from hh_diurnal_align import hourly_heavy; import hh_linesource_weight as LW
    h = pd.read_csv("hh_hourly_v2.csv"); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    Wf = pd.read_csv("met/hh_linesource_weight_hourly_v1.csv"); Wf["hour"] = pd.to_datetime(Wf.hour, utc=True); Wf["station"] = Wf.station.astype(str)
    W = {(s, r): g.set_index("hour").w_exact for (s, r), g in Wf.groupby(["receptor", "station"])}
    G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); rec = LW.load_receptors(a.receptors); H = {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if not fs: print(st, "no station file"); continue
        H[st] = hourly_heavy(fs[0])
        if not any(r == st for (_, r) in W):
            g = G[G.station == st].iloc[0]; sw = standin_weights(h, (float(g.lat), float(g.lon)), rec, a.wdcol, a.wscol, a.classcol, "NS"); sw2 = standin_weights(h, (float(g.lat), float(g.lon)), rec, a.wdcol, a.wscol, a.classcol, "EW")
            for s in sw: W[(s, st)] = sw[s]; print(f"stand-in 200 m segment for {st} at receptor {s}: mean w NS {sw[s].mean():.2e}, EW {sw2[s].mean():.2e}, ratio {sw2[s].mean()/max(sw[s].mean(),1e-30):.2f}")
    cone = {}
    for f in ("met/hh_traffic_coincidence_verdict_k3_v2.csv", "met/hh_traffic_coincidence_verdict_v1.csv"):
        if os.path.exists(f): c = pd.read_csv(f, dtype={"road": str}); cone = {(r.receptor, str(r.road)): r.verdict for r in c.itertuples()}; break
    R, V = analyse(h, H, W, a.B, a.block_days, cone=cone); os.makedirs("met", exist_ok=True); R.to_csv("met/hh_traffic_dose_v1.csv", index=False); V.to_csv("met/hh_traffic_dose_verdict_v1.csv", index=False)
    pd.set_option("display.width", 250); print("block days:", a.block_days, "B:", a.B); print(V.to_string(index=False)); print(R.pivot_table(index=["receptor", "station"], columns="stat", values="beta").to_string())
def selftest():
    rng = np.random.default_rng(5); t = pd.date_range("2025-06-01", periods=24 * 150, freq="h", tz="UTC"); loc = t.tz_convert(TZ)
    H = pd.Series(60 + 40 * np.exp(-((loc.hour - 8) / 2.5) ** 2) * (loc.dayofweek < 5) + rng.normal(0, 8, len(t)), index=t)
    w = pd.Series(rng.gamma(1.0, 1e-3, len(t)) * (rng.uniform(size=len(t)) < 0.6), index=t); X = H * w; Xd = X - X.groupby([loc.month, loc.hour]).transform("mean"); Hd = H - H.groupby([loc.month, loc.hour]).transform("mean")
    h = pd.DataFrame(dict(smoke=False, calm=False), index=t)
    h["excess_ogeecheeton"] = 25.0 * Xd.values + rng.normal(0, 0.5, len(t))        # true dose response
    h["excess_woodville"] = 0.03 * Hd.values + rng.normal(0, 0.5, len(t))            # shared clock, no dilution dependence
    h["excess_hudson"] = rng.normal(0, 0.5, len(t))                                   # nothing
    R, V = analyse(h, {"X": H}, {("og", "X"): w, ("wv", "X"): w, ("hh", "X"): w}, B=80, k=3); v = V.set_index("receptor").verdict
    assert v["og"] == "DOSE" and v["wv"] == "TIMING-ONLY" and v["hh"] == "NONE", V
    print("selftest ok:", v.to_dict())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=300); ap.add_argument("--block-days", type=int, default=3); ap.add_argument("--stations", default="510649,510107,510129")
    ap.add_argument("--receptors", default="met/receptor_polygon_geometry_v1.csv"); ap.add_argument("--wdcol", default="drct"); ap.add_argument("--wscol", default="ws_ms"); ap.add_argument("--classcol", default="pg_class"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
