"""hh_aqs_pull.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
EPA AQS Data API hoarder for Chatham County, GA (state 13, county 051): the FRM/FEM reference at
HOURLY resolution, plus the monitor inventory that documents the absence of a west-side site.
Endpoints (https://aqs.epa.gov/aqsweb/documents/data_api.html):
  monitors/byCounty      -> met/aqs_monitors_chatham_v1.csv            (site, parameter, POC, lat/lon, method, open/close)
  sampleData/byCounty    -> open_data/aqs/sample_<param>_<year>.json   (raw, sha256 manifest)
                         -> met/aqs_hourly_chatham_v1.csv              (reduced: site, poc, param, datetime_local/gmt, value, unit, qualifier)
Parameters: 88101 PM2.5 FRM/FEM, 88502 PM2.5 non-FRM, 42602 NO2, 44201 O3, 42401 SO2, 61103 wind speed, 61104 wind dir.
AQS rules honoured: one calendar year per request; <= 10 requests/min; email+key from env AQS_EMAIL / AQS_KEY.
Why: hh_hourly_v2.csv carries receptors + PurpleAir; the AQS hourly series is the only FRM/FEM leg for the
Fuentes-Raftery melding and for the s58.10 network-plan ask (no monitor west of I-516 -> documented, not asserted).
Usage: python hh_aqs_pull.py monitors [--dry-run]
       python hh_aqs_pull.py sample --years 2024 2025 2026 --params 88101 88502 42602 [--dry-run]
       python hh_aqs_pull.py reduce
"""
import argparse, hashlib, json, os, re, sys, time, urllib.parse, urllib.request
import pandas as pd
BASE = "https://aqs.epa.gov/data/api"; STATE, COUNTY = "13", "051"
RAW = "open_data/aqs"; MAN = os.path.join(RAW, "manifest.jsonl")
def creds():
    e, k = os.environ.get("AQS_EMAIL"), os.environ.get("AQS_KEY")
    if not (e and k): sys.exit("set AQS_EMAIL and AQS_KEY in the environment (never in the script)")
    return e, k
def get(url, dry):
    if dry: print("DRY", re.sub(r"key=[^&]*", "key=<key>", url)); return None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=120) as r: raw = r.read()
            js = json.loads(raw)
            st = js.get("Header", [{}])[0].get("status", "")
            if st not in ("Success", "No data matched your selection"): raise RuntimeError(st)
            time.sleep(6.5)  # <= 10 req/min
            return raw, js
        except Exception as ex:
            print("retry", attempt, ex); time.sleep(20)
    raise SystemExit("AQS request failed three times: " + url)
def record(path, raw, url):
    os.makedirs(RAW, exist_ok=True); open(path, "wb").write(raw)
    with open(MAN, "a") as f: f.write(json.dumps(dict(time=pd.Timestamp.utcnow().isoformat(), url=url.split("&key=")[0], path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())) + "\n")
def q(endpoint, **kw):
    e, k = creds(); kw.update(email=e, key=k, state=STATE, county=COUNTY)
    return f"{BASE}/{endpoint}?" + urllib.parse.urlencode(kw)
def monitors(args):
    rows = []
    for p in args.params:
        url = q("monitors/byCounty", param=p, bdate="20080101", edate="20261231")
        r = get(url, args.dry_run)
        if r is None: continue
        raw, js = r; record(os.path.join(RAW, f"monitors_{p}.json"), raw, url); rows += js.get("Data", [])
    if rows:
        df = pd.DataFrame(rows)
        keep = [c for c in ["site_number","parameter_code","parameter_name","poc","latitude","longitude","local_site_name","address","open_date","close_date","last_sample_date","measurement_scale","measurement_scale_def","monitoring_objective","method_code","naaqs_primary_monitor","networks"] if c in df]
        df[keep].to_csv("met/aqs_monitors_chatham_v1.csv", index=False); print(df[keep].to_string())
def sample(args):
    for y in args.years:
        for p in args.params:
            url = q("sampleData/byCounty", param=p, bdate=f"{y}0101", edate=f"{y}1231")
            r = get(url, args.dry_run)
            if r is None: continue
            raw, js = r; record(os.path.join(RAW, f"sample_{p}_{y}.json"), raw, url)
            print(p, y, len(js.get("Data", [])), "rows")
def reduce_rows(data):
    df = pd.DataFrame(data)
    if df.empty: return df
    cols = {"site_number":"site","poc":"poc","parameter_code":"param","parameter":"param_name","date_local":"date_local","time_local":"time_local","date_gmt":"date_gmt","time_gmt":"time_gmt","sample_measurement":"value","units_of_measure":"unit","sample_duration":"duration","qualifier":"qualifier","method":"method","latitude":"lat","longitude":"lon"}
    df = df[[c for c in cols if c in df]].rename(columns=cols)
    df["datetime_gmt"] = pd.to_datetime(df["date_gmt"] + " " + df["time_gmt"], utc=True)
    return df.drop(columns=["date_gmt","time_gmt"])
def reduce(args):
    parts = []
    for fn in sorted(os.listdir(RAW)) if os.path.isdir(RAW) else []:
        if fn.startswith("sample_") and fn.endswith(".json"):
            parts.append(reduce_rows(json.load(open(os.path.join(RAW, fn))).get("Data", [])))
    if not parts: sys.exit("nothing in open_data/aqs to reduce")
    out = pd.concat(parts).sort_values(["param","site","poc","datetime_gmt"])
    out.to_csv("met/aqs_hourly_chatham_v1.csv", index=False)
    print(out.groupby(["param","site","poc","duration"]).agg(n=("value","size"), first=("datetime_gmt","min"), last=("datetime_gmt","max")).to_string())
def selftest():
    data = [{"site_number":"0021","poc":3,"parameter_code":"88101","parameter":"PM2.5 - Local Conditions","date_local":"2026-07-15","time_local":"01:00","date_gmt":"2026-07-15","time_gmt":"05:00","sample_measurement":4.2,"units_of_measure":"Micrograms/cubic meter (LC)","sample_duration":"1 HOUR","qualifier":None,"method":"Met One BAM-1022","latitude":32.07,"longitude":-81.05}]
    r = reduce_rows(data); assert len(r) == 1 and str(r["datetime_gmt"].iloc[0]).startswith("2026-07-15 05:00"); print("selftest ok")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("monitors"); m.add_argument("--params", nargs="+", default=["88101","88502","42602","44201","42401","61103","61104"]); m.add_argument("--dry-run", action="store_true")
    s = sub.add_parser("sample"); s.add_argument("--years", nargs="+", type=int, default=[2024,2025,2026]); s.add_argument("--params", nargs="+", default=["88101","88502","42602","44201"]); s.add_argument("--dry-run", action="store_true")
    sub.add_parser("reduce"); sub.add_parser("selftest")
    a = ap.parse_args(); {"monitors":monitors,"sample":sample,"reduce":reduce,"selftest":lambda a: selftest()}[a.cmd](a)
