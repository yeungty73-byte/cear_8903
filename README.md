# cear_8903 — Trucking and air quality in Harambee House / CFEJ neighbourhoods (Savannah, GA)

CS 8903 (Georgia Tech OMSCS, Fall 2026) with the CEAR Hub and Harambee House / Citizens for Environmental Justice
(HH/CFEJ). Question: how port-truck traffic and air quality change (or persist) in **Hudson Hill, West Savannah,
Woodville and Ogeecheeton** around the **Brampton Road Connector**, opened to port trucks **15 July 2026**
(an earlier 2019 placeholder date is wrong; anything built on it is archived).

## Preliminary report (prelim v7.19, data cut 2026-10-01)

`hh_preliminary_analysis.tex` -> `hh_preliminary_analysis.pdf`. Port-sector PM2.5 at Ogeecheeton fell 0.6-1.3 ug/m3 after opening
(P(delta<0) >= 0.98 under Driscoll-Kraay errors; range = annual-matched to season-matched estimate). Woodville is open
(clears zero on the log scale, not its placebo range). Hudson Hill is null (no pre-opening baseline). The TEMPO NO2 excess under
flow from the terminal is corridor-scale, not gate-local. Section 7.4 verifies the model and identification assumptions
(C1-C10: bootstrap normality, DLM inputs, log refit, placebo-in-time, season matching, wind-speed specificity, Tybee
negative control, positivity, leave-one-month-out, prior sensitivity). Table 'Admissible statements' lists what can be said now.

| Path | What |
|---|---|
| `hh_hourly_join.py` -> `hh_hourly_v2.csv` | hourly state: PurpleAir (EPA QC + US-wide correction), KSAV wind, TEMPO at each receptor cell, Tybee background, HMS smoke, windows |
| `hh_model.py` | site model (hour x month FE, 13x3x3 sector-speed-stability lookup, regional term xi in {none, Tybee, mean of the other three sites}), CR1 by day, pooling; TEMPO placebo points |
| `hh_sensitivity.py` | DLM step/ramp (7.1), Gneiting covariance + Driscoll-Kraay SE (7.2), NO2 analogue (7.3) |
| `hh_clt_diagnostics.py` | day-block bootstrap of delta_s (B=10,000), daily FWL input diagnostics, pooling inputs (7.4 C1-C2) |
| `hh_figures.py`, `hh_map.py` | the five report figures with figure-wide text-overlap QA (see below) |
| `hh_refresh.py` | monthly refresh: AirNow, 511GA, satellite pulls -> panel -> model -> sensitivities -> figures -> Dropbox mirror |
| `hh_*_v2.csv`, `hh_hac_se_v1.csv`, `hh_no2_model_v1.csv`, `hh_clt_*.csv` | small result tables cited in the report |
| `DATA_REQUESTS.md` | GDOT OTD open records, GPA R002587-100226 / R002588-100226, GA EPD, CEAR asks; response clocks 2026-10-07 |
| `REFERENCES_TO_GET.md`, `companion_review.bib` | literature in hand / to get, with verification status |

Palette 20 (Denim): indigo 2B3F7A structure and web links, rust 9C3B1E estimand/threats/repository links, sage 4A6B3A meteorology,
orchid 93286B satellite and cost. In the PDF, rust monospace file names link to this repository.

## Figures and layout QA

`hh_map.py` (Fig. 1, study geography on Esri imagery) and `hh_figures.py` (field, rose, ladder, DLM) share one QA routine: every
text artist is tested against every other text artist in the figure (text boxes only; arrow extents excluded) and against the
canvas; any overlap > 4 px^2 fails. Labels tagged `gid="movable"` are nudged through a spiral of offsets until clear; titles, ticks
and legends are never moved. `hh_figures.py` withholds a failing figure; `hh_map.py` writes it as `fig_map_QAFAIL.*` instead.
Current state: all five figures pass (0 violations).

## Layout (repo = code + small derived tables; raw data off-repo)

| Path | What |
|---|---|
| `hpms_panel_v11.py` | HPMS Chatham traffic panel 2011–2024 (class 1–5 + Federal-aid universe, crosswalked series, default/flat-AADT imputation, year factors) |
| `hpms_truck_probe.py` | Truck-AADT (single-unit / combination) coverage by year, NHS split, corridors |
| `hpms_xwalk_geo.py`, `hpms_fetch_bts.py` | Spatial crosswalk 2018↔2020/2022 with BTS HPMS geodatabases |
| `aqs_clean.py`, `airq_pull.py`, `airq_pull_airnow_block.py`, `airq/` | EPA AQS daily (PM2.5, PM10, O3, SO2) + AirNow; App. N/U/T completeness; T640 method handling; standalone AirNow block pull |
| `sat_batch.py`, `sat_tempo/`, `sat_tropomi/` | TEMPO NO2 L3 V04 + TROPOMI NO2 L2 via NASA Harmony subsetting; QA-screened pixels; collocation |
| `ksav_pull.py`, `met/` | KSAV hourly ASOS 2008–present (Iowa Environmental Mesonet) |
| `purpleair_pull.py`, `purpleair/` | PurpleAir hourly PM2.5 (cf_1/atm A+B, RH, T) for Chatham-box sensors |
| `ga511_poll.py`, `ga511/` | 511GA events + message signs every 5 min (Windows Task Scheduler "GA511 poll") |
| `hms_smoke.py`, `events/` | NOAA HMS smoke polygons -> smoke days |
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
- **Site model**: Tybee enters as a covariate, not a subtraction (A3 fails: Tybee is downwind of the urban plume on port-sector
  hours). xi = loo is the mean anomaly of the other three sites, Tybee included (code is authoritative; report wording follows it).
  Hourly law is non-Gaussian; inference is day-clustered (CR1) and Driscoll-Kraay; normality is assumed only for aggregates.
- **Reference**: all four PurpleAir units shift together vs L&A in post26 -> level shift, cancels in the DiD; absolute levels not quoted.

## Open items

1. Open-records clocks lapse 2026-10-07 (GDOT OTD counts; GPA R002587/R002588; GA EPD). CEAR asks (Morano, Clark) informal.
2. Owed locally: Student-t DLM observation density (C2), wild cluster bootstrap by day, weighted TEMPO decay fit, sea-breeze /
   roughness covariates. Table ref / hh_refbias count mismatch (78/63 vs 79/64) and Woodville 2026-10 coverage 0.50 to reconcile.
3. TROPOMI processor-version covariate once `sat_tropomi.csv` carries `date_local, version`.
4. NPMRDS: Research DSA + RITIS account submitted 2 Oct 2026 (follow up npmrds@ritis.org if no reply by 6 Oct).
5. West Savannah sensor; HH/CEAR private sensors / read keys. Key-informant round under GT SCoRE principles.
6. Housekeeping: append `gitignore_additions.txt` / `gitattributes_additions.txt` to `.gitignore` / `.gitattributes`, untrack
   `*.aux/.log/.out/.toc` and `fig_map_QAFAIL.*`, then delete the two `*_additions.txt` files.
