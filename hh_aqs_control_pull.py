#!/usr/bin/env python
r"""hh_aqs_control_pull.py v0.1 (2026-10-19, CEAR v1.0.30) -- W5 control series: daily PM2.5 (88101) at regional AQS sites outside Chatham County,
from the EPA AQS Data Mart API (dailyData/byCounty, one calendar year per call; credentials in AQS_EMAIL and AQS_KEY, never in a file).
Why: met/aqs_monitors_region_v1.csv holds Chatham monitors only (0017, 0091, 1002 with POCs 1, 3, 23), so no control exists in the repo.
Candidates (county FIPS): Glynn GA 13-127 (Brunswick), Duval FL 12-031 (Jacksonville), Charleston SC 45-019, Chatham's neighbour Effingham
13-103 has no PM2.5 monitor. Rule, fixed: the control is the non-Chatham 88101 daily record with the longest overlap with 1002's 24-HR BLK AVG
days over 2021-09-01 to 2024-07-31; sample_duration 24 HOUR or 24-HR BLK AVG only; event_type None or Included kept, Excluded dropped.
Output met/aqs_control_88101_daily_v1.csv (state, county, site, poc, date, value, duration) and a coverage table printed per site.
Checks: C1 rows per year per county printed; C2 overlap days with 1002 printed; C3 no county with zero rows is chosen silently.
Usage: set AQS_EMAIL=... & set AQS_KEY=... & python hh_aqs_control_pull.py --years 2021 2024 | --selftest"""
import argparse, json, os, sys, time, urllib.request, urllib.parse
import pandas as pd
URL = "https://aqs.epa.gov/data/api/dailyData/byCounty"; COUNTIES = [("13", "127", "Glynn GA"), ("12", "031", "Duval FL"), ("45", "019", "Charleston SC")]
def fetch(email, key, state, county, year):
    q = dict(email=email, key=key, param="88101", bdate=f"{year}0101", edate=f"{year}1231", state=state, county=county)
    with urllib.request.urlopen(URL + "?" + urllib.parse.urlencode(q), timeout=180) as r: return json.loads(r.read().decode())
def tidy(js):
    rows = js.get("Data") or []
    D = pd.DataFrame(rows)
    if D.empty: return D
    D = D[D.sample_duration.isin(["24 HOUR", "24-HR BLK AVG"]) & ~D.event_type.eq("Excluded")]
    return pd.DataFrame(dict(state=D.state_code, county=D.county_code, site=D.site_number, poc=D.poc, date=pd.to_datetime(D.date_local), value=pd.to_numeric(D.arithmetic_mean, errors="coerce"), duration=D.sample_duration)).dropna(subset=["value"])
def choose(C, ref_days):
    out = []
    for (st, co, si), g in C.groupby(["state", "county", "site"]):
        days = set(g.date.dt.normalize()); out.append(dict(state=st, county=co, site=si, days=len(days), overlap_with_1002=len(days & ref_days)))
    T = pd.DataFrame(out).sort_values("overlap_with_1002", ascending=False); print("C2 coverage\n" + T.to_string(index=False)); return T
def run(years, ref):
    email, key = os.environ.get("AQS_EMAIL"), os.environ.get("AQS_KEY"); assert email and key, "set AQS_EMAIL and AQS_KEY in the window"
    parts = []
    for st, co, name in COUNTIES:
        for y in range(years[0], years[1] + 1):
            try: js = fetch(email, key, st, co, y)
            except Exception as e: print("C1", name, y, "request failed", e); continue
            D = tidy(js); print("C1", name, y, "rows", len(D), flush=True); parts.append(D); time.sleep(6)
    C = pd.concat(parts) if parts else pd.DataFrame(); os.makedirs("met", exist_ok=True); C.to_csv("met/aqs_control_88101_daily_v1.csv", index=False)
    R = pd.read_csv(ref, low_memory=False); R = R[R["Sample Duration"] == "24-HR BLK AVG"]; ref_days = set(pd.to_datetime(R["Date Local"]).dt.normalize())
    if len(C): choose(C, ref_days)
    print("wrote met/aqs_control_88101_daily_v1.csv", len(C), "rows")
def selftest():
    js = {"Data": [dict(state_code="13", county_code="127", site_number="0006", poc=1, date_local="2023-06-0%d" % d, arithmetic_mean=8.0 + d, sample_duration="24 HOUR", event_type="None") for d in range(1, 8)]
          + [dict(state_code="13", county_code="127", site_number="0006", poc=1, date_local="2023-06-08", arithmetic_mean=40.0, sample_duration="24 HOUR", event_type="Excluded"),
             dict(state_code="13", county_code="127", site_number="0006", poc=3, date_local="2023-06-09", arithmetic_mean=9.0, sample_duration="1 HOUR", event_type="None")]}
    D = tidy(js); assert len(D) == 7 and D.value.max() == 15.0, D
    T = choose(D, {pd.Timestamp("2023-06-0%d" % d) for d in (1, 2, 3)}); assert T.overlap_with_1002.iloc[0] == 3 and T.days.iloc[0] == 7
    print("selftest ok: Excluded and 1 HOUR rows dropped, 7 daily rows kept, overlap with the reference counted (3 of 7)")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--years", type=int, nargs=2, default=[2021, 2024]); ap.add_argument("--ref", default="aqs_chatham_pm25_2008_2025.csv"); a = ap.parse_args(); run(a.years, a.ref)
