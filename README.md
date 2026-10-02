# cear_8903 — Trucking and air quality in Harambee House / CFEJ neighbourhoods (Savannah, GA)

CS 8903 special problem (Georgia Tech OMSCS, Fall 2026), working with the CEAR Hub and Harambee House / Citizens
for Environmental Justice (HH/CFEJ). Question: how do port-truck traffic patterns and air quality in HH/CFEJ areas
change (or persist) around the **Brampton Road Connector**, which GDOT opened to port truck traffic on
**15 July 2026** (not 2019 — an earlier placeholder date is wrong; anything built on it is archived).

## Layout (this repo = code + small derived tables; raw data lives off-repo)

| Path | What |
|---|---|
| `hpms_panel_v11.py` | HPMS Chatham traffic panel 2011–2024 (class 1–5 + Federal-aid universe, crosswalked series, default/flat-AADT imputation with year factors) |
| `hpms_xwalk_geo.py`, `hpms_fetch_bts.py` | Spatial crosswalk 2018↔2020/2022 using BTS HPMS geodatabases; fetcher for the BTS GDBs |
| `aqs_clean.py`, `airq_pull.py`, `airq/` | EPA AQS daily (PM2.5, PM10, O3, SO2) + AirNow; one row per site-pollutant-day, App. N/U/T completeness |
| `sat_batch.py`, `sat_tempo/`, `sat_tropomi/` | TEMPO NO2 L3 V04 and TROPOMI NO2 L2 via NASA Harmony bbox subsetting, QA-screened pixels, daily summaries, TEMPO–TROPOMI collocation |
| `ga511_poll.py`, `ga511/` | 511GA events + message-sign poller (travel times parsed) |
| `hpms_chatham_*.csv/.gpkg`, `hpms_geo_*.gpkg` | Chatham County HPMS extracts used by the panel |
| `inventory.py`, `migrate.py` | Workspace inventory / migration tooling |

Off-repo (local archive `E:\cear_8903`): `raw\` (BTS HPMS GDBs, state shapefiles/zips), `archive\` (superseded
panel versions v4–v10 and earlier-chat pipeline), `docs\mpc_pdfs\` (MPC planning PDFs), `active\` (backup copy).
Satellite raw subsets (`sat_*/raw/`) are excluded; re-create with `sat_batch.py`.

## Credentials (never committed)

Scripts read keys from environment variables (or the Windows user registry where `setx` stores them):
`GA511_KEY`, `AIRNOW_KEY`, `AQS_EMAIL`, `AQS_KEY`, optional `EARTHDATA_TOKEN` (Earthdata login otherwise via
`~/_netrc`). Accept the Copernicus Sentinel EULA and authorize the NASA GES DISC DATA ARCHIVE app in Earthdata Login.

## Key decisions so far (see script headers for sources)

- **HPMS**: FHWA Field Manual governs. Federal-aid universe = F_SYSTEM 1–5 + urban minor collectors
  (23 USC 101(a)(6)); SR 307 (Dean Forest Rd / Bourne Ave — the LOS-F truck corridor) is F_SYSTEM 6 from 2018.
  Placeholder AADT (single value on a whole route, e.g. SR 307 1,585 in 2018) is flagged and imputed; imputed AADT
  is scaled by a year factor (counted/interpolated) — 2020 factor 0.910. Class-1 VMT 2017→2020: −10.7%.
  2022→2024 mileage gain is functional-class reclassification (fixed-2022 network +0.01 mi).
  **Truck AADT (`aadt_combination`, `aadt_single_unit`) not yet in the panel — next HPMS step.**
- **AQS**: no NO2/CO monitors in the Chatham box. T640 PM2.5: exclude method 236/238, use 736 (EPA-aligned,
  2017–Jul 2023) then 636 (EPA 2024 notice). L&A has a ~0.48 µg/m³ method step at Nov 2017 (88502 → T640).
  SO2 drop 2014→2015 is not the Oct-2013 method change (009→060); ship-fuel-rule link is a hypothesis.
- **Satellites**: TEMPO QA = flag 0, cloud < 0.2, SZA < 70°; TROPOMI qa_value > 0.75. Collocated TEMPO/TROPOMI
  ratio ≈ 1.44 (r ≈ 0.52), consistent with documented opposite biases — use each product within itself; do not
  splice. TEMPO is the main before/after instrument (Jul–Sep 2025 vs Jul–Sep 2026).

## Open items

1. Pull TEMPO + TROPOMI for 2025-06-01 → present (before/after window), then TROPOMI baseline 2019-08 → 2025.
2. Schedule `ga511_poll.py --once` every 5 min (Task Scheduler) — not running since 2026-10-01 21:06 UTC.
3. Add HPMS truck AADT to the panel; corridor focus: SR 307, SR 25/US 17, I-516, SR 21, Jimmy DeLoach Pkwy.
4. HH/CFEJ / CEAR PurpleAir sensor locations and data (pending from partners).
