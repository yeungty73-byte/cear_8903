# tools/hh_acs_pull.py v0.1 -- block-group population for the nine SAGIS receptor polygons (CEAR, 2026-10-08).
# Pulls ACS 5-year B01003_001E (total population) for every block group in Chatham County, GA (state 13, county 051)
# from the Census API (no key needed below 500 requests/day; set CENSUS_API_KEY to raise the limit), downloads the
# TIGER/Line 2024 block-group shapefile for Georgia, and area-weights population into met/sagis_neighborhoods_hh.geojson.
# Output: met/polygon_population_v1.csv (polygon, area_km2, pop_areaweighted, n_blockgroups_touched).
# Not run in the assistant sandbox (no network). Run: conda activate geo && python tools/hh_acs_pull.py
import os, io, zipfile, json, requests, pandas as pd, geopandas as gpd
YEAR = os.environ.get("ACS_YEAR", "2024"); KEY = os.environ.get("CENSUS_API_KEY", "")
os.makedirs("met", exist_ok=True)
url = f"https://api.census.gov/data/{YEAR}/acs/acs5?get=NAME,B01003_001E&for=block%20group:*&in=state:13%20county:051" + (f"&key={KEY}" if KEY else "")
r = requests.get(url, timeout=120); r.raise_for_status(); rows = r.json()
acs = pd.DataFrame(rows[1:], columns=rows[0]); acs["GEOID"] = acs.state + acs.county + acs.tract + acs["block group"]
acs["pop"] = pd.to_numeric(acs.B01003_001E, errors="coerce"); acs.to_csv(f"met/acs_b01003_bg_chatham_{YEAR}.csv", index=False)
tig = f"https://www2.census.gov/geo/tiger/TIGER{YEAR}/BG/tl_{YEAR}_13_bg.zip"
z = requests.get(tig, timeout=300); z.raise_for_status(); open("met/tl_13_bg.zip", "wb").write(z.content)
bg = gpd.read_file("zip://met/tl_13_bg.zip"); bg = bg[bg.COUNTYFP == "051"].merge(acs[["GEOID", "pop"]], on="GEOID", how="left").to_crs(26917)
poly = gpd.read_file("met/sagis_neighborhoods_hh.geojson").to_crs(26917)
name_col = next(c for c in poly.columns if poly[c].dtype == object and poly[c].str.len().max() > 3)
bg["bg_area"] = bg.geometry.area
inter = gpd.overlay(poly[[name_col, "geometry"]], bg[["GEOID", "pop", "bg_area", "geometry"]], how="intersection")
inter["pop_part"] = inter["pop"] * inter.geometry.area / inter["bg_area"]
out = inter.groupby(name_col).agg(pop_areaweighted=("pop_part", "sum"), n_blockgroups_touched=("GEOID", "nunique")).reset_index()
out = out.merge(poly.assign(area_km2=poly.geometry.area / 1e6)[[name_col, "area_km2"]], on=name_col).rename(columns={name_col: "polygon"})
out.round(1).to_csv("met/polygon_population_v1.csv", index=False); print(out.round(1).to_string(index=False))
