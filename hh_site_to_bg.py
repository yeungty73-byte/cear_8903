"""hh_site_to_bg.py v0.1 -- CEAR CS 8903, 2026-10-10 (chat v1.0.13)
The spatial join between the two keyed APIs: AQS monitor sites and CEAR receptor/polygon points -> 2020 Census block,
block group and tract GEOIDs via the Census Geocoder (keyless), then the ACS block-group row from met/acs_bg_chatham_v1.csv.
Inputs: met/aqs_monitors_chatham_v1.csv (site_number, latitude, longitude, local_site_name),
        met/receptor_polygon_geometry_v1.csv (polygon, centroid_lat, centroid_lon), optional --points name,lat,lon ...
Output: met/site_to_bg_v1.csv  (kind, name, lat, lon, block_geoid, bg_geoid, tract_geoid, + ACS columns if the table is present)
Endpoint: https://geocoding.geo.census.gov/geocoder/geographies/coordinates?x=<lon>&y=<lat>&benchmark=Public_AR_Current&vintage=Current_Current&format=json
Usage: python hh_site_to_bg.py [--dry-run] [--points og,32.0583,-81.1278 hh,32.0915,-81.1198 ...]
"""
import argparse, json, os, sys, time, urllib.parse, urllib.request
import pandas as pd
URL = "https://geocoding.geo.census.gov/geocoder/geographies/coordinates"
def lookup(lat, lon, dry=False):
    u = URL + "?" + urllib.parse.urlencode(dict(x=lon, y=lat, benchmark="Public_AR_Current", vintage="Current_Current", format="json"))
    if dry: print("DRY", u); return {}
    with urllib.request.urlopen(u, timeout=60) as r: js = json.load(r)
    g = js.get("result", {}).get("geographies", {})
    def first(key):
        v = g.get(key) or []
        return v[0] if v else {}
    blk, bg, tr = first("2020 Census Blocks"), first("Census Block Groups"), first("Census Tracts")
    return dict(block_geoid=blk.get("GEOID"), bg_geoid=bg.get("GEOID") or (blk.get("GEOID") or "")[:12] or None, tract_geoid=tr.get("GEOID") or (blk.get("GEOID") or "")[:11] or None)
def parse_block(js):
    """selftest hook: GEOID of a 2020 block is 15 digits = state2+county3+tract6+block4; bg = first 12, tract = first 11."""
    g = js["result"]["geographies"]["2020 Census Blocks"][0]["GEOID"]; return g, g[:12], g[:11]
def selftest():
    js = {"result": {"geographies": {"2020 Census Blocks": [{"GEOID": "130510108031005"}]}}}
    b, bg, t = parse_block(js); assert (b, bg, t) == ("130510108031005", "130510108031", "13051010803"); print("selftest ok")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--points", nargs="*", default=[])
    a = ap.parse_args()
    if a.selftest: selftest(); raise SystemExit
    pts = []
    if os.path.exists("met/aqs_monitors_chatham_v1.csv"):
        m = pd.read_csv("met/aqs_monitors_chatham_v1.csv", dtype={"site_number": str}).drop_duplicates("site_number")
        pts += [dict(kind="aqs_site", name=f"13-051-{r.site_number} {r.local_site_name}", lat=r.latitude, lon=r.longitude) for r in m.itertuples()]
    if os.path.exists("met/receptor_polygon_geometry_v1.csv"):
        p = pd.read_csv("met/receptor_polygon_geometry_v1.csv")
        pts += [dict(kind="polygon_centroid", name=r.polygon, lat=r.centroid_lat, lon=r.centroid_lon) for r in p.itertuples()]
    for s in a.points:
        n, la, lo = s.split(","); pts.append(dict(kind="point", name=n, lat=float(la), lon=float(lo)))
    if not pts: sys.exit("nothing to look up: need met/aqs_monitors_chatham_v1.csv, met/receptor_polygon_geometry_v1.csv, or --points")
    rows = []
    for q in pts:
        try: g = lookup(q["lat"], q["lon"], a.dry_run)
        except Exception as ex: print("lookup failed", q["name"], ex); g = {}
        rows.append({**q, **g}); time.sleep(0.5)
    out = pd.DataFrame(rows)
    if a.dry_run: raise SystemExit
    if os.path.exists("met/acs_bg_chatham_v1.csv"):
        acs = pd.read_csv("met/acs_bg_chatham_v1.csv", dtype={"GEOID": str})
        out = out.merge(acs.drop(columns=["name", "level"], errors="ignore"), left_on="bg_geoid", right_on="GEOID", how="left").drop(columns=["GEOID"])
    out.to_csv("met/site_to_bg_v1.csv", index=False)
    cols = [c for c in ["kind", "name", "bg_geoid", "pop", "share_nh_black", "share_poverty", "med_hh_income"] if c in out]
    print(out[cols].to_string())
