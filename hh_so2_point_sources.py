"""hh_so2_point_sources.py v0.1 -- 2026-10-12 CEAR v1.0.17. Which permitted SO2 sources sit on the 5-45 deg bearing from AQS 1002?
The NWR / bearing scripts place a persistent SO2 source at bearing 5-45 deg from 1002 (32.090779 N, 81.130222 W; AQS objective for its SO2
monitor is 'SOURCE ORIENTED'), ceasing 2025-10. This script does Henry et al. (2009) Table 2 for Savannah: every point source in the EPA
National Emissions Inventory with SO2 emissions, its distance and azimuth from 1002 (and from the three receptors), sorted by azimuth.
Input: one or more CSVs in open_data/nei/ downloaded by TL from the EPA NEI data retrieval tool (facility-level, point sources, state GA,
pollutant SO2 -- the 2020 NEI and the latest available year; the tool is free and needs no key). Column names differ between NEI years;
the loader matches them case-insensitively on these candidates:
  lat: site latitude | latitude | lat        lon: site longitude | longitude | lon        name: site name | facility name | eis facility id
  pollutant: pollutant code | pollutant desc | pollutant        emissions: total emissions | emissions (tons) | emissions
  year: inventory year | year        naics/sector: naics description | sector | scc description (kept if present)
Output: met/nei_so2_sources_v1.csv (facility, year, tons SO2, distance km and azimuth from 1002, og, wv, hh; flag in_nne = 5 <= az_1002 <= 45
and dist <= 15 km), and a printed shortlist. Reading rule: a facility is a candidate for the NWR peak only if it lies inside the sector AND
its emissions are within an order of magnitude of the largest in-sector source; the dated stop (2025-10) then needs a document (permit,
closure, fuel switch) with a URL before the facility is named in the TeX (rule v26).
Usage: python hh_so2_point_sources.py [open_data/nei] | python hh_so2_point_sources.py selftest
"""
import os, sys, glob, numpy as np, pandas as pd
SITES = {"1002": (32.090779, -81.130222), "og": (32.058014, -81.12940), "wv": (32.088720, -81.14223), "hh": (32.090885, -81.12134)}
CAND = {"lat": ["site latitude", "latitude", "lat"], "lon": ["site longitude", "longitude", "lon", "long"],
        "name": ["site name", "facility name", "facility", "eis facility id"], "pollutant": ["pollutant code", "pollutant desc", "pollutant", "pollutant description"],
        "emissions": ["total emissions", "emissions (tons)", "emissions", "total emissions (tons)"], "year": ["inventory year", "year", "nei year"],
        "sector": ["naics description", "sector", "eis sector", "scc description", "facility type"]}
def bearing_km(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2); dl = np.radians(lon2 - lon1)
    x = np.sin(dl) * np.cos(p2); y = np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl)
    az = (np.degrees(np.arctan2(x, y)) + 360) % 360
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return az, 2 * 6371.0 * np.arcsin(np.sqrt(a))
def pick(cols, keys):
    low = {c.lower().strip(): c for c in cols}
    for k in keys:
        if k in low: return low[k]
    return None
def load(folder):
    frames = []
    for f in sorted(glob.glob(os.path.join(folder, "*.csv"))):
        d = pd.read_csv(f, low_memory=False); m = {k: pick(d.columns, v) for k, v in CAND.items()}
        if not (m["lat"] and m["lon"] and m["emissions"]): print("skip (no lat/lon/emissions):", f); continue
        out = pd.DataFrame({"facility": d[m["name"]] if m["name"] else "", "lat": pd.to_numeric(d[m["lat"]], errors="coerce"), "lon": pd.to_numeric(d[m["lon"]], errors="coerce"),
                            "tons_so2": pd.to_numeric(d[m["emissions"]], errors="coerce"), "pollutant": d[m["pollutant"]].astype(str) if m["pollutant"] else "SO2",
                            "year": d[m["year"]] if m["year"] else os.path.basename(f), "sector": d[m["sector"]] if m["sector"] else "", "source_file": os.path.basename(f)})
        out = out[out.pollutant.str.upper().str.contains("SO2|SULFUR DIOXIDE|42401", regex=True)]
        frames.append(out)
    if not frames: sys.exit("no usable CSV in " + folder + " -- download NEI facility-level SO2 for GA into it")
    return pd.concat(frames, ignore_index=True).dropna(subset=["lat", "lon"])
def table(F):
    for s, (la, lo) in SITES.items():
        az, km = bearing_km(la, lo, F.lat.values, F.lon.values); F[f"az_{s}"] = az.round(1); F[f"km_{s}"] = km.round(2)
    F["in_nne_1002"] = (F.az_1002 >= 5) & (F.az_1002 <= 45) & (F.km_1002 <= 15)
    F = F.groupby(["facility", "year", "sector", "lat", "lon"], as_index=False).agg(tons_so2=("tons_so2", "sum"), az_1002=("az_1002", "first"), km_1002=("km_1002", "first"),
          az_og=("az_og", "first"), km_og=("km_og", "first"), az_wv=("az_wv", "first"), km_wv=("km_wv", "first"), az_hh=("az_hh", "first"), km_hh=("km_hh", "first"), in_nne_1002=("in_nne_1002", "first"))
    return F.sort_values(["in_nne_1002", "tons_so2"], ascending=[False, False])
def main(folder="open_data/nei"):
    F = table(load(folder)); os.makedirs("met", exist_ok=True); F.to_csv("met/nei_so2_sources_v1.csv", index=False)
    pd.set_option("display.width", 220); near = F[F.km_1002 <= 15]
    print("== SO2 point sources within 15 km of 1002, by azimuth (Henry 2009 Table 2 form)"); print(near.sort_values("az_1002")[["facility", "year", "sector", "tons_so2", "km_1002", "az_1002", "az_og", "az_wv", "in_nne_1002"]].to_string(index=False))
    print("\nin the 5-45 deg sector:", int(F.in_nne_1002.sum()), "facility-years; largest:", F[F.in_nne_1002].head(3)[["facility", "year", "tons_so2", "km_1002", "az_1002"]].to_dict("records"))
def selftest():
    import tempfile; td = tempfile.mkdtemp(); os.makedirs(os.path.join(td, "nei"))
    la, lo = SITES["1002"]; dn = 4 / 110.57; de = 2 / (111.32 * np.cos(np.radians(la)))     # a plant 4 km N, 2 km E -> az ~27, 4.5 km
    pd.DataFrame({"Site Name": ["Plant A", "Plant B", "Plant A"], "Site Latitude": [la + dn, la - dn, la + dn], "Site Longitude": [lo + de, lo - de, lo + de],
                  "Pollutant Code": ["SO2", "SO2", "NOX"], "Total Emissions": [250.0, 900.0, 50.0], "Inventory Year": [2020, 2020, 2020], "NAICS Description": ["Paper mills", "Electric power", "Paper mills"]}).to_csv(os.path.join(td, "nei", "ga.csv"), index=False)
    F = table(load(os.path.join(td, "nei"))); a = F[F.facility == "Plant A"].iloc[0]
    assert 20 < a.az_1002 < 35 and 4 < a.km_1002 < 5 and a.in_nne_1002 and len(F) == 2 and not F[F.facility == "Plant B"].in_nne_1002.iloc[0], F
    print("selftest ok: NOX row dropped; Plant A at az", a.az_1002, "km", a.km_1002, "flagged in_nne; Plant B (SSW) not")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main(sys.argv[1] if len(sys.argv) > 1 else "open_data/nei")
