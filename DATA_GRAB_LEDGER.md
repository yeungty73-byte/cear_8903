# DATA_GRAB_LEDGER.md — what is in hand, what is still to grab, and how (CEAR v1.0.12, 2026-10-10; item 5 amended v1.0.16, 2026-10-11)
Rule: public, keyless, scriptable sources are grabbed by TL locally and committed with sha256 (hh_dot_open_data.py pattern); nothing
is "known" until its file is in the repo. Google SKUs: 10,000 free events/SKU/month; our month-to-date use ~2%; the binding limit is
the Air Quality 30-day history horizon, not price.

## In hand (do not redo)
| asset | file(s) | span | status |
|---|---|---|---|
| Drakewell daily class/speed, 22 stations | tada_raw/drakewell/0000*.csv (local); met/tada_* | 2024-01-01..2026-10-05 | complete; 7 dead stations are history-only |
| KSAV hourly met (ISD) | met/ksav_hourly.csv, met/ksav_2008..2026.csv | 2008..2026-10 | complete |
| Receptor hourly PM2.5 + TEMPO + KSAV join | hh_hourly_v2.csv | 2025-06-01..2026-10-01, N=11,712 | frozen at data cut |
| AQS/AirNow reference PM2.5 (Savannah L&A) | aqs_chatham_pm25_2008_2025.csv, epa_pm25_2026.csv, airnow_* | 2008..2026 | complete to cut |
| AQS hourly partitions 42401/44201/61103/61104/88101 | met/aqs_hourly/h_*_2024..2026.csv.gz; daily 88101 1999-2026 in met/aqs_daily | wind to 2026-08-01, SO2/PM to 2026-09-01 | complete to AQS lag; re-pull November |
| FRA Form 71 current/historical, Form 57 (Chatham) | open_data/dot/ (local); met/fra_* | to 2026-08-21 revision | complete |
| Google Air Quality history, 7 points | met/gaq_hourly.csv (rolling) | 2026-09-10..10-11 | weekly Task Scheduler job |
| Google Routes v1 (96 calls) + Geocoding v1 | met/route_times_v1*.csv, met/route_roadnames_v1*.csv | 10-14/10-17 futures | rejected as Delta t; kept as provenance |
| HPMS Chatham | hpms_* | 2011..2024 | complete |
| GPA turn times (press) | cited: Jul 31/51, Aug 34/43 min | monthly | add Sep when published |
| PurpleAir east cluster 46383 / 113462 | C:\Users\TimothyLeung\purpleair\pa_46383_*, pa_113462_* ; met/east_* | 2020-01..2026-10 | complete; Bahati fails health from 2024-08 (v24); Victory dark 2022-08..2025-08 |

## To grab (public, no key) — in priority order
1. **KSAV 1-minute ASOS** (AERMINUTE input). IEM archive complete to 2026-10-09: https://mesonet.agron.iastate.edu/request/asos/1min.phtml
   station SAV, UTC, 2025-06-01..2026-10-01; or NCEI DSI-6405/6406 direct download. Unblocks: u*, L from 1-min winds (the indicted term in tab:refit).
2. **KCHS upper air** (AERMET): NWS/NOAA IGRA2 soundings for 72208 Charleston, 2025-06..2026-10. Unblocks: mixing height; completes AERMET-grade inputs.
3. **NLCD 2021 land cover tiles, Chatham** (AERSURFACE z0): MRLC viewer clip. Unblocks: sector roughness in tools/hh_dispersion.py; row in tab:localstatus.
4. **GPA By-the-Numbers monthly TEU** (through Sep 2026): https://gaports.com/sales/by-the-numbers/ — monthly dose variable alongside turn times.
5. **GDOT PI 0006328 concept/design-traffic forecast** (Brampton Road Connector) — the official diversion comparator for the MDM null.
   Located 2026-10-11 on GDOT GeoPI (https://www.dot.ga.gov/applications/geopi/Pages/Dashboard.aspx?ProjectID=0006328): project documents
   0006328_CR_MAR2015.pdf, 0006328_LD_MAR2017.pdf, 0006328_LDAffidavit_APR2017.pdf, 0006328_REVCR_MAR2020.pdf (SharePoint download handler links
   on the page) and the PIOH welcome package at mydocs.dot.ga.gov/PublicOutreach/0006328/PDF/0006328_PIOH_WelcomePackage.pdf. The page also
   states Project Status 'Under Construction', 99.62% complete, Work Completion Date blank, contractor Scott Bridge Company. The connector
   cannot fetch GDOT's download handler; TL downloads the four PDFs and commits them to open_data/gdot/ with sha256 (events/openings_v1.csv rows).
6. **Google Air Quality** re-pull on/after 2026-11-03 (25 d), then every 25 d; **Routes v2** once the four real via points are filled (filled-3.json holds dummies); repeat mid-Nov and mid-Jan for the post/post reassessment; Geocoding on v2.
7. **Road-opening footprints** for Brampton (traffic-opening release) and the second road (name owed): GDOT press, GPA Anchor Age, SMN/WSAV/WTOC/WJCL, Wayback snapshots, 511GA event archive, Street View capture dates. Not reachable from the Space's academic search index.

## Answered from documentation (no data needed)
- *Regulatory standing of the drop*: none, by construction. 40 CFR 58 App. C s2.1 — NAAQS comparisons require FRM/FEM monitors; PurpleAir units are low-cost sensors, not FRM/FEM; SPM data from other methods "may be submitted" to AQS but do not carry NAAQS standing. What the finding can do: support a request under s58.10 (annual network plan) for a west-side SLAMS/SPM site — the ask already in sec:purpose (i). Status line for S4 "regulatory standing": closed as documented, not open.
- *Cause of the drop*: not answerable from documentation; it is the identification question (S4) and the ledger in PAPER_PLAN_v1 s2.5 lists the datasets that move it (gate series, connector count, AERMET inputs).

## Owed by requests (clocks in tab:pending)
GPA R002587 (gate counts/turn times), R002588 (dictionaries), GA EPD 2026 reference series, CEAR street list / outage log / HH polygons.
