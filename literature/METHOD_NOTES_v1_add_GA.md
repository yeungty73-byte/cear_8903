## METHOD_NOTES GA -- 2026-10-20 (CEAR v1.0.32, turn 3) -- Z1-Z3 after the week-1 crash; berth and anchorage clusters queued

What failed (ais23w1_stdout.txt, 09:51 EDT, exit 1). AIS_2023_01_01.zip downloaded; hh_ais_bulk_v02 v0.2 opened it as text, pandas found
no BaseDateTime, KeyError; the open handle then blocked the TemporaryDirectory cleanup (WinError 32), and tmp1sf7q0zc stayed on E:\ais_tmp.
The same failure repeated on the full-year launch, so no vessel-hour row exists yet and the STOP 1 gate (FZ: hour-0 share in [0.030, 0.055])
has not been evaluated. The v0.1 run of 2023 succeeded because its local copy handled the zip; the repo copy of hh_ais_bulk.py v0.1 does
not, which is a drift between the working copy and the repo worth a commit of the local file.

Rules (v0.2.1).
Z1 open by suffix: .zip -> first .csv member through zipfile, .zst -> zstandard stream, else text; every handle closed before the scratch
   directory is removed. Witness: selftest writes a NOAA-shaped 17-column zip, reads it in 400-row chunks, recovers 9 vessel-hours, and the
   directory is removable afterwards.
Z2 scratch = --tmp (default E:\ais_tmp, FZ S1), created if absent; rmtree with ignore_errors and the leftover path printed, so a locked
   file is logged rather than fatal.
Z3 --threshold in knots (default 1.0, EPA 2022 Table 3.11); the FZ assumption check (rerun at 0.5 and 3) now has its flag.
Log line per file now prints transit, hotel and unknown vessel-hours separately, so the FZ action (vh_unknown above 10 per cent -> inspect
   Status coverage) can be judged from the autopush log without a second pass.

Queued, from GA reading. B1 berth and anchorage clusters: after the year run, k-means (k = 2 to 4) on the mean position of hotel-mode
vessel-hours per (MMSI, day); label the cluster nearest the Garden City terminal polygon 'berth', the one off Tybee 'anchorage'; then
hh_ais_pm_2023_v02 gains cargo_hotel_berth and cargo_hotel_anchor as separate terms (assumption: two clusters are separable in space;
check: silhouette above 0.5; action if not: keep the single hotel term). B2 dwell credibility: a hotel interval touching the day boundary
receives conf < 1 in the daily table rather than being counted whole or dropped.

Still open and unchanged: fig 10 year aggregation against the day-only claim; SO2 and traffic space-time diagnostics; the six prose
columns into SIGNPOST boxes; patch_graph_v055 did not apply (CRLF) -- v055b is CRLF-tolerant and must run before the next graph read.
