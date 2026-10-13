r"""hh_aqs_crawl.py v0.3 -- 2026-10-12 CEAR v1.0.18. The crawl that asks before it pulls, with the endpoints AQS actually exposes:
  list/parametersByClass?pc=CRITERIA|MET|...   -> parameter codes in each class (v0.2 passed pc to monitors/byCounty, which wants param;
                                                  every call was HTTP 400 -- that was the wall of HTTPError)
  monitors/byBox?param=...                     -> every monitor for that parameter inside one box around the terminal, any county or state
  sampleData/byBox?param=...&bdate&edate       -> the samples, one call per parameter-year
Box: lat 31.6..32.6, lon -81.9..-80.6 (Chatham, Effingham, Bryan, Liberty, Bulloch, and Jasper/Beaufort SC; Glynn is outside and pulled
by county). 10 calls per minute. Writes open_data/aqs/params_{class}.json, monitors_box_{param}.json, sample_box_{param}_{year}.json,
met/aqs_monitor_inventory_v2.csv (site, county, state, parameter, open/close dates, lat/lon) and met/aqs_sample_region_v2.csv (long form,
de-duplicated). Credentials from the environment: AQS_EMAIL, AQS_KEY.    Usage: python hh_aqs_crawl.py [first_year] [last_year]
"""
import sys, os, json, time, urllib.request, urllib.parse, urllib.error, pandas as pd
BOX = dict(minlat="31.6", maxlat="32.6", minlon="-81.9", maxlon="-80.6"); CLASSES = ["CRITERIA", "MET", "PM2.5 MASS/QA", "AQI POLLUTANTS"]
def api(path, **q):
    url = f"https://aqs.epa.gov/data/api/{path}?" + urllib.parse.urlencode(q)
    try:
        with urllib.request.urlopen(url, timeout=600) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        print("  HTTP", e.code, path, {k: v for k, v in q.items() if k not in ("email", "key")}); return {"Data": []}
def cached(out, fn):
    if os.path.exists(out): return json.load(open(out))
    d = fn(); json.dump(d, open(out, "w")); time.sleep(6.5); return d
def main(y0=2017, y1=2026):
    email, key = os.environ.get("AQS_EMAIL"), os.environ.get("AQS_KEY")
    if not (email and key): sys.exit("set AQS_EMAIL and AQS_KEY first")
    os.makedirs("open_data/aqs", exist_ok=True); os.makedirs("met", exist_ok=True); params = {}
    for pc in CLASSES:
        d = cached(f"open_data/aqs/params_{pc.replace('/', '_').replace(' ', '_')}.json", lambda: api("list/parametersByClass", email=email, key=key, pc=pc))
        for r in d.get("Data", []): params[r["code"]] = r["value_represented"]
    print(len(params), "parameter codes in", CLASSES)
    inv = []
    for p, name in sorted(params.items()):
        d = cached(f"open_data/aqs/monitors_box_{p}.json", lambda: api("monitors/byBox", email=email, key=key, param=p, bdate=f"{y0}0101", edate=f"{y1}1231", **BOX))
        for m in d.get("Data", []):
            inv.append(dict(param=p, parameter=name, state=m.get("state_code"), county=m.get("county_code"), county_name=m.get("county_name"), site=m.get("site_number"), poc=m.get("poc"),
                            open=m.get("open_date"), close=m.get("close_date"), local_site=m.get("local_site_name"), lat=m.get("latitude"), lon=m.get("longitude"), method=m.get("last_method")))
    inv = pd.DataFrame(inv)
    if inv.empty: sys.exit("no monitors returned -- check the key or the box")
    inv.to_csv("met/aqs_monitor_inventory_v2.csv", index=False); pd.set_option("display.width", 220)
    print("== monitors in the box, by parameter x county (sites)"); print(inv.groupby(["param", "parameter", "county_name"]).site.nunique().to_string())
    parts = []
    for p in sorted(inv.param.unique()):
        for y in range(y0, y1 + 1):
            d = cached(f"open_data/aqs/sample_box_{p}_{y}.json", lambda: api("sampleData/byBox", email=email, key=key, param=p, bdate=f"{y}0101", edate=f"{y}1231", **BOX))
            rows = d.get("Data", [])
            if rows:
                f = pd.DataFrame(rows); parts.append(pd.DataFrame({"state": f.state_code, "county": f.county_code, "site": f.site_number, "poc": f.poc, "param": f.parameter_code, "duration": f.sample_duration,
                    "datetime_gmt": f.date_gmt + "T" + f.time_gmt, "value": f.sample_measurement, "unit": f.units_of_measure, "method_code": f.method_code, "mdl": f.detection_limit, "qualifier": f.qualifier, "year": y}))
            print(p, y, len(rows))
    long = pd.concat(parts, ignore_index=True).drop_duplicates(subset=["state", "county", "site", "poc", "param", "duration", "datetime_gmt"])
    long.to_csv("met/aqs_sample_region_v2.csv", index=False)
    print("== non-missing samples by county x param x year"); print(long[long.value.notna()].groupby(["county", "param", "year"]).size().unstack("year").fillna(0).astype(int).to_string())
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:3]]; main(*a) if a else main()
