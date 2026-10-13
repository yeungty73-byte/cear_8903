r"""hh_storm_mask.py v0.1 -- 2026-10-12 CEAR v1.0.18. NCEI Storm Events Database, bulk CSV (no key): one details file per year at
https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d{year}_c{stamp}.csv.gz ; the stamps below were
read from the directory index on 2026-10-12 and are re-read from the index if a download 404s (NCEI re-stamps files when it revises them).
Keeps Georgia events whose county/zone is Chatham, Effingham, Bryan or Liberty (CZ_TYPE C) or the coastal Chatham/Bryan/Liberty zones
(CZ_TYPE Z), 2017-01..2026-09. Writes open_data/storm/StormEvents_details_{year}.csv.gz (raw), met/storm_events_chatham_v1.csv (one row per
event: begin/end UTC, type, county/zone, magnitude, narrative head) and met/storm_mask_hourly_v1.csv (hour UTC x flag x event type), the
companion of events/hms_smoke_flags.csv for the exclusion rule of Section 4. Prints events by type and by study window
(ctrl25 2025-07-15..10-01, pre26 2026-04-27..07-14, post26 2026-07-15..10-01) and the hours each would exclude.
Usage: python hh_storm_mask.py [first_year] [last_year]
"""
import sys, os, re, io, gzip, urllib.request, pandas as pd, numpy as np
BASE = "https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/"
STAMP = {2017: "20260519", 2018: "20260323", 2019: "20260323", 2020: "20260323", 2021: "20260323", 2022: "20260625", 2023: "20260323", 2024: "20260728", 2025: "20260819", 2026: "20260918"}
COUNTIES = {"CHATHAM", "EFFINGHAM", "BRYAN", "LIBERTY"}
WINDOWS = {"ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
def index_stamp(year):
    html = urllib.request.urlopen(BASE, timeout=120).read().decode("utf-8", "ignore")
    m = re.search(r"StormEvents_details-ftp_v1\.0_d%d_c(\d{8})\.csv\.gz" % year, html); return m.group(1) if m else None
def fetch(year):
    os.makedirs("open_data/storm", exist_ok=True); out = f"open_data/storm/StormEvents_details_{year}.csv.gz"
    if os.path.exists(out): return out
    for stamp in [STAMP.get(year), index_stamp(year)]:
        if not stamp: continue
        url = f"{BASE}StormEvents_details-ftp_v1.0_d{year}_c{stamp}.csv.gz"
        try:
            with urllib.request.urlopen(url, timeout=600) as r: open(out, "wb").write(r.read()); return out
        except Exception as e: print(year, stamp, "->", type(e).__name__)
    return None
def main(y0=2017, y1=2026):
    rows = []
    for y in range(y0, y1 + 1):
        p = fetch(y)
        if not p: print(y, "not fetched"); continue
        d = pd.read_csv(p, dtype=str, low_memory=False); d = d[d.STATE.str.upper() == "GEORGIA"]
        cz = d.CZ_NAME.str.upper(); keep = (d.CZ_TYPE == "C") & cz.isin(COUNTIES) | (d.CZ_TYPE == "Z") & cz.str.contains("CHATHAM|BRYAN|LIBERTY|EFFINGHAM")
        d = d[keep].copy()
        def ts(date_col, time_col):
            t = pd.to_datetime(d[date_col].str.slice(0, 10) + " " + d[time_col].str.zfill(4).str.slice(0, 2) + ":" + d[time_col].str.zfill(4).str.slice(2, 4), format="%d-%b-%y %H:%M", errors="coerce")
            return t.dt.tz_localize("America/New_York", ambiguous="NaT", nonexistent="shift_forward").dt.tz_convert("UTC")
        d["begin_utc"] = ts("BEGIN_DATE_TIME", "BEGIN_TIME"); d["end_utc"] = ts("END_DATE_TIME", "END_TIME")
        rows.append(d[["EVENT_ID", "EPISODE_ID", "EVENT_TYPE", "CZ_TYPE", "CZ_NAME", "begin_utc", "end_utc", "MAGNITUDE", "MAGNITUDE_TYPE", "EVENT_NARRATIVE"]])
        print(y, len(d), "events in the four counties")
    ev = pd.concat(rows, ignore_index=True); ev["narrative_head"] = ev.EVENT_NARRATIVE.fillna("").str.slice(0, 160); ev = ev.drop(columns="EVENT_NARRATIVE")
    os.makedirs("met", exist_ok=True); ev.to_csv("met/storm_events_chatham_v1.csv", index=False)
    hours = []
    for r in ev.dropna(subset=["begin_utc"]).itertuples():
        end = r.end_utc if pd.notna(r.end_utc) and r.end_utc >= r.begin_utc else r.begin_utc
        for h in pd.date_range(r.begin_utc.floor("h"), end.ceil("h"), freq="h"): hours.append((h, r.EVENT_TYPE, r.CZ_NAME))
    mask = pd.DataFrame(hours, columns=["hour_utc", "event_type", "cz_name"]).drop_duplicates(); mask.to_csv("met/storm_mask_hourly_v1.csv", index=False)
    print("\n== events by type"); print(ev.EVENT_TYPE.value_counts().to_string())
    print("\n== hours flagged by window and type")
    for w, (a, b) in WINDOWS.items():
        m = mask[(mask.hour_utc >= pd.Timestamp(a, tz="UTC")) & (mask.hour_utc < pd.Timestamp(b, tz="UTC") + pd.Timedelta(days=1))]
        print(w, len(m.hour_utc.unique()), "hours;", m.groupby("event_type").hour_utc.nunique().to_dict())
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:3]]; main(*a) if a else main()
