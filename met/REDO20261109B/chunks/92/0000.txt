## METHOD_NOTES add FI -- 2026-10-19 10:40 CDT (11:40 EDT) (CEAR v1.0.30, second session)  [private]
### Verdict on the two datasets (reading EU)
Neither is deprecated. AIS: Marine Cadastre still publishes broadcast points, now daily CSV.zst through 2026-06-30 with a 145-165 day lag,
plus cleaned GeoParquet for 2024 and monthly track Parquet on Azure; the zip paths we used (daily zip for 2023, monthly zip for 2024) are
legacy packaging that still serves, and the January 2023 pull stands. HMS: the smoke polygons are current (the HMS Smoke Explorer shows
30 Aug 2026 as its latest date); the one trap was the 2022 Density format change, which patch_smokedays_v011 handles.
### Corrections to earlier notes
FC said 2025-2026 AIS are 'not yet published'; the Hub shows 2025 complete (365 files) and 2026 to June 30. The AIS series therefore
reaches the Brampton Road Connector window (2026-07-15) only to its eve; the quarter after it arrives with the next quarterly release
(about January 2027). The receptor record's 2025 months do get vessel presence.
### Rules for hh_ais_pull v0.3 (to write; fixed here)
A5 sentinels: SOG 102.3 -> NaN before any speed test; COG 360 -> NaN. A6 vessel types: 70-89 plus the AVIS 4-digit cargo and tanker codes for
2015-2017 files (the exact 4-digit list from NOAA's 'AIS Vessel Type and Group Codes' PDF, to be fetched and placed in literature/ before the
2015-2017 pull); 2018 on, 2-digit only. A7 class: after 2017 the TransceiverClass column exists; the >= 150 m table already excludes Class B
craft, and a second column counts Class A only. A8 source: --probe gains the .csv.zst candidates (AISDataHandler/{y}/AIS_{y}_{m}_{d}.csv.zst
and the Azure blob root ocmgeodatastor1.blob.core.windows.net/marinecadastre/); zstandard decoding through the zstandard package (pip
install zstandard). A9 the cleaned 2024 GeoParquet replaces the 2024 monthly zip when pyarrow is present (pip install pyarrow), since it
'eliminate[s] sentinel values and anomalies' (GitHub readme).
### Rules kept
HMS: Medium or Heavy at any of the four sites excludes the day (Liu et al. 2024: light plumes overstate smoke days); Light stays; not-found
days counted. The 2022-01 to 2023-02 chunks in TL's run returned exit 0 with flags written; the density strings in those files decide
whether v0.1.1 changes any day -- the rerun of classify on the existing flags file is one line (run block).
### Directive 21 on the Dropbox connector
Still unused; index first when TL names the folder.
