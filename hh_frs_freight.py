"""hh_frs_freight.py v0.1.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23). v0.1.1 fixes two v0.1 faults TL's run exposed: facilities() received set(ids) and
called .get on it (dict passed through now); the selftest compared a 3-dp rounded distance at 1e-9 (1e-3). Purpose unchanged: the nine EPA FRS
Georgia files (open_data/frs/, 25--105 MB) read for the freight land use around the receptors -- NAICS 484 truck transportation, 493 warehousing,
488 support activities (488320 marine cargo handling, 488510 freight arrangement), 482/483 rail and water; SIC 42xx, 40xx, 44xx, 4731 -- joined to
the facility file (Chatham, Effingham, Bryan) and to coordinates through the program-id crosswalk to the GIS file. Outputs
met/frs_freight_facilities_v1.csv (one row per facility, distance and bearing to each receptor and the terminal) and met/frs_freight_density_v1.csv
(counts within 1/2/5 km and within each receptor's Garden City wedge). Chunked reads. Usage: python hh_frs_freight.py [--frs open_data/frs] [--selftest]
"""
import argparse, os, sys, numpy as np, pandas as pd
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
P = (32.1300, -81.1450); COUNTIES = {"CHATHAM", "EFFINGHAM", "BRYAN"}
NAICS_PREFIX = ("484", "493", "488", "482", "483"); SIC_PREFIX = ("421", "422", "401", "441", "442", "447", "473")
def haversine(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2)); a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * np.arcsin(np.sqrt(a))
def bearing(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2)); x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def read_codes(frs):
    ids = {}
    for fn, col, pref in (("GA_NAICS_FILE.CSV", "NAICS_CODE", NAICS_PREFIX), ("GA_SIC_FILE.CSV", "SIC_CODE", SIC_PREFIX)):
        p = os.path.join(frs, fn)
        if not os.path.exists(p): continue
        for ch in pd.read_csv(p, usecols=["REGISTRY_ID", col], dtype=str, chunksize=500_000):
            ch = ch.dropna(); m = ch[ch[col].str.startswith(pref)]
            for rid, code in zip(m.REGISTRY_ID, m[col]): ids.setdefault(rid, set()).add(f"{col[:5]}:{code}")
    return ids
def facilities(frs, ids):
    cols = ["REGISTRY_ID", "PRIMARY_NAME", "LOCATION_ADDRESS", "CITY_NAME", "COUNTY_NAME", "POSTAL_CODE", "CENSUS_BLOCK_CODE"]; out = []; keys = set(ids)
    for ch in pd.read_csv(os.path.join(frs, "GA_FACILITY_FILE.CSV"), usecols=cols, dtype=str, chunksize=200_000):
        m = ch[ch.REGISTRY_ID.isin(keys) & ch.COUNTY_NAME.fillna("").str.upper().isin(COUNTIES)]; out.append(m)
    F = pd.concat(out, ignore_index=True) if out else pd.DataFrame(columns=cols)
    F["codes"] = F.REGISTRY_ID.map(lambda r: ";".join(sorted(ids.get(r, set())))); return F
def coordinates(frs, reg):
    pid = {}
    for ch in pd.read_csv(os.path.join(frs, "GA_PROGRAM_FILE.CSV"), usecols=["PGM_SYS_ACRNM", "PGM_SYS_ID", "REGISTRY_ID"], dtype=str, chunksize=300_000):
        m = ch[ch.REGISTRY_ID.isin(reg)]
        for a, i, r in zip(m.PGM_SYS_ACRNM, m.PGM_SYS_ID, m.REGISTRY_ID): pid[(a, i)] = r
    rows = []
    for ch in pd.read_csv(os.path.join(frs, "GA_PROGRAM_GIS_FILE.CSV"), usecols=["PGM_SYS_ACRNM", "PGM_SYS_ID", "LATITUDE83", "LONGITUDE83"], dtype=str, chunksize=300_000):
        hit = [pid.get(k) for k in zip(ch.PGM_SYS_ACRNM, ch.PGM_SYS_ID)]; ch = ch.assign(REGISTRY_ID=hit).dropna(subset=["REGISTRY_ID"]); rows.append(ch)
    G = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["REGISTRY_ID", "LATITUDE83", "LONGITUDE83"])
    G["lat"] = pd.to_numeric(G.LATITUDE83, errors="coerce"); G["lon"] = pd.to_numeric(G.LONGITUDE83, errors="coerce")
    return G.dropna(subset=["lat", "lon"]).groupby("REGISTRY_ID")[["lat", "lon"]].median().reset_index()
