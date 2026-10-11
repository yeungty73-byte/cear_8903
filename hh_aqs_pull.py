"""hh_aqs_pull.py v0.2 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
EPA AQS Data API hoarder for Chatham County, GA (state 13, county 051): the FRM/FEM reference at
HOURLY resolution, the monitor inventory, and (v0.2) the DAILY pre-history of the two closed west-side sites.
Endpoints (https://aqs.epa.gov/aqsweb/documents/data_api.html):
  monitors/byCounty    -> met/aqs_monitors_chatham_v1.csv
  sampleData/byCounty  -> open_data/aqs/sample_<param>_<year>.json -> met/aqs_hourly_chatham_v1.csv   (reduce)
  dailyData/byCounty   -> open_data/aqs/daily_<param>_<year>.json  -> met/aqs_daily_chatham_v1.csv    (reduce)
v0.2: sample defaults now include 42401 SO2 (source-oriented channel at 1002 and 0021) and 61103/61104 on-site wind at 1002;
new `daily` subcommand for 88101 1999-2026 (one year per request) so the Market Street 0017 (1999-2012) and Mercer 0091
(1999-2019) FRM series can be set beside L&A 1002; reduce writes both hourly and daily tables; Timestamp.now('UTC').
AQS rules honoured: one calendar year per request; <= 10 requests/min; email+key from env AQS_EMAIL / AQS_KEY.
Usage: python hh_aqs_pull.py monitors [--dry-run]
       python hh_aqs_pull.py sample --years 2024 2025 2026 --params 42401 61103 61104 [--dry-run]   (88101/44201 already on disk)
       python hh_aqs_pull.py daily  --years 1999 ... 2026 --params 88101 [--dry-run]
       python hh_aqs_pull.py reduce
"""
import argparse, hashlib, json, os, re, sys, time, urllib.parse, urllib.request
import pandas as pd
BASE = "https://aqs.epa.gov/data/api"; STATE, COUNTY = "13", "051"
RAW = "open_data/aqs"; MAN = os.path.join(RAW, "manifest.jsonl")
def creds():
    e, k = os.environ.get("AQS_EMAIL"), os.environ.get("AQS_KEY")
    if not (e and k): sys.exit("set AQS_EMAIL and AQS_KEY in THIS cmd window (never in the script)")
    return e, k
def get(url, dry):
    if dry: print("DRY", re.sub(r"key=[^&]*", "key=<key>", url)); return None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=180) as r: raw = r.read()
            js = json.loads(raw)
            st = js.get("Header", [{}])[0].get("status", "")
            if st not in ("Success", "No data matched your selection"): raise RuntimeError(st)
            time.sleep(6.5)
            return raw, js
        except Exception as ex:
            print("retry", attempt, ex); time.sleep(20)
    raise SystemExit("AQS request failed three times: " + re.sub(r"key=[^&]*", "key=<key>", url))
def record(path, raw, url):
    os.makedirs(RAW, exist_ok=True); open(path, "wb").write(raw)
    with open(MAN, "a") as f: f.write(json.dumps(dict(time=pd.Timestamp.now("UTC").isoformat(), url=re.sub(r"key=[^&]*", "key=<key>", url), path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())) + "\n")
def q(endpoint, **kw):
    e, k = creds(); kw.update(email=e, key=k, state=STATE, county=COUNTY)
    return f"{BASE}/{endpoint}?" + urllib.parse.urlencode(kw)
KEEP_MON = ["site_number","parameter_code","parameter_name","poc","latitude","longitude","local_site_name","address","open_date","close_date","last_sample_date","measurement_scale","measurement_scale_def","monitoring_objective","method_code","naaqs_primary_monitor","networks"]
def monitors(args):
    rows = []
    for p in args.params:
        url = q("monitors/byCounty", param=p, bdate="19990101", edate="20261231")
        r = get(url, args.dry_run)
        if r is None: continue
        raw, js = r; record(os.path.join(RAW, f"monitors_{p}.json"), raw, url); rows += js.get("Data", [])
    if rows:
        df = pd.DataFrame(rows); keep = [c for c in KEEP_MON if c in df]
        df[keep].to_csv("met/aqs_monitors_chatham_v1.csv", index=False); print(df[keep].to_string())
def pull(args, endpoint, prefix):
    for y in args.years:
        for p in args.params:
            url = q(endpoint, param=p, bdate=f"{y}0101", edate=f"{y}1231")
            r = get(url, args.dry_run)
            if r is None: continue
            raw, js = r; record(os.path.join(RAW, f"{prefix}_{p}_{y}.json"), raw, url)
            print(prefix, p, y, len(js.get("Data", [])), "rows")
