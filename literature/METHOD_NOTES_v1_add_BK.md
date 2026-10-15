## BK. The big CSVs and the JSON dump: what is processed, what is not (METHOD_NOTES, CEAR v1.0.23, 2026-10-14, Fable)
From inventory/bigcsv_profile_v1.csv (20 CSVs above 25 MB) and json_profile_v1.csv (2,269 JSON files), the three roots of 10-13.
Processed. (1) met/aqs_sample_region_v2.csv, 83 MB, 970k rows: the regional AQS hourly consolidation hh_dump_consolidate.py built from the
open_data/aqs/sample_*.json pulls -- the SO2 (42401) and PM2.5 series at 0021 and 1002 read in 8.4 come from it (tab:so2cp, tab:so2method,
hh_metric_screen SO2 row). (2) open_data/storm/StormEvents_details-ftp_v1.0_d2017..d2026, ten files 37--70 MB: hh_storm_mask.py reads them for
Chatham-zone events and writes the 28/17/0 h mask used on the PM2.5 and, since v7.100ae, the SO2 reading. (3) The AQS JSONs themselves
(open_data/aqs/sample_42401_*.json etc.) are the inputs of (1) and of hh_port_trend.py's so2_monthly; processed.
Not processed. (4) The nine EPA FRS Georgia files, open_data/frs/GA_*.CSV, 25--105 MB: read once for the SO2 point-source step
(hh_so2_point_sources.py, coordinates and names of the NEI SO2 facilities within 15 km of 1002); never read for what they hold for the
urban-planning leg -- the freight land use around the receptors (NAICS 484 truck transportation, 493 warehousing, 488 support activities
including 488320 marine cargo handling, 482/483 rail and water). hh_frs_freight.py v0.1 (this turn, selftest passes) reads NAICS and SIC in
500k-row chunks, joins the facility file for Chatham/Effingham/Bryan, recovers coordinates through the program-id crosswalk to the GIS file,
and writes one row per facility with distance and bearing to each receptor plus a density table (counts within 1/2/5 km and within each
receptor's Garden City wedge). Its output is the first measured term for the "HH / urban planning for EJ" side of the thesis: how much of each
receptor's near field is freight land use, which neither the counts nor the receptors can tell. (5) The 1,079 JSON and 1,374 JS files under
the CEAR Dropbox root (sensorreadingwebbackend-main, sensorreadingwebfrontend-main, OpenShiftProject-main) are the web-application dumps,
code and configuration; json_profile classed them and SKIP_DIR excludes them from the inventory build; they hold no measurement data and are
not to be processed. (6) harmony_capabilities_tempo/tropomi.json: NASA Harmony service descriptions read once for sat_batch.py; no further
processing owed. (7) hpms_chatham_2020.csv (5 MB) and the HPMS gpkgs: processed by hpms_panel_v11.py and hpms_xwalk_geo.py (tab:hpms rows).
(8) tmas_ga_interstate.csv (4.8 MB): read by hh_tada_class_mix.py for the class-share comparison; processed.
Status: the FRS freight pass is the one large unprocessed source with a thesis-level use; TL runs it against open_data/frs and the density
table enters 8.1 as the land-use term beside the terrain/population panel (tab:terrainpop).
