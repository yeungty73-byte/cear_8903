#!/usr/bin/env python
"""hh_drakewell_compact.py v0.1.1 (full station ids; pandas-4 sums) (2026-10-15, CEAR v1.0.24) -- one small table from the 27 Drakewell station files now under open_data/.
The station files are 300-440 KB each and the connector returns 25 KB whole, so the network-wide reading needs a reduction that fits:
  met/drakewell_weekly_v1.csv   station, iso_week (Mon-start), window, weekdays_n, heavy (F8-13, weekday sum), total (weekday sum), heavy_share
  met/drakewell_profile_v1.csv  station, window, 24 hourly all-vehicle shares (weekday mean) -- the diurnal fingerprint per window
  met/drakewell_inventory_v1.csv station, first_date, last_date, n_dates, rows_per_date, hours_with_data_share, lat, lon (from sites_GPS_Coord.csv)
Format assumed as in hh_bridge_stability.hourly_heavy: a 'Statistic' column holding dates (other rows are headers/subtotals), 24 hour
columns '00:00'..'23:00' and class columns F1..F13; several rows per date (directions/lanes) are summed. Windows from hh_windows_v2.csv
(columns window,start,end) when present, else the report's four (summer24, ctrl25, pre26, post26). Weekdays only (Mon-Fri), as every count
contrast in the report is. Usage: python hh_drakewell_compact.py [--src open_data] [--selftest]
"""
import os, re, glob, argparse, numpy as np, pandas as pd
HC = [f"{i:02d}:00" for i in range(24)]; FC = [f"F{i}" for i in range(1, 14)]; HEAVY = [f"F{i}" for i in range(8, 14)]
DEFAULT_WIN = {"summer24": ("2024-07-15", "2024-10-01"), "ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
def windows(path="hh_windows_v2.csv"):
    if os.path.exists(path):
        try:
            W = pd.read_csv(path); W.columns = [c.lower() for c in W.columns]
            if {"window", "start", "end"} <= set(W.columns): return {r.window: (str(r.start)[:10], str(r.end)[:10]) for r in W.itertuples()}
        except Exception: pass
    return DEFAULT_WIN
def tag(dates, W):
    out = pd.Series("none", index=dates.index)
    for w, (a, b) in W.items(): out[(dates >= pd.Timestamp(a)) & (dates <= pd.Timestamp(b))] = w
    return out
def read_station(f):
    d = pd.read_csv(f, dtype=str, encoding="utf-8", encoding_errors="ignore"); d.columns = [c.strip() for c in d.columns]
    if "Statistic" not in d.columns: return None
    d = d[d.Statistic.fillna("").str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["date"] = pd.to_datetime(d.Statistic.str[:10])
    cols = [c for c in HC + FC if c in d.columns]
    for c in cols: d[c] = pd.to_numeric(d[c].str.replace(",", ""), errors="coerce")
    for c in HC + FC:
        if c not in d.columns: d[c] = np.nan
    g = d.groupby("date")[HC + FC].sum(min_count=1); g["rows"] = d.groupby("date").size()
    g["total"] = g[HC].sum(axis=1, min_count=1); g["heavy"] = g[HEAVY].sum(axis=1, min_count=1); g["hours_ok"] = g[HC].notna().sum(axis=1)
    return g
def main(a):
    W = windows(); files = sorted(glob.glob(os.path.join(a.src, "0000*.csv"))); coords = {}
    cp = os.path.join(a.src, "sites_GPS_Coord.csv")
    if os.path.exists(cp):
        C = pd.read_csv(cp, dtype=str); C.columns = [c.strip().lower() for c in C.columns]
        idc = next((c for c in C.columns if "site" in c or "station" in c or "id" in c), C.columns[0]); la = next((c for c in C.columns if "lat" in c), None); lo = next((c for c in C.columns if "lon" in c), None)
        for r in C.itertuples(index=False):
            k = re.sub(r"\D", "", str(getattr(r, idc) if hasattr(r, idc) else r[0])).lstrip("0")
            if la and lo: coords[k] = (pd.to_numeric(getattr(r, la), errors="coerce"), pd.to_numeric(getattr(r, lo), errors="coerce"))
    wk, pr, inv = [], [], []
    for f in files:
        st = re.search(r"(\d{12})", os.path.basename(f)).group(1).lstrip("0"); g = read_station(f)
        if g is None or len(g) == 0: inv.append(dict(station=st, n_dates=0, note="no date rows")); continue
        g = g[g.index.dayofweek < 5].copy(); g["window"] = tag(pd.Series(g.index, index=g.index), W).values; g["iso_week"] = g.index.to_period("W-SUN").start_time
        for (w, iw), gg in g.groupby(["window", "iso_week"]):
            wk.append(dict(station=st, iso_week=iw.date(), window=w, weekdays_n=len(gg), heavy=float(gg.heavy.sum()), total=float(gg.total.sum()),
                           heavy_share=round(float(gg.heavy.sum() / gg.total.sum()), 4) if gg.total.sum() > 0 else np.nan))
        for w, gg in g[g.window != "none"].groupby("window"):
            v = gg[HC].values; sh = v / np.where(v.sum(1, keepdims=True) > 0, v.sum(1, keepdims=True), np.nan)
            pr.append(dict(station=st, window=w, weekdays_n=len(gg), **{f"h{i:02d}": round(float(np.nanmean(sh[:, i])), 4) for i in range(24)}))
        la, lo = coords.get(st, (np.nan, np.nan))
        inv.append(dict(station=st, first_date=g.index.min().date(), last_date=g.index.max().date(), n_dates=len(g), rows_per_date=round(float(g.rows.mean()), 2),
                        hours_with_data_share=round(float(g.hours_ok.mean() / 24), 3), heavy_share_all=round(float(g.heavy.sum() / g.total.sum()), 4) if g.total.sum() > 0 else np.nan, lat=la, lon=lo))
    os.makedirs("met", exist_ok=True)
    pd.DataFrame(wk).to_csv("met/drakewell_weekly_v1.csv", index=False); pd.DataFrame(pr).to_csv("met/drakewell_profile_v1.csv", index=False); I = pd.DataFrame(inv); I.to_csv("met/drakewell_inventory_v1.csv", index=False)
    print(f"{len(files)} station files -> {len(wk)} station-weeks, {len(pr)} station-window profiles; windows: {W}"); print(I.to_string(index=False))
def selftest():
    import tempfile; d = tempfile.mkdtemp(); src = os.path.join(d, "open_data"); os.makedirs(src); rng = np.random.default_rng(1)
    dates = pd.date_range("2025-07-01", "2025-10-10", freq="D"); rows = [dict(Statistic="Header row", **{c: "" for c in HC + FC})]
    for dt in dates:
        for dirn in ("E", "W"):
            h = rng.poisson(40, 24); f = rng.multinomial(int(h.sum()), [0.05] * 7 + [0.1] + [0.11] * 5)
            rows.append(dict(Statistic=dt.strftime("%Y-%m-%d"), **{HC[i]: str(h[i]) for i in range(24)}, **{FC[i]: str(f[i]) for i in range(13)}))
    pd.DataFrame(rows).to_csv(os.path.join(src, "000000510649-051-0649.csv"), index=False)
    pd.DataFrame(dict(site=["510649"], lat=[32.082], lon=[-81.125])).to_csv(os.path.join(src, "sites_GPS_Coord.csv"), index=False)
    cwd = os.getcwd(); os.chdir(d); main(argparse.Namespace(src=src)); Wk = pd.read_csv("met/drakewell_weekly_v1.csv"); I = pd.read_csv("met/drakewell_inventory_v1.csv"); P = pd.read_csv("met/drakewell_profile_v1.csv"); os.chdir(cwd)
    assert I.rows_per_date.iloc[0] == 2.0 and I.n_dates.iloc[0] == sum(1 for x in dates if x.dayofweek < 5) and abs(I.lat.iloc[0] - 32.082) < 1e-9, I
    assert set(Wk.window) >= {"ctrl25", "none"} and Wk.weekdays_n.max() == 5 and 0.55 < Wk.heavy_share.mean() < 0.75, Wk.describe()
    assert len(P) == 1 and abs(P[[f"h{i:02d}" for i in range(24)]].iloc[0].sum() - 1) < 0.01, P
    print("selftest ok", d)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--src", default="open_data"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