COLS = {"site_number":"site","poc":"poc","parameter_code":"param","parameter":"param_name","date_local":"date_local","time_local":"time_local","date_gmt":"date_gmt","time_gmt":"time_gmt","sample_measurement":"value","units_of_measure":"unit","sample_duration":"duration","qualifier":"qualifier","method":"method","latitude":"lat","longitude":"lon","local_site_name":"site_name"}
def reduce_rows(data):
    df = pd.DataFrame(data)
    if df.empty: return df
    df = df[[c for c in COLS if c in df]].rename(columns=COLS)
    df["datetime_gmt"] = pd.to_datetime(df["date_gmt"] + " " + df["time_gmt"], utc=True)
    return df.drop(columns=["date_gmt", "time_gmt"])
DCOLS = {"site_number":"site","poc":"poc","parameter_code":"param","parameter":"param_name","date_local":"date_local","arithmetic_mean":"mean","first_max_value":"max","observation_count":"n_obs","observation_percent":"pct_obs","sample_duration":"duration","event_type":"event_type","method":"method","latitude":"lat","longitude":"lon","local_site_name":"site_name","validity_indicator":"valid"}
def reduce_daily(data):
    df = pd.DataFrame(data)
    if df.empty: return df
    return df[[c for c in DCOLS if c in df]].rename(columns=DCOLS)
def reduce(args):
    files = sorted(os.listdir(RAW)) if os.path.isdir(RAW) else []
    hourly = [reduce_rows(json.load(open(os.path.join(RAW, f))).get("Data", [])) for f in files if f.startswith("sample_") and f.endswith(".json")]
    daily = [reduce_daily(json.load(open(os.path.join(RAW, f))).get("Data", [])) for f in files if f.startswith("daily_") and f.endswith(".json")]
    hourly = [h for h in hourly if not h.empty]; daily = [d for d in daily if not d.empty]
    if hourly:
        out = pd.concat(hourly).sort_values(["param", "site", "poc", "datetime_gmt"]); out.to_csv("met/aqs_hourly_chatham_v1.csv", index=False)
        print(out.groupby(["param", "site", "poc", "duration"]).agg(n=("value", "size"), first=("datetime_gmt", "min"), last=("datetime_gmt", "max")).to_string())
    if daily:
        out = pd.concat(daily).sort_values(["param", "site", "poc", "date_local"]); out.to_csv("met/aqs_daily_chatham_v1.csv", index=False)
        print(out.groupby(["param", "site", "poc", "duration"]).agg(n=("mean", "size"), first=("date_local", "min"), last=("date_local", "max")).to_string())
    if not (hourly or daily): sys.exit("nothing in open_data/aqs to reduce")
def selftest():
    data = [{"site_number":"0021","poc":3,"parameter_code":"88101","parameter":"PM2.5 - Local Conditions","date_local":"2026-07-15","time_local":"01:00","date_gmt":"2026-07-15","time_gmt":"05:00","sample_measurement":4.2,"units_of_measure":"Micrograms/cubic meter (LC)","sample_duration":"1 HOUR","qualifier":None,"method":"Met One BAM-1022","latitude":32.07,"longitude":-81.05}]
    r = reduce_rows(data); assert len(r) == 1 and str(r["datetime_gmt"].iloc[0]).startswith("2026-07-15 05:00")
    d = reduce_daily([{"site_number":"0017","poc":1,"parameter_code":"88101","parameter":"PM2.5 - Local Conditions","date_local":"2005-07-15","arithmetic_mean":11.3,"first_max_value":11.3,"observation_count":1,"observation_percent":100,"sample_duration":"24 HOUR","event_type":"None","method":"R & P 2025","latitude":32.0930,"longitude":-81.1440,"local_site_name":"Savannah-Market Street","validity_indicator":"Y"}])
    assert d["mean"].iloc[0] == 11.3 and d["site"].iloc[0] == "0017"; print("selftest ok")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("monitors"); m.add_argument("--params", nargs="+", default=["88101","88502","42602","44201","42401","42101","81102","61103","61104"]); m.add_argument("--dry-run", action="store_true")
    s = sub.add_parser("sample"); s.add_argument("--years", nargs="+", type=int, default=[2024,2025,2026]); s.add_argument("--params", nargs="+", default=["42401","61103","61104"]); s.add_argument("--dry-run", action="store_true")
    d = sub.add_parser("daily"); d.add_argument("--years", nargs="+", type=int, default=list(range(1999, 2027))); d.add_argument("--params", nargs="+", default=["88101"]); d.add_argument("--dry-run", action="store_true")
    sub.add_parser("reduce"); sub.add_parser("selftest")
    a = ap.parse_args()
    {"monitors": monitors, "sample": lambda a: pull(a, "sampleData/byCounty", "sample"), "daily": lambda a: pull(a, "dailyData/byCounty", "daily"), "reduce": reduce, "selftest": lambda a: selftest()}[a.cmd](a)
