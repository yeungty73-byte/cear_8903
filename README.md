# cear_8903 — Trucking and air quality in Harambee House / CFEJ neighbourhoods (Savannah, GA)

CS 8903 (Georgia Tech OMSCS, Fall 2026) with the CEAR Hub and Harambee House / Citizens for Environmental Justice
(HH/CFEJ). Question: how port-truck traffic and air quality change (or persist) in **Hudson Hill, West Savannah,
Woodville and Ogeecheeton** around the **Brampton Road Connector**, opened to port trucks **15 July 2026**
(an earlier 2019 placeholder date is wrong; anything built on it is archived).

## Layout (repo = code + small derived tables; raw data off-repo)

| Path | What |
|---|---|
| `hpms_panel_v11.py` | HPMS Chatham traffic panel 2011–2024 (class 1–5 + Federal-aid universe, crosswalked series, default/flat-AADT imputation, year factors) |
| `hpms_truck_probe.py` | Truck-AADT (single-unit / combination) coverage by year, NHS split, corridors |
| `hpms_xwalk_geo.py`, `hpms_fetch_bts.py` | Spatial crosswalk 2018↔2020/2022 with BTS HPMS geodatabases |
| `aqs_clean.py`, `airq_pull.py`, `airq/` | EPA AQS daily (PM2.5, PM10, O3, SO2) + AirNow; App. N/U/T completeness; T640 method handling |
| `sat_batch.py`, `sat_tempo/`, `sat_tropomi/` | TEMPO NO2 L3 V04 + TROPOMI NO2 L2 via NASA Harmony subsetting; QA-screened pixels; collocation |
| `ksav_pull.py`, `met/` | KSAV hourly ASOS 2008–present (Iowa Environmental Mesonet) |
| `purpleair_pull.py`, `purpleair/` | PurpleAir hourly PM2.5 (cf_1/atm A+B, RH, T) for Chatham-box sensors |
| `ga511_poll.py`, `ga511/` | 511GA events + message signs every 5 min (Windows Task Scheduler "GA511 poll") |
| `inventory.py`, `migrate.py`, `repo_prep.py` | Workspace inventory, C:→E: migration, repo refresh + secret scan |

Off-repo archive `E:\cear_8903`: `raw\` (BTS GDBs, state shapefiles/zips), `archive\` (panel v4–v10, earlier-chat
pipeline), `docs\mpc_pdfs\`, `active\` (backup). Satellite raw subsets (`sat_*/raw/`) excluded; re-create with `sat_batch.py`.

## Credentials (never committed)

Env vars (setx / HKCU registry): `GA511_KEY`, `AIRNOW_KEY`, `AQS_EMAIL`, `AQS_KEY`, `PURPLEAIR_READ_KEY`, optional
`EARTHDATA_TOKEN` (else `~/_netrc`). Earthdata: Copernicus Sentinel EULA accepted, NASA GES DISC DATA ARCHIVE authorized.

## Sensors and stations

PurpleAir (public, outdoor): Ogeecheeton--02 (55353), Hudson Hill Monitor #4 (177899), Woodville Monitor #1 (176259),
background Tybee (203179); also Bahati (46383), Victory (113462), South Effingham HS (181781), Frossard/Priests Landing
(184105). **No public West Savannah sensor** — ask HH/CEAR. AQS: L&A (1002: PM2.5 T640 POC 23/736 → POC 3/636, SO2),
E. President (0021: O3, SO2), Mercer (0091, to Jun 2019). No NO2/CO monitors in the box. KSAV = SAV (GA_ASOS).

## Key decisions so far

- **HPMS** (FHWA Field Manual governs): Federal-aid universe = F_SYSTEM 1–5 + urban minor collectors; SR 307
  (Dean Forest Rd / Bourne Ave) is F_SYSTEM 6 from 2018; placeholder AADT flagged/imputed with year factors (2020 = 0.910).
  Class-1 VMT 2017→2020 −10.7%. 2022→2024 mileage gain is reclassification. SR 17 2020 jump = Jimmy DeLoach Pkwy relabel.
  Truck AADT is a partial-extent item (NHS + sample): 100% on NHS 2018+, patchy off-NHS → keep with coverage flags.
  SR 307 combination trucks +78% 2017→2024 (AADT +9.5%); 2018 truck values sit on the placeholder AADT.
- **AQS**: exclude T640 method 236/238; L&A ~0.48 µg/m³ step at Nov 2017 (88502 → T640).
- **Satellites**: TEMPO flag 0, cloud < 0.2, SZA < 70°; TROPOMI qa > 0.75. Collocated TEMPO/TROPOMI ≈ 1.44 — use each
  within itself. TROPOMI mixes processor 02.08.00 / 02.09.01 — test for a step.

## Open items

1. Finish TEMPO + TROPOMI 2025-06 → 2026-09; then TROPOMI baseline 2019-08 → 2025.
2. NPMRDS: Research DSA + RITIS account submitted 2 Oct 2026 (follow up npmrds@ritis.org if no reply by 6 Oct).
3. GDOT TADA moved to GEOCOUNTS (station layer 404 on 2 Oct); contact Eric Conklin (GDOT Office of Transportation Data).
4. Truck panel (NHS-consistent, coverage-flagged); hourly join PurpleAir × AQS × KSAV wind × TEMPO for the four areas.
5. West Savannah sensor; HH/CEAR private sensors / read keys.
