r"""hh_nei_echo_pull.py v0.4 -- 2026-10-12 CEAR v1.0.18. As v0.3 (EIS acronym, FRS Georgia coordinates), plus the output now carries the
columns hh_so2_point_sources.py's loader matches exactly: `emissions` in short tons (ANNUAL_EMISSION is reported in pounds; /2000),
`pollutant`, `year`, `sector`, `latitude`, `longitude`, `facility`. Reads only from disk: open_data/echo/POLL_RPT_COMBINED_EMISSIONS.zip and
open_data/frs/state_combined_ga.zip. Then:  python hh_so2_point_sources.py
"""
import os, zipfile, pandas as pd
def zip_csv(path, pick):
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if pick(n.lower())]; assert names, (path, z.namelist()[:20])
        with z.open(names[0]) as f: return pd.read_csv(f, dtype=str, low_memory=False, encoding_errors="ignore")
def main():
    em = zip_csv("open_data/echo/POLL_RPT_COMBINED_EMISSIONS.zip", lambda n: n.endswith(".csv"))
    em = em[em.PGM_SYS_ACRNM.str.upper().isin(["EIS", "NEI"]) & em.POLLUTANT_NAME.str.upper().str.contains(r"SUL(?:F|PH)UR DIOXIDE|\bSO2\b", regex=True, na=False)]
    frs = zip_csv("open_data/frs/state_combined_ga.zip", lambda n: "facility_file" in n)
    try:
        na = zip_csv("open_data/frs/state_combined_ga.zip", lambda n: "naics_file" in n); naics = na.groupby("REGISTRY_ID")["NAICS_CODE"].first()
    except Exception: naics = pd.Series(dtype=str)
    m = em.merge(frs[["REGISTRY_ID", "PRIMARY_NAME", "LATITUDE83", "LONGITUDE83", "COUNTY_NAME"]], on="REGISTRY_ID", how="inner")
    lbs = pd.to_numeric(m.ANNUAL_EMISSION, errors="coerce"); tons = lbs.where(~m.UNIT_OF_MEASURE.str.upper().str.startswith("POUND", na=False), lbs) / 2000.0
    out = pd.DataFrame({"facility": m.PRIMARY_NAME, "latitude": pd.to_numeric(m.LATITUDE83, errors="coerce"), "longitude": pd.to_numeric(m.LONGITUDE83, errors="coerce"),
                        "pollutant": "Sulfur Dioxide", "emissions": tons.round(3), "year": m.REPORTING_YEAR, "sector": m.REGISTRY_ID.map(naics).fillna(""),
                        "county": m.COUNTY_NAME, "registry_id": m.REGISTRY_ID}).dropna(subset=["latitude", "longitude"])
    os.makedirs("open_data/nei", exist_ok=True); out.to_csv("open_data/nei/echo_nei_so2_ga.csv", index=False)
    print(len(out), "GA facility-years (tons);", (out.county.str.upper() == "CHATHAM").sum(), "Chatham rows")
if __name__ == "__main__": main()
