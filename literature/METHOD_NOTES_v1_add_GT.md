## METHOD_NOTES GT -- 2026-10-21 (CEAR v1.0.33, turn 23) -- the siting-on derivation box; what runs next for meteorology and for redlining

TeX. patch_siting_box_v1 inserts one derivation box after the aggregation-admissibility box: Stage (units, g(u), r(u), h(u)), Oath 1 (1937 grades
fixed, roads after: siting on, not grading around), Oath 2 (three BB contrasts on route share and on the EJScreen percentile, graded by dr:grade),
Note (Rosemont; 115-570 m by day, 2-3 km on stable nights), Pigeonholes (four inputs), Status (selftest only; no siting verdict in force). Fixture
passed on a CRLF stub carrying the real Staircase 4 anchor; guard on the title.
Rule R1 (redlining-route): no pollutant-by-grade statement enters the TeX until the siting-on contrasts have run, because a route-share difference
by grade is the confounder of every grade-by-pollutant difference; the two run together or not at all.
Meteorology, next runs in order: (1) S3 calm-hour stratum in the sector contrasts (u < 1 m per s at KSAV); (2) the night-stability interaction on the
hotelling term once the 2023 hourly PM and SO2 at 1002 exist (hh_aqs_pull.py sample, pending); (3) the storm mask from open_data\storm joined by
CZ_FIPS 13051 and BEGIN/END_DATE_TIME, removed rather than averaged. Each as a patch to hh_ais_pm_2023_v02 with its own selftest.
Redlining, next runs in order: (1) place the 1937 GeoJSON and the EJScreen block-group CSV in met\ and record them in the inventory; (2)
hh_holc_routes.py run on the designated-route subset of met\corridor_tags_v1.csv with the four perimeters once Kait's street names arrive
(approximate circles until then, as hh_between_within did); (3) the EJScreen percentiles enter as the second outcome of the same contrasts.
D20: the remaining 3.0 pt page vbox (vbox_context_t22) sits on the page carrying fig_femrecon (input line 1959, requested 245.99 pt tall) with the
fig:westside caption lengthened by F10 on the same page; the fix is one \vspace or a [tp] placement on fig:femrecon, to be tried after this box
compiles; microtype footnote notice unchanged, justified.
