# Terrain / sector pass, 2026-10-08 (CEAR v1.0.7) — `met/` notes

Inputs: hh_hourly_v2.csv (data cut 2026-10-01), ksav_hourly.csv (2008-01-01→2026-10-02), aqs_chatham_pm25_2008_2025.csv, epa_pm25_2026.csv (L&A to 2026-07-31), site_terrain_10m.csv and site_elevation_epqs.csv at the hh_map.py receptor coordinates (patch_terrain_sites.py applied 2026-10-08 12:20 CDT).
Script: tools/hh_terrain_sector_pass.py. All tables below are descriptive; none changes a Table 31 status.

## 1. Weekday / weekend (reply to R. Oakley, Drakewell)
hh_weekday_weekend_v1.csv, hh_dayofweek_profile_v1.csv. Day-level means, HMS smoke days excluded.
- L&A reference, 24-h PM2.5, 2017-2025: weekday 8.91, weekend 8.02 µg/m³ (Δ −0.89, t −5.6); 2022-25 Δ −1.21; 2026 to date Δ −1.05 (t −1.6).
- PurpleAir og −0.58, wv −0.68, ty −0.19, hh +0.17 (wide intervals; 16 months).
- TEMPO NO2 column: hh −28%, wv −28%, og −20%, ty −7%. Mon→Fri rise at hh 2.75→3.18, Sat 2.27, Sun 2.07 (×1e15 molec/cm²).
Reading: NO2 carries the weekly traffic cycle; PM2.5 carries a regional component that does not.

## 2. Terrain at the receptors, and the stable-night / drainage indicator
Corrected terrain (3DEP 10 m, EPQS spot heights, NAVD88): og 6.14 m (EPQS 6.18), hh 5.50 (5.51), wv 5.27 (5.26), ty 3.66 (3.67). Slope within 1 km 1.26–1.45°; relief within 1 km 15–21 m, within 3 km 29–43 m; downhill aspect of the 1 km gradient og 66°, hh 67°, wv 227°, i.e. og and hh fall toward the ENE (the river), wv toward the SW.
The earlier reading that Hudson Hill sat 3.5–4.4 m below the other receptors was an artefact of the from-memory coordinates (1.28 m at a point 900 m away); at the true sensor the three west-side receptors are within 0.9 m of one another. The drainage-position hypothesis for Hudson Hill is withdrawn; terrain enters the model only through relief as a mixing-height floor and through the downslope-direction cell below.
D_t = solar elevation < 0, u < 2 m/s, Turner E–F: 15.3% of smoke-free hours (ctrl25 16.4, pre26 13.8, post26 17.1%). hh_drainage_indicator_v1.csv, hh_drainage_by_window_v1.csv (both recomputed at the corrected aspects).
- Mean anomaly on D hours: og +0.56 (n 1,712), wv +0.89 (1,552), hh +0.01 (437).
- D & wind from the downslope direction (±45°): og +0.85 (227 h, se 1.08), hh +0.14 (98 h), wv −0.03 (121 h); D & other directions: og +0.52, hh −0.02, wv +0.97. No downslope signal is resolvable at these counts.
- Port-sector & D, ctrl25→post26: og +2.35→−1.95, wv +2.43→−1.63 (34–51 h per cell); port & not-D: +1.79→−0.86, +1.62→−1.48; non-port & D: +1.06→−0.41, +1.72→−0.49.
Reading: suggestive of S13 (light-wind confinement); cells too thin and not day-clustered; enters the model as an interaction, not as a result.

## 3. Reference-grade sector baseline at Savannah-L&A
Savannah-L&A (AQS) is at 32.090779, −81.130222 — the pumping station at W. Lathrop Ave & Augusta Ave, inside the Woodville polygon and ~0.8 km west of the Hudson Hill PurpleAir. It is a FRM/FEM monitor with daily PM2.5 from 2017-10.
la_sector_increment_by_summer_v1.csv: daily PM2.5 anomaly (year×month mean removed) on the day's share of KSAV hours with wind from 330–030° (port_share), 225–285° (wsw_share) and mean wind speed, HAC(3).
- All days 2017-2025: port_share +0.54 (se 0.32), wsw_share +1.73 (0.47), ws −0.98 (0.13) per m/s.
- Summers (Jul–Sep): β_port 2018 0.4, 2019 0.4, 2020 2.0, 2021 1.0, 2022 5.1, 2023 4.5, 2024 3.8 (se 0.8), 2025 2.3 (se 1.4). Mean summer port_share 0.10–0.30.
- Jul 15–Oct 1, 2022-2025 pooled: β_port +3.29 (se 0.89); WSW +2.98; ws −0.75.
la_post_opening_sector_contrast_v1.csv: port_share×post interaction −9.2 (se 16.1) on 17 post-opening reference days (record ends 2026-07-31). Unidentified.
Reading: a reference-grade NNW-sector increment of ~3 µg/m³ on a full-NNW summer day exists at the receptor cluster in 2022-2025, independent of PurpleAir. The post-opening contrast at L&A needs Aug–Sep 2026 reference days: that is request #4 (GA EPD) and the monthly AirNow pull.

## 4. Port-sector increment by stability class (added 12:15 CDT)
hh_increment_by_stability_v1.csv: port-sector minus other-sector anomaly by Turner class (A–B, C–D, E–G) and window, 600-draw day-block bootstrap. ctrl25: og +1.42 / +1.18 / +2.14, wv −0.04 / +0.53 / +1.79 (E–G intervals exclude zero at both). post26: og −0.33 / −1.12 / −0.93, wv −0.73 / −1.50 / −0.67. post − ctrl25: og −1.75 / −2.30 / −3.07, wv −0.69 / −2.03 / −2.46. The control-summer increment is largest under stable conditions, the dilution ordering of a near-surface source and the stability companion to Table 8; the post-opening change is negative in every class. Descriptive; cells of 36–200 hours.
