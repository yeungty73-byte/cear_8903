#!/usr/bin/env python
"""hh_diurnal_align.py v0.1.2 (fromport_* predicate found) (H anomalised by hour x month; weekday pass; port column search) (2026-10-15, CEAR v1.0.24) -- the foundational hourly relation, stated before anything conditions it:
does the receptor's PM2.5 anomaly in hour t follow the heavy-vehicle count on the nearest counted roads in hours t, t-1, t-2, t-3?
Data in hand are hourly on both sides: hh_hourly_v2.csv (11,712 UTC hours; anomaly a_{s,t} = y - hour-of-day x month mean, Eq. 6; excess_*
columns) and the Drakewell station files under open_data/ (hourly all-vehicle volume; FHWA class 8-13 daily, allocated to hours by the
volume share -- a proxy, as fig:nightgrid's caption states). Stage 1 (this tool): per receptor s and counted road r, the hourly heavy count
H_{r,t-l} standardised within window, the regression a_{s,t} = alpha_w + beta_l H_{r,t-l} + e with a day-block bootstrap (B draws) read under
a flat prior as the posterior of beta_l; lags 0-3; windows ctrl25/pre26/post26 and all. Stage 2 (the conditioning the question asks for next):
the same beta_l inside port-sector hours vs other-sector hours and inside wind-speed classes, so the change in the relation under each
factor is the second table. Also written: the mean diurnal curves of a_{s,t} and H_{r,t} by window (the picture of the alignment).
Roads: 510649 Louisville (nearest og/hh/wv legacy street), 510107 Brampton, 510129 I-516 at W Bay; any station file present is used.
Outputs: met/hh_diurnal_align_v1.csv (stage 1), met/hh_diurnal_align_cond_v1.csv (stage 2), met/hh_diurnal_curves_v1.csv.
Usage: python hh_diurnal_align.py [--B 300] [--stations 510649,510107,510129]   python hh_diurnal_align.py --selftest
"""
import os, sys, glob, argparse, numpy as np, pandas as pd
TZ = "America/New_York"; EXC = {"og": "excess_ogeecheeton", "hh": "excess_hudson", "wv": "excess_woodville"}
HC = [f"{i:02d}:00" for i in range(24)]; HEAVY = [f"F{i}" for i in range(8, 14)]
def hourly_heavy(f):
    d = pd.read_csv(f, dtype=str); d.columns = [c.strip() for c in d.columns]; d = d[d.Statistic.fillna("").str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["date"] = pd.to_datetime(d.Statistic.str[:10])
    for c in HC + HEAVY: d[c] = pd.to_numeric(d.get(c, np.nan), errors="coerce") if c in d else np.nan
    g = d.groupby("date")[HC + HEAVY].sum(min_count=1); v = g[HC].values; sh = v / np.where(v.sum(1, keepdims=True) > 0, v.sum(1, keepdims=True), np.nan)
    Hh = pd.DataFrame(sh * g[HEAVY].sum(axis=1, min_count=1).values[:, None], index=g.index, columns=range(24)).stack()
    Hh.index = pd.DatetimeIndex([pd.Timestamp(dt) + pd.Timedelta(hours=int(hr)) for dt, hr in Hh.index]).tz_localize(TZ, ambiguous="NaT", nonexistent="NaT").tz_convert("UTC")
    return Hh[~Hh.index.isna()].rename("H")
def zscore(x): s = x.std(ddof=1); return (x - x.mean()) / s if s and s == s else x * np.nan
def beta_boot(a, Hz, day, B, rng):
    m = a.notna() & Hz.notna(); a, Hz, day = a[m].values, Hz[m].values, day[m].values
    if len(a) < 60 or np.std(Hz) == 0: return (np.nan,) * 4 + (len(a),)
    b = np.polyfit(Hz, a, 1)[0]; days = np.unique(day); idx = {d: np.where(day == d)[0] for d in days}; out = []
    for _ in range(B):
        ix = np.concatenate([idx[days[i]] for i in rng.choice(len(days), len(days), replace=True)])
        if np.std(Hz[ix]) > 0: out.append(np.polyfit(Hz[ix], a[ix], 1)[0])
    return float(b), float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)), float((np.array(out) > 0).mean()), len(a)