def enrich(F):
    for s, (la, lo) in SITES.items(): F[f"km_{s}"] = haversine(la, lo, F.lat, F.lon).round(3); F[f"brg_{s}"] = bearing(la, lo, F.lat, F.lon).round(1)
    F["km_terminal"] = haversine(P[0], P[1], F.lat, F.lon).round(3); return F
def density(F):
    rows = []
    for s, (la, lo) in SITES.items():
        bP = bearing(la, lo, P[0], P[1]); inw = angdiff(F[f"brg_{s}"], bP) <= 30
        rows.append(dict(site=s, n_1km=int((F[f"km_{s}"] <= 1).sum()), n_2km=int((F[f"km_{s}"] <= 2).sum()), n_5km=int((F[f"km_{s}"] <= 5).sum()),
                         n_wedge_5km=int(((F[f"km_{s}"] <= 5) & inw).sum()), nearest_km=float(F[f"km_{s}"].min()) if len(F) else np.nan, bearing_to_terminal=round(float(bP), 1)))
    return pd.DataFrame(rows)
def main(a):
    ids = read_codes(a.frs); print(f"freight-coded registry ids in Georgia: {len(ids)}")
    F = facilities(a.frs, ids); print(f"in Chatham/Effingham/Bryan: {len(F)}")
    G = coordinates(a.frs, set(F.REGISTRY_ID)); F = F.merge(G, on="REGISTRY_ID", how="left"); print(f"with coordinates: {int(F.lat.notna().sum())}")
    F = enrich(F.dropna(subset=["lat", "lon"]).copy()); D = density(F); os.makedirs("met", exist_ok=True)
    F.sort_values("km_terminal").to_csv("met/frs_freight_facilities_v1.csv", index=False); D.to_csv("met/frs_freight_density_v1.csv", index=False)
    pd.set_option("display.width", 220); print(D.to_string(index=False)); print(F.sort_values("km_ogeecheeton")[["PRIMARY_NAME", "codes", "km_ogeecheeton", "brg_ogeecheeton", "km_terminal"]].head(15).to_string(index=False))
def selftest():
    F = pd.DataFrame(dict(REGISTRY_ID=["1", "2", "3"], PRIMARY_NAME=["A", "B", "C"], codes=["NAICS:484110", "NAICS:493110", "NAICS:488320"], lat=[32.0590, 32.1000, 32.1290], lon=[-81.1300, -81.1400, -81.1440]))
    F = enrich(F); D = density(F).set_index("site")
    assert abs(F.km_ogeecheeton.iloc[0] - haversine(32.058014, -81.12940, 32.0590, -81.1300)) < 1e-3 and F.km_ogeecheeton.iloc[0] < 0.2
    assert D.loc["ogeecheeton", "n_1km"] == 1 and D.loc["ogeecheeton", "n_5km"] == 2 and F.km_terminal.iloc[2] < 0.2
    assert 320 <= D.loc["ogeecheeton", "bearing_to_terminal"] <= 360 and D.loc["ogeecheeton", "n_wedge_5km"] >= 1
    ids = {"1": {"NAICS:484110"}}; Fx = pd.DataFrame(dict(REGISTRY_ID=["1", "9"])); Fx["codes"] = Fx.REGISTRY_ID.map(lambda r: ";".join(sorted(ids.get(r, set())))); assert list(Fx.codes) == ["NAICS:484110", ""]
    print("selftest ok: distances, wedge membership, density counts, codes join on a fixture")
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--frs", default="open_data/frs"); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    selftest() if a.selftest else main(a)
