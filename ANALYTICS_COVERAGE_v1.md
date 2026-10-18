# ANALYTICS_COVERAGE_v1 -- what the data have been made to show, and what they have not (2026-10-18 17:45 CDT / 18:45 EDT)

Private project bookkeeping (directive 22). Grades follow dr:grade. 'Open' means no rule has been written; 'rule written' means the
method exists in METHOD_NOTES with its checks and waits on data or a run.

## 1. Thesis pillars

| Pillar | Established (graded) | Partial | Open |
|---|---|---|---|
| Redlining -> present pollutant burden | Five-stratum Identity K on CACES 2010 (Lane block file): CUA gap, between and within terms supported and E3-stable for NO2 and PM2.5; 72-73 % within, mostly in the ungraded blocks (hh_lane_savannah_v2, tab:lanescope, dr:redline) | A-D core terms unresolved (NO2) or E3-unstable (PM2.5); grade-D NO2 reversal descriptive | Present-day receptors by HOLC grade (three PurpleAir receptors cannot stratify); redlining x traffic two-factor split (hh_dasgupta_decomp ready, rules DG5-DG6 written, waits on tract traffic tercile); Kitagawa and Das Gupta not yet cited in the TeX |
| Traffic -> receptor pollutant | NO2 excess follows the heavy class, FREIGHT-LINKED-BB at pooled and all three receptors (Pr 1.000), CLASS-ROBUST; PM2.5 excess follows the light class, TRAFFIC-LINKED-BB pooled, hudson, ogeecheeton, warm season (met/l1_bb_*_v1.csv) | Cool-season fits TOO-THIN or unresolved; rule R13 (lagged heavy term) written; beta scale unnormalised | Posterior bootstrap centred on the GP (Lyddon 2018), DP-mixture split of stagnant against ventilated days, BART -- rules written, texts not yet in text_lit |
| Traffic influx -> dispersion pattern | Wind-sector separability of port and corridor at every receptor (tab:sep, fig:rose); TEMPO field: excess belongs to the NNW corridor, not the gate (fig:field, near = far); dilution-weighted line-source volume per receptor-hour (hh_linesource_weight v2, 851 days) | Dispersion enters only as a Gaussian dilution weight; sigma_z (Briggs against VS2013) compared but no RLINE-form fit to receptor data | A line-source (RLINE-type) forward model fitted Bayesian-ly to the three receptors; met/kchs_soundings (mixing height) joined to the daily design; storm mask beyond exclusion |
| Port -> connector against residential road (route choice, logistics) | Network shift at the TADA stations after the connector opened (hh_network_shift, hh_network_profile: weekday hourly shares, JS distance); shortest paths and route times on OSM (hh_osm_shortest, met/route_times_v1) | Aggregate shift only; Rule 2 of tab:aggaudit fails (one pair of summers) | No discrete-choice model yet. Rule to write: Bayesian aggregate route-share model, station counts as multinomial draws with route-time and distance costs from met/route_times_v1.csv, hierarchical over hours; priors from Train (2009) and the 2025 Bayesian truck route-choice paper in Dropbox; gate counts (GPA) or GPS would identify the individual level |
| Admissibility of every series | PM2.5 admitted to the day, refused the year (tab:aggaudit); SO2 seasonal and separable across 0021 and 1002; heavy counts seasonal with station-specific amplitude; heavy share rising at the port corridors (tab:metricaudit) | 1002 SO2 offset episode 2024-09 to 2025-02 flagged (M5b), not yet marked in fig:so2cp and tab:so2nwr | --- |

## 2. Data assets and their use

| Asset | Size | Used by | Unused or thinly used |
|---|---|---|---|
| open_data/HOLC_2022 (Lane block file, 182 MB) | 2,023,728 rows | cear_lane_validate, hh_lane_savannah_v2 (3,972 Savannah rows) | Other CUAs as comparators (e.g. Charleston, Jacksonville) for a Bayesian hierarchical between-city within-share; 2010-only, no later CACES year |
| met/aqs_sample_region_v2 (82.8 MB, 2017 hourly, 970k rows) | 13 cols | aqs_region_monthly, so2_monthly_0021_1002 | Ozone and CO co-variation with NO2 at 1002; 2017 only -- the full-span pull is in met/aqs_hourly |
| hh_hourly_v2 (8.3 MB), hh_linesource_weight_hourly_v2 (22.7 MB) | receptor-hours | every L1 form, weekend contrast, tab:model | Hour-of-day x season interaction of the dilution weight (the Demetillo lifetime term) |
| TADA station files (open_data, 27) and met/tada_* | 18 stations 2024-01 to 2026-10 | network shift, class mix, metric audit, L1 classes | Per-station route assignment to receptors beyond the three routed lines; heavy-share trend not yet in a figure |
| ga511 events (9 MB), storm events (2017-2026, 550 MB) | --- | ga511_events_daily, storm_mask_hourly | Incident-induced rerouting days as natural experiments for the route-share model |
| FRS (open_data/frs, 450 MB) | 191k GA facilities | frs_freight_facilities, density | NAICS-coded warehousing and trucking terminals as alternative destinations in the route model |
| sat_tempo, sat_tropomi, sat_collocated | pixels | fig:field, diesel disparity (TOO-THIN by HOLC) | Weekday-weekend TEMPO difference by tract (Demetillo's design) with the block-file race shares -- feasible now |
| met/kchs_soundings_v1 (3 MB) | --- | hh_mixing_height | Mixing height as a covariate in L1 v0.3 (rule to write) |
| json dump (met/_store_manifest, tada_raw/manifest.jsonl, harmony capabilities) | --- | inventory, tada audits | Nothing analytic left in them; they are indexes |

## 3. Order of work implied
1. L1 v0.3 (R13, standardised regressors); 2. TEMPO weekday-weekend by tract with block-file shares; 3. route-share model rule, then run on
TADA counts; 4. Das Gupta two-factor once the tract tercile exists from step 3's routing; 5. RLINE-type forward model.
