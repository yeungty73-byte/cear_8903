## READING_NOTES add EV -- 2026-10-19 14:20 CDT (15:20 EDT) (CEAR v1.0.30, second session)  [private]
### Marine Cadastre Hub, vessel-traffic page (30 Sep 2026) -- graph doc86b, seeds 'AccessAIS; user-defined; GeoParquet; smaller than expected'
Top edges: user-defined--download 1.90; daily--compressed 1.90; files--daily 1.61.
Q-EV1 (p. 2) AccessAIS "enables users to download U.S. broadcast point vessel traffic data across user-defined geographies and time periods"
(FAQ: for requests under 2 GB; hosts the last five years).
Q-EV2 (p. 4) 2026: 181 daily CSV.zst files, 1 January to 30 June, 41.1 GB; 2025: 365 files, 81.5 GB; 2024: 366 files, 83.7 GB.
Q-EV3 (p. 4) "2018 and 2016 total annual file size is smaller than expected but the reason remains unknown" -- a coverage caveat for any
2016 vessel series beside the JDP Connector window.
Consequence: for our frame (about 0.4 x 0.7 degrees) the AccessAIS clip of 2024-01 to 2026-06 is well under 2 GB and is the shortest route to
the recent years, while the bulk daily CSV.zst files need the 'See File List' link that the page renders only in a browser (METHOD_NOTES FJ).
### The W4 result read against Liu et al. (2024) and the flags file
TL's flags file for the last chunk holds only words ('none' 76, 'Light' 44, 'Light,Medium' 4 over March 2024's 31 days x 4 sites), so the
archive serves the post-2022 text form and patch_smokedays_v011 changes nothing for 2022-2024; it stands as protection for any pre-2022
window. hms_smoke.py overwrites its flags file per call, so the dates x sites table in <HOME>\events is only the last month; hh_smoke_days
concatenated inside the run and met/smoke_days_v1.csv (47 days) is complete.
