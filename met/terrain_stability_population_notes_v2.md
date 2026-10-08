# met/ terrain + stability + population pass, v2 — 2026-10-08 (CEAR chat v1.0.8)

Inputs: hh_hourly_v2.csv (11,712 UTC h); met/site_elevation_epqs.csv and met/site_terrain_10m.csv at the patched coordinates (og 32.058014,-81.1294; hh 32.090885,-81.12134; wv 32.08872,-81.14223; ty 31.994675,-80.84849); met/polygon_population_v1.csv (ACS 2020-2024 B01003, area-weighted; raw block groups in met/acs_b01003_bg_chatham_2024.csv); tab:model deltas from the v7.47 .tex.

Terrain: og 6.18 m, hh 5.51, wv 5.26, ty 3.67 (NAVD88); slope1km 1.45/1.26/1.35/0.90 deg; relief1km 14.7/20.8/14.8/8.2 m; aspect1km 66/67/227/145 deg. The 1.28 m Hudson Hill figure (pre-patch) is withdrawn. Downslope wind-from bearings: og 246, hh 247, wv 47 deg.

Stable-night indicator D_t = solar_elev<0 & ws<2 m/s & Turner>=5 on smoke-free hours: 15.3% (ctrl25 16.4, pre26 13.8, post26 17.1). Anomalies = hour-of-day x month means. met/hh_drainage_by_window_v1.csv (v2 content) holds the cells; downslope&D cells are 8-43 h per window: no reading. No drainage term enters f_s; hh_dispersion.py stays flat-terrain.

Stability-class port increment (met/hh_increment_by_stability_v1.csv): descriptive port-minus-other anomaly by Turner group {A-B, C-D, E-G} x window, non-calm, smoke excluded, day-block bootstrap B=600 (seed 8903). ctrl25 E-G: og +2.44 [1.46,3.47], wv +2.25 [1.12,3.39]; post26 E-G: og -0.84, wv -0.43. ctrl25->post26 change by class og -1.9/-2.4/-3.3, wv -0.8/-2.1/-2.7 (monotone in stability). pre26 within +-0.5 of zero in all classes. hh positive in all cells on 12-43 port h: not interpreted. Physics: Schulte & Venkatram (2018) Ch. 3, Eqs. 3.84 (neutral, C^y ~ x^-1) and 3.101-3.102 (stable, C^y ~ x^-2/3 L^-1/3). Companion to C6; S13 status unchanged.

Population weighting (met/hh_pop_weighted_delta_v1.csv): sensor polygons HH/Bayview 1,241, Woodville 720.4, Og/Dawes 122.5 of 11,186 (18.6%). Pop-weighted tab:model delta: none -0.52 (se 0.38), ty -0.15 (0.27), loo +0.06 (0.22) vs equal-weight -0.81/-0.40/-0.17; hh weight 0.596. Liberty City cluster (3,499) and West Savannah (2,697) have no sensor; West Savannah within 250 m of L&A.