def analyse(h, roads, B, seed=0):
    rng = np.random.default_rng(seed); h = h.copy(); h["hour_utc"] = pd.to_datetime(h.hour_utc, utc=True); h = h.set_index("hour_utc").sort_index()
    loc = h.index.tz_convert(TZ); h["day"] = loc.normalize().tz_localize(None); h["hod"] = loc.hour
    ok = ~h.smoke.astype(bool) & ~h.calm.fillna(True).astype(bool); h = h[ok]
    if "ws_ms" in h: h["uclass"] = pd.cut(h.ws_ms, [0, 3, 5, 99], labels=["u<3", "3-5", "u>5"])
    rows, cond, curves = [], [], []
    for r, Hr in roads.items():
        h["H"] = Hr.reindex(h.index).values
        h["month"] = h.index.tz_convert(TZ).month; h["H"] = h.H - h.groupby(["month", "hod"]).H.transform("mean")   # v0.1.1: Eq. 6 treatment on H too
        h["wkday"] = h.day.dt.dayofweek < 5
        for w in ["all", "weekday", "ctrl25", "pre26", "post26"]:
            g = h if w == "all" else (h[h.wkday] if w == "weekday" else h[h.win == w])
            if len(g) < 200: continue
            for lag in range(4):
                Hz = zscore(g.H.shift(lag)) if lag else zscore(g.H)
                for s, col in EXC.items():
                    if col not in g: continue
                    b, lo, hi, p, n = beta_boot(g[col], Hz, g.day, B, rng)
                    rows.append(dict(road=r, receptor=s, window=w, lag_h=lag, n=n, beta=round(b, 3) if b == b else np.nan, lo=round(lo, 3) if lo == lo else np.nan, hi=round(hi, 3) if hi == hi else np.nan, p_gt0=round(p, 3) if p == p else np.nan, unit="ug/m3 per sd of hourly heavy count"))
                    if lag == 0 and w == "all":
                        pcol = next((c for c in g.columns if "port" in c.lower() and ({"og": "ogeechee", "hh": "hudson", "wv": "woodville"}[s] in c.lower() or c.lower().endswith("_" + s))), None)
                        if pcol is None: print("  no port predicate column found for", s, "-- columns with port:", [c for c in g.columns if "port" in c.lower()])
                        for fac, colf in (("port", pcol or f"port_{s}"), ("uclass", "uclass")):
                            if colf not in g: continue
                            for lev, gg in g.groupby(colf, observed=True):
                                b2, lo2, hi2, p2, n2 = beta_boot(gg[col], zscore(gg.H), gg.day, B, rng)
                                cond.append(dict(road=r, receptor=s, factor=fac, level=str(lev), n=n2, beta=round(b2, 3) if b2 == b2 else np.nan, lo=round(lo2, 3) if lo2 == lo2 else np.nan, hi=round(hi2, 3) if hi2 == hi2 else np.nan, p_gt0=round(p2, 3) if p2 == p2 else np.nan))
            cur = g.groupby("hod").agg(H=("H", "mean"), **{s: (c, "mean") for s, c in EXC.items() if c in g}).reset_index(); cur["road"] = r; cur["window"] = w; curves.append(cur)
    return pd.DataFrame(rows), pd.DataFrame(cond), pd.concat(curves, ignore_index=True) if curves else pd.DataFrame()
def main(a):
    h = pd.read_csv("hh_hourly_v2.csv"); roads = {}
    for st in a.stations.split(","):
        fs = sorted(glob.glob(f"open_data/000000{st}*.csv")) + sorted(glob.glob(f"tada_raw/drakewell/000000{st}*.csv"))
        if fs: roads[st] = hourly_heavy(fs[0]); print(f"{st}: {len(roads[st])} hourly heavy values from {os.path.basename(fs[0])}")
        else: print(f"{st}: no station file")
    R, Cd, Cu = analyse(h, roads, a.B); os.makedirs("met", exist_ok=True)
    R.to_csv("met/hh_diurnal_align_v1.csv", index=False); Cd.to_csv("met/hh_diurnal_align_cond_v1.csv", index=False); Cu.round(4).to_csv("met/hh_diurnal_curves_v1.csv", index=False)
    pd.set_option("display.width", 220); print(R[R.window == "all"].to_string(index=False)); print(Cd.to_string(index=False))
    print("by window, lag 0:"); print(R[R.lag_h == 0].pivot_table(index=["road", "receptor"], columns="window", values="beta").round(3).to_string())
def selftest():
    rng = np.random.default_rng(9); t = pd.date_range("2025-07-15", periods=24 * 120, freq="h", tz="UTC"); loc = t.tz_convert(TZ)
    H = pd.Series(50 + 40 * np.exp(-((loc.hour - 7) / 2.0) ** 2) + rng.normal(0, 5, len(t)), index=t)
    h = pd.DataFrame(dict(hour_utc=t, smoke=False, calm=False, ws_ms=rng.gamma(2, 1.5, len(t)), win=np.where(np.arange(len(t)) < 24 * 60, "ctrl25", "post26")))
    h["port_og"] = rng.random(len(t)) < 0.3
    h["excess_ogeecheeton"] = 0.02 * H.shift(1).fillna(50).values * np.where(h.port_og, 1.0, 0.2) + rng.normal(0, 0.4, len(t)); h["excess_woodville"] = rng.normal(0, 0.4, len(t))
    R, Cd, Cu = analyse(h, {"510649": H}, 60)
    r = R[(R.receptor == "og") & (R.window == "all")].set_index("lag_h"); assert r.loc[1, "beta"] > r.loc[3, "beta"] and r.loc[1, "p_gt0"] > 0.95, r
    w = R[(R.receptor == "wv") & (R.window == "all") & (R.lag_h == 0)].iloc[0]; assert w.lo < 0 < w.hi, w
    c = Cd[(Cd.receptor == "og") & (Cd.factor == "port")].set_index("level"); assert c.loc["True", "beta"] > c.loc["False", "beta"], c
    assert len(Cu) and set(Cu.window) == {"all", "weekday", "ctrl25", "post26"}; print("selftest ok: og beta lag1 %.2f > lag3 %.2f; port %.2f vs other %.2f" % (r.loc[1, "beta"], r.loc[3, "beta"], c.loc["True", "beta"], c.loc["False", "beta"]))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--B", type=int, default=300); ap.add_argument("--stations", default="510649,510107,510129"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
