"""hh_aqs_so2_full_pull.py v0.1 -- 2026-10-12 CEAR v1.0.18. AQS sampleData for SO2 (42401), Chatham (13-051), 2024..2026, with the
method_code / method / detection_limit / uncertainty / qualifier / poc / date_of_last_change fields the slim pull dropped. Writes
met/aqs_hourly/h_42401_<year>_full.json, one request per year (AQS allows one calendar year per call). Credentials from the environment:
    set AQS_EMAIL=...   set AQS_KEY=...
Prints status, row count and the distinct method_code / detection_limit per site per year as it goes."""
import os, sys, json, time, urllib.request, urllib.parse
email, key = os.environ.get("AQS_EMAIL"), os.environ.get("AQS_KEY")
if not (email and key): sys.exit("set AQS_EMAIL and AQS_KEY first")
os.makedirs("met/aqs_hourly", exist_ok=True)
for y in (2024, 2025, 2026):
    q = dict(email=email, key=key, param="42401", bdate=f"{y}0101", edate=f"{y}1231", state="13", county="051")
    url = "https://aqs.epa.gov/data/api/sampleData/byCounty?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=600) as r: d = json.load(r)
    st = d.get("Header", [{}])[0].get("status"); rows = d.get("Data", [])
    out = f"met/aqs_hourly/h_42401_{y}_full.json"; json.dump(d, open(out, "w", encoding="utf-8"))
    seen = {}
    for x in rows: seen.setdefault((x.get("site_number"), x.get("poc")), set()).add((x.get("method_code"), x.get("detection_limit")))
    print(y, st, len(rows), "rows ->", out); [print("   site", k[0], "poc", k[1], "method/MDL", sorted(v)) for k, v in sorted(seen.items())]
    time.sleep(6)
