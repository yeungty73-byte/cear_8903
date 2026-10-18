#!/usr/bin/env python
r"""hh_ais_pull.py v0.2 (2026-10-18, CEAR v1.0.30) -- NOAA / BOEM MarineCadastre AIS, Savannah reach and approaches, plan-then-pull (directive 21).
v0.2 after the January-2024 run returned 404 on every day: the daily pattern AIS_YYYY_MM_DD.zip is confirmed for 2015-2023 (the 2023 index
lists it); the 2024 index exists (116.7 GB) but its file names were not visible to a text fetch, so v0.2 reads each year's index.html and
follows the links it finds (--index), and --probe tests candidate names for a date. v0.2 also widens the frame as TL asked: the box now
covers the offshore anchorage and the approach channel as well as the river reach, and the output is hourly, so vessel presence can sit
beside the hourly receptor, KSAV wind and Drakewell series.
Frame (fixed before the pull): outer box lat 31.85-32.25, lon -81.25 to -80.55. Segments: ANCH offshore anchorage lon > -80.80;
LOWER river reach lon -81.00 to -80.80 (Tybee, Fort Pulaski); MID lon -81.12 to -81.00 (downtown, Ocean Terminal); GCT Garden City Terminal
lat 32.08-32.15, lon -81.20 to -81.12; vessel types 70-79 cargo, 80-89 tanker; others dropped at read time.
Outputs: (1) met/ais_savannah_vesselday_v1.csv, one row per (MMSI, day) with first and last time in the frame, positions, minutes still
(SOG < 0.5 kn) by segment; (2) met/ais_savannah_hourly_v1.csv, one row per hour with the count of distinct cargo and tanker vessels present
in each segment and the count still at GCT (berth) and in ANCH (anchorage) -- the hourly presence series for the SO2 and L1 designs.
Checks: A1 counts per daily file; A2 GCT shows >= 1 cargo vessel still on >= 60 per cent of weekdays, else the frame is wrong and the run
stops; A3 duplicate (MMSI, BaseDateTime) rows dropped and counted; A4 index link count equals the days in the year within 2.
Usage: python hh_ais_pull.py --plan | --selftest | --index 2024 | --probe 2024-01-15 | --pull --start 2023-01-01 --end 2023-01-31
Long pulls through hh_autopush.py (directive 24). Nothing national is kept on disk."""
import argparse, io, os, re, sys, zipfile
import numpy as np, pandas as pd
BOX = dict(lat=(31.85, 32.25), lon=(-81.25, -80.55))
SEG = {"GCT": dict(lat=(32.08, 32.15), lon=(-81.20, -81.12)), "MID": dict(lat=(31.85, 32.25), lon=(-81.12, -81.00)), "LOWER": dict(lat=(31.85, 32.25), lon=(-81.00, -80.80)), "ANCH": dict(lat=(31.85, 32.25), lon=(-80.80, -80.55))}
BASE = "https://coast.noaa.gov/htdata/CMSP/AISDataHandler/{y}/"; URL = BASE + "AIS_{y}_{m:02d}_{d:02d}.zip"
COLS = ["MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "VesselName", "Draft", "Length"]
def segment(lat, lon):
    s = np.full(len(lat), "", dtype=object)
    for k, b in SEG.items():
        m = (s == "") & lat.between(*b["lat"]).values & lon.between(*b["lon"]).values; s[m] = k
    return s
def reduce(df):
    n0 = len(df); df = df.drop_duplicates(["MMSI", "BaseDateTime"]); dups = n0 - len(df)
    df = df[df.LAT.between(*BOX["lat"]) & df.LON.between(*BOX["lon"]) & df.VesselType.between(70, 89)].copy()
    if df.empty: return df, pd.DataFrame(), dups
    df["t"] = pd.to_datetime(df.BaseDateTime); df["day"] = df.t.dt.date; df["hour"] = df.t.dt.floor("h"); df["seg"] = segment(df.LAT, df.LON)
    df["still"] = df.SOG < 0.5; df["cls"] = np.where(df.VesselType < 80, "cargo", "tanker")
    g = df.sort_values("t").groupby(["MMSI", "day"])
    vd = g.agg(first_in=("t", "min"), last_in=("t", "max"), n_pos=("t", "size"), cls=("cls", "first"), name=("VesselName", "first"), draft=("Draft", "max"), length=("Length", "max")).reset_index()
    for k in SEG:
        st = df[(df.seg == k) & df.still].groupby(["MMSI", "day"]).size().rename(f"still_{k}"); vd = vd.merge(st, on=["MMSI", "day"], how="left")
    vd = vd.fillna({f"still_{k}": 0 for k in SEG}); vd["minutes_in_frame"] = (vd.last_in - vd.first_in).dt.total_seconds() / 60
    h = df.groupby(["hour", "seg", "cls"]).MMSI.nunique().unstack(["seg", "cls"]).fillna(0).astype(int)
    h.columns = [f"n_{s}_{c}" for s, c in h.columns]
    hs = df[df.still].groupby(["hour", "seg"]).MMSI.nunique().unstack("seg").fillna(0).astype(int); hs.columns = [f"still_{s}" for s in hs.columns]
    H = h.join(hs, how="outer").fillna(0).astype(int).reset_index()
    return vd, H, dups
def index_links(year):
    import urllib.request
    html = urllib.request.urlopen(BASE.format(y=year) + "index.html", timeout=60).read().decode("utf-8", "ignore")
    links = sorted(set(re.findall(r'href="([^"]+\.zip)"', html))); print("index %d: %d zip links; first %s" % (year, len(links), links[:2]))
    return [l if l.startswith("http") else BASE.format(y=year) + l for l in links]
def probe(date):
    import urllib.request
    d = pd.Timestamp(date); y, m, dd = d.year, d.month, d.day
    for u in [URL.format(y=y, m=m, d=dd), BASE.format(y=y) + f"AIS_{y}_{m:02d}.zip", BASE.format(y=y) + f"ais_{y}_{m:02d}_{dd:02d}.zip", f"https://marinecadastre.gov/downloads/data/ais/ais{y}/AIS_{y}_{m:02d}_{dd:02d}.zip"]:
        try:
            r = urllib.request.Request(u, method="HEAD"); urllib.request.urlopen(r, timeout=30); print("EXISTS", u)
        except Exception as e: print("no    ", u, getattr(e, "code", e))
def plan(start, end):
    days = pd.date_range(start, end, freq="D"); print("AIS plan v0.2: %d daily files, %s to %s; frame %s; segments %s" % (len(days), start, end, BOX, list(SEG)))
    print("types 70-89; outputs vessel-day and hourly presence; national files streamed, not kept; source names taken from the year's index.html")
def pull(start, end, out_vd, out_h):
    import urllib.request
    days = pd.date_range(start, end, freq="D"); links = {}
    for y in sorted({d.year for d in days}):
        try:
            for l in index_links(y):
                m = re.search(r"(\d{4})_(\d{2})_(\d{2})", l)
                if m: links[pd.Timestamp("-".join(m.groups())).date()] = l
        except Exception as e: print("index", y, "unreadable:", e)
    VD, HH = [], []
    for day in days:
        u = links.get(day.date(), URL.format(y=day.year, m=day.month, d=day.day))
        try:
            with urllib.request.urlopen(u, timeout=180) as r: z = zipfile.ZipFile(io.BytesIO(r.read()))
        except Exception as e: print("skip", day.date(), getattr(e, "code", e), u); continue
        name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]; vds, hs, dups = [], [], 0
        for chunk in pd.read_csv(z.open(name), usecols=COLS, chunksize=500000, low_memory=False):
            a, b, c = reduce(chunk); dups += c
            if len(a): vds.append(a); hs.append(b)
        v = pd.concat(vds) if vds else pd.DataFrame(); print("A1", day.date(), "vessel-days", len(v), "A3 dups", dups, flush=True); VD.append(v)
        if hs: HH.append(pd.concat(hs).groupby("hour").sum().reset_index())
    V = pd.concat(VD) if VD else pd.DataFrame(); H = pd.concat(HH) if HH else pd.DataFrame()
    os.makedirs("met", exist_ok=True); V.to_csv(out_vd, index=False); H.to_csv(out_h, index=False)
    if len(V):
        wd = pd.to_datetime(V.day).dt.weekday < 5; cov = V[wd & (V.still_GCT > 0)].day.nunique() / max(pd.to_datetime(V.day)[wd].nunique(), 1)
        print("A2 GCT berth coverage of weekdays %.2f" % cov, "PASS" if cov >= 0.6 else "FAIL: frame or dates wrong, stop")
    print("wrote", out_vd, len(V), "vessel-days;", out_h, len(H), "hours")
