# tools/hh_acs_pull.py v0.2 -- block-group population for the nine SAGIS receptor polygons (CEAR, 2026-10-08).
# v0.2: the v0.1 call returned a non-JSON body (the Census API answers some malformed or unreleased-vintage requests with
# an HTML page and HTTP 200). This version (a) tries vintages 2024, 2023, 2022 in turn, (b) prints the first 300 bytes of
# any non-JSON reply so the cause is visible, (c) uses the documented block-group hierarchy "for=block group:*&in=state:13
# county:051 tract:*" and (d) honours CENSUS_API_KEY if set. Output: met/polygon_population_v1.csv.
# Run from the repo root: conda activate geo && python tools/hh_acs_pull.py
import os, sys, requests, pandas as pd, geopandas as gpd
KEY = os.environ.get("CENSUS_API_KEY", "")
os.makedirs("met", exist_ok=True)
acs = None
for YEAR in (os.environ.get("ACS_YEAR"),) if os.environ.get("ACS_YEAR") else ("2024", "2023", "2022"):
    url = (f"https://api.census.gov/data/{YEAR}/acs/acs5?get=NAME,B01003_001E"
           f"&for=block%20group:*&in=state:13%20county:051%20tract:*" + (f"&key={KEY}" if KEY else ""))
    r = requests.get(url, timeout=120, headers={"User-Agent": "cear_8903/0.2"})
    ctype = r.headers.get("content-type", "")
    if r.status_code == 200 and "json" in ctype:
        rows = r.json(); acs = pd.DataFrame(rows[1:], columns=rows[0]); print(f"ACS {YEAR} 5-year: {len(acs)} block groups"); break
    print(f"ACS {YEAR}: HTTP {r.status_code}, content-type {ctype!r}; body starts: {r.text[:300]!r}")
if acs is None: sys.exit("no ACS vintage answered with JSON; set ACS_YEAR or CENSUS_API_KEY (free at api.census.gov/data/key_signup.html) and retry")
acs["GEOID"] = acs.state + acs.county + acs.tract + acs["block group"]
acs["pop"] = pd.to_numeric(acs.B01003_001E, errors="coerce"); acs.to_csv(f"met/acs_b01003_bg_chatham_{YEAR}.csv", index=False)
tig = f"https://www2.census.gov/geo/tiger/TIGER{YEAR}/BG/tl_{YEAR}_13_bg.zip"
zp = "met/tl_13_bg.zip"
if not os.path.exists(zp):
    z = requests.get(tig, timeout=600, headers={"User-Agent": "cear_8903/0.2"}); z.raise_for_status(); open(zp, "wb").write(z.content); print(f"TIGER {YEAR} BG: {len(z.content):,} B")
bg = gpd.read_file(f"zip://{zp}"); bg = bg[bg.COUNTYFP == "051"].merge(acs[["GEOID", "pop"]], on="GEOID", how="left").to_crs(26917)
poly = gpd.read_file("met/sagis_neighborhoods_hh.geojson").to_crs(26917)
name_col = next(c for c in poly.columns if poly[c].dtype == object and poly[c].astype(str).str.len().max() > 3)
bg["bg_area"] = bg.geometry.area
inter = gpd.overlay(poly[[name_col, "geometry"]], bg[["GEOID", "pop", "bg_area", "geometry"]], how="intersection")
inter["pop_part"] = inter["pop"] * inter.geometry.area / inter["bg_area"]
out = inter.groupby(name_col).agg(pop_areaweighted=("pop_part", "sum"), n_blockgroups_touched=("GEOID", "nunique")).reset_index()
out = out.merge(poly.assign(area_km2=poly.geometry.area / 1e6)[[name_col, "area_km2"]], on=name_col).rename(columns={name_col: "polygon"})
out["acs_vintage"] = YEAR; out.round(1).to_csv("met/polygon_population_v1.csv", index=False); print(out.round(1).to_string(index=False))
