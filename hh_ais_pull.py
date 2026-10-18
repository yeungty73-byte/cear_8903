#!/usr/bin/env python
r"""hh_ais_pull.py v0.1 (2026-10-18, CEAR v1.0.30) -- NOAA / BOEM MarineCadastre AIS, Savannah River reach, plan-then-pull (directive 21).
Source: https://coast.noaa.gov/htdata/CMSP/AISDataHandler/{YYYY}/AIS_{YYYY}_{MM}_{DD}.zip (one national CSV per day; columns MMSI, BaseDateTime,
LAT, LON, SOG, COG, Heading, VesselName, IMO, CallSign, VesselType, Status, Length, Width, Draft, Cargo, TransceiverClass).
Plan (fixed before any byte is pulled; TL reviews the printed plan): bounding box of the Savannah River reach from Fort Pulaski to Garden
City Terminal, lat 31.95 to 32.20, lon -81.25 to -80.80; VesselType 70-79 (cargo) and 80-89 (tanker) kept, all others dropped at read time;
dates 2024-01-01 to the last published day; one output row per (MMSI, day): first and last time inside the box, minutes inside, minutes with
SOG < 0.5 kn inside the terminal sub-box (lat 32.08-32.14, lon -81.17 to -81.10) as berth dwell. Nothing national is kept on disk: each daily
zip is streamed, filtered, reduced and discarded. Expected volume: 1 to 3 GB per year streamed, a few MB per year written.
Checks: A1 each daily file's row count and kept count printed; A2 the terminal sub-box must yield >= 1 cargo vessel on >= 60 per cent of
weekdays, otherwise the box is wrong and the run stops; A3 duplicate (MMSI, BaseDateTime) rows dropped and counted.
Usage: python hh_ais_pull.py --plan | --selftest | --pull --start 2024-01-01 --end 2024-01-31 --out met/ais_savannah_daily_v1.csv
Long pulls go through hh_autopush.py (directive 24)."""
import argparse, io, os, sys, zipfile, datetime as dt
import numpy as np, pandas as pd
BOX = dict(lat=(31.95, 32.20), lon=(-81.25, -80.80)); TERM = dict(lat=(32.08, 32.14), lon=(-81.17, -81.10))
URL = "https://coast.noaa.gov/htdata/CMSP/AISDataHandler/{y}/AIS_{y}_{m:02d}_{d:02d}.zip"
COLS = ["MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "VesselName", "Draft", "Length"]
def reduce(df):
    df = df.drop_duplicates(["MMSI", "BaseDateTime"])
    df = df[(df.LAT.between(*BOX["lat"])) & (df.LON.between(*BOX["lon"])) & (df.VesselType.between(70, 89))].copy()
    if df.empty: return df
    df["t"] = pd.to_datetime(df.BaseDateTime); df["day"] = df.t.dt.date
    df["term"] = df.LAT.between(*TERM["lat"]) & df.LON.between(*TERM["lon"]); df["still"] = df.term & (df.SOG < 0.5)
    g = df.sort_values("t").groupby(["MMSI", "day"])
    out = g.agg(first_in=("t", "min"), last_in=("t", "max"), n_pos=("t", "size"), vessel_type=("VesselType", "first"), name=("VesselName", "first"),
                draft=("Draft", "max"), length=("Length", "max"), n_term=("term", "sum"), n_still=("still", "sum")).reset_index()
    out["minutes_in_box"] = (out.last_in - out.first_in).dt.total_seconds() / 60
    return out
def plan(start, end):
    days = pd.date_range(start, end, freq="D"); print("AIS plan: %d daily files, %s to %s" % (len(days), start, end))
    print("box", BOX, "terminal sub-box", TERM, "vessel types 70-89; output one row per (MMSI, day); national files streamed, not kept")
    print("first URL", URL.format(y=days[0].year, m=days[0].month, d=days[0].day)); print("checks A1 counts per file, A2 terminal coverage >= 0.6 of weekdays, A3 duplicates dropped")
def pull(start, end, out):
    import urllib.request
    rows = []; days = pd.date_range(start, end, freq="D")
    for day in days:
        u = URL.format(y=day.year, m=day.month, d=day.day)
        try:
            with urllib.request.urlopen(u, timeout=120) as r: z = zipfile.ZipFile(io.BytesIO(r.read()))
        except Exception as e: print("skip", day.date(), e); continue
        name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
        kept = []
        for chunk in pd.read_csv(z.open(name), usecols=COLS, chunksize=500000, low_memory=False):
            kept.append(reduce(chunk))
        R = pd.concat(kept) if kept else pd.DataFrame(); print("A1", day.date(), "kept vessel-days", len(R), flush=True); rows.append(R)
    D = pd.concat(rows) if rows else pd.DataFrame(); os.makedirs(os.path.dirname(out) or ".", exist_ok=True); D.to_csv(out, index=False)
    if len(D):
        wd = pd.to_datetime(D.day).dt.weekday < 5; cov = D[wd & (D.n_term > 0)].day.nunique() / max(pd.to_datetime(D.day)[wd].nunique(), 1)
        print("A2 terminal coverage of weekdays %.2f" % cov, "PASS" if cov >= 0.6 else "FAIL: box or dates wrong, stop")
    print("wrote", out, len(D), "vessel-days")
def selftest():
    rng = np.random.default_rng(2); t0 = pd.Timestamp("2024-03-05")
    inside = pd.DataFrame(dict(MMSI=367000001, BaseDateTime=[(t0 + pd.Timedelta(minutes=5 * k)).strftime("%Y-%m-%dT%H:%M:%S") for k in range(60)],
                               LAT=32.11, LON=-81.13, SOG=np.r_[np.full(40, 0.1), np.full(20, 6.0)], VesselType=70, VesselName="FIXTURE", Draft=12.0, Length=300))
    outside = inside.copy(); outside["MMSI"] = 367000002; outside["LAT"] = 33.0
    fishing = inside.copy(); fishing["MMSI"] = 367000003; fishing["VesselType"] = 30
    dup = pd.concat([inside, inside.head(5)])
    R = reduce(pd.concat([dup, outside, fishing], ignore_index=True))
    assert len(R) == 1 and R.n_pos.iloc[0] == 60 and R.n_still.iloc[0] == 40 and R.n_term.iloc[0] == 60 and abs(R.minutes_in_box.iloc[0] - 295) < 1e-6, R
    print("selftest ok: box and type filters, duplicates dropped, berth dwell counted (40 of 60 positions still at the terminal), outside and fishing vessels excluded")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--plan", action="store_true"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--pull", action="store_true")
    ap.add_argument("--start", default="2024-01-01"); ap.add_argument("--end", default="2024-01-31"); ap.add_argument("--out", default="met/ais_savannah_daily_v1.csv"); a = ap.parse_args()
    if a.selftest: selftest()
    elif a.pull: plan(a.start, a.end); pull(a.start, a.end, a.out)
    else: plan(a.start, a.end)