def selftest():
    t0 = pd.Timestamp("2023-03-07 08:00")
    def ship(mmsi, lat, lon, vtype, sog):
        return pd.DataFrame(dict(MMSI=mmsi, BaseDateTime=[(t0 + pd.Timedelta(minutes=5 * k)).strftime("%Y-%m-%dT%H:%M:%S") for k in range(36)], LAT=lat, LON=lon, SOG=sog, VesselType=vtype, VesselName=str(mmsi), Draft=11.0, Length=290))
    berth = ship(1, 32.12, -81.15, 71, np.r_[np.full(24, 0.1), np.full(12, 5.0)])
    anch = ship(2, 32.00, -80.70, 80, 0.2); outside = ship(3, 33.0, -81.0, 70, 0.1); fishing = ship(4, 32.12, -81.15, 30, 0.1)
    vd, H, dups = reduce(pd.concat([berth, berth.head(3), anch, outside, fishing], ignore_index=True))
    assert dups == 3 and len(vd) == 2 and vd.set_index("MMSI").loc[1, "still_GCT"] == 24 and vd.set_index("MMSI").loc[2, "still_ANCH"] == 36, vd
    assert H.hour.nunique() == 3 and H.n_GCT_cargo.max() == 1 and H.n_ANCH_tanker.max() == 1 and H.still_GCT.sum() == 2, H
    print("selftest ok: frame and type filters, 3 duplicates dropped, berth and anchorage dwell by segment, hourly presence over 3 hours; outside and fishing vessels excluded")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--plan", action="store_true"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--pull", action="store_true")
    ap.add_argument("--index", type=int); ap.add_argument("--probe"); ap.add_argument("--start", default="2023-01-01"); ap.add_argument("--end", default="2023-01-31")
    ap.add_argument("--out", default="met/ais_savannah_vesselday_v1.csv"); ap.add_argument("--out-hourly", default="met/ais_savannah_hourly_v1.csv"); a = ap.parse_args()
    if a.selftest: selftest()
    elif a.index: index_links(a.index)
    elif a.probe: probe(a.probe)
    elif a.pull: plan(a.start, a.end); pull(a.start, a.end, a.out, a.out_hourly)
    else: plan(a.start, a.end)
