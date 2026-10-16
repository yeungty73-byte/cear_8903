#!/usr/bin/env python
"""hh_aqs_daily_westside_pull.py v0.1 (2026-10-16, CEAR v1.0.27). Pull AQS daily PM2.5 (88101) for the three westside monitors that
fig:westside draws (0017 Market St, 0091 Mercer, 1002 LA) for 1999-2026, one call per site-year, so hh_aggregation_audit.py --part B can
assess quarter completeness for every drawn year instead of the 1002 2017-2023 slice the existing daily file holds.
Output: met/aqs_daily/aqs_westside_daily_1999_2026_v1.csv (raw AQS columns, deduplicated on site|poc|duration|standard|date) plus a per-call log.
Usage: set AQS_EMAIL and AQS_KEY (or pass --email/--key), then  python hh_aqs_daily_westside_pull.py [--years 1999-2026] [--sleep 1.0]
Then: python hh_aggregation_audit.py --part B --daily met/aqs_daily/aqs_westside_daily_1999_2026_v1.csv > aggaudit_B_stdout_v3.txt 2>&1"""
import os, sys, time, json, argparse, urllib.request, urllib.parse, pandas as pd
SITES = {"0017": "Market St FRM", "0091": "Mercer FRM", "1002": "LA T640 / FRM"}
API = "https://aqs.epa.gov/data/api/dailyData/bySite"
def fetch(email, key, site, year):
    q = dict(email=email, key=key, param="88101", bdate=f"{year}0101", edate=f"{year}1231", state="13", county="051", site=site)
    with urllib.request.urlopen(API + "?" + urllib.parse.urlencode(q), timeout=120) as r: j = json.load(r)
    hdr = (j.get("Header") or [{}])[0]; return hdr.get("status"), hdr.get("rows", 0), j.get("Data") or []
def main(a):
    email = a.email or os.environ.get("AQS_EMAIL"); key = a.key or os.environ.get("AQS_KEY")
    if not (email and key): sys.exit("need --email/--key or AQS_EMAIL/AQS_KEY")
    y0, y1 = (int(x) for x in a.years.split("-")); os.makedirs("met/aqs_daily", exist_ok=True); frames, log = [], []
    for site in SITES:
        for y in range(y0, y1 + 1):
            try: st, n, data = fetch(email, key, site, y); log.append(dict(site=site, year=y, status=st, rows=n)); print(site, y, st, n, flush=True)
            except Exception as e: log.append(dict(site=site, year=y, status="ERROR " + str(e)[:80], rows=0)); print(site, y, "ERROR", e, flush=True); time.sleep(a.sleep * 3); continue
            if data: frames.append(pd.DataFrame(data))
            time.sleep(a.sleep)
    pd.DataFrame(log).to_csv("met/aqs_daily/aqs_westside_daily_pull_log_v1.csv", index=False)
    if not frames: sys.exit("no rows returned")
    d = pd.concat(frames, ignore_index=True)
    keys = [c for c in ("site_number", "poc", "sample_duration", "pollutant_standard", "date_local", "event_type") if c in d.columns]
    before = len(d); d = d.drop_duplicates(keys); d.to_csv("met/aqs_daily/aqs_westside_daily_1999_2026_v1.csv", index=False)
    print("rows", before, "deduplicated", len(d), "sites", sorted(d.site_number.unique()) if "site_number" in d else "?", "span", d.date_local.min(), d.date_local.max())
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--email"); ap.add_argument("--key"); ap.add_argument("--years", default="1999-2026"); ap.add_argument("--sleep", type=float, default=1.0)
    main(ap.parse_args())
