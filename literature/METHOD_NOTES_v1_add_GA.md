## METHOD_NOTES GA -- 2026-10-20 (CEAR v1.0.32, turn 3) -- week-1 run failure, repo-local drift, U1 magnitude correction, v0.2.1 rules

What happened (TL run 09:51 EDT / 08:51 CDT, ais23w1_stdout.txt). hh_ais_bulk_v02 v0.2 failed on the first 2023 file with KeyError
'BaseDateTime' and then WinError 32 at tempdir cleanup. Both are the faults patch_ais_v013 fixed in hh_ais_bulk v0.1.3 on 2026-10-19.
Cause: v0.2 was written from the repo copy of hh_ais_bulk.py, which is v0.1; patches v011-v013 were applied locally and never pushed
(hh_pushdoc stages only the share set plus listed files). Nothing was downloaded twice; the one file on disk was removed by hand.

Rule C1 (concurrency, new). Before writing against a script, compare its repo copy with its local copy: `git status --short <file>` and the
version string in the docstring. A patch file in the repo without the patched script beside it is a flag, not a fix. Action this turn: TL
pushes hh_ais_bulk.py (local v0.1.3) with the next hh_pushdoc call.

Rules Z1-Z7 (patch_ais_v021.py, fixtures in ais_v021_fixtures_stdout.txt).
Z1 zip and csv paths go to pandas (compression inferred); only .zst is streamed. Z2 the chunk reader is closed inside a with-block before the
   tempdir exits. Z3 --tmp E:\ais_tmp. Z4 3 GB floor on the scratch drive. Z5 HEAD check for unlisted index rows, misses to
   met/ais_bulk_missing_v2.csv. Z6 --threshold (default 1.0 kn), written into a threshold_kn column so a 0.5 or 3 kn sensitivity is
   distinguishable in the output. Z7 2025+ lowercase layout renamed on entry.

Correction to FY, U1 magnitude. FY stated a row-count ratio of 18-90 between underway and anchored vessel-hours from the NAVCEN raw
reporting rates. The MarineCadastre daily files are one-minute filtered (READING_NOTES GA, Q1), so the ratio in the files we stream is
about 60:20 = 3. The fault stands (rows weight transit over hotelling and points - moving is not time), its size is a factor of about 3.
The FY text is left as written; this note supersedes the number. The v0.1 tables remain withdrawn (J1 and J2 are independent of U1).

FZ gate, restated for v0.2.1. The week-1 run prints per file msgs, vessel-hours, hour-0 share. Decision as in FZ: hour-0 share inside
[0.030, 0.055] on the seven files -> V4 stays retired and the year runs; below 0.030 on five or more -> V4 reinstated as a stated rule
before the year. Added: if vh_unknown exceeds 10 per cent of vessel-hours on any file, print the Status coverage before the year run.

Assumptions, checks, actions (unchanged from FY except): mode threshold -- now checkable natively with --threshold 0.5 and 3 on the
week-1 files (two extra ~25 min runs) before the year; action if cargo_transit or cargo_hotel vessel-hours shift by more than 20 per cent
between thresholds: both tables go to the caption as a sensitivity pair.

patch_graph_v055.py is now idempotent: TL's 'anchor not found' at 09:30 was the already-applied case (the FZ session had patched the
repo copy); the local selftest passed under v0.5.5.

Still open, next turn: fig 10 year-aggregation contradiction; SO2 and traffic space-time diagnostics; the six prose columns into SIGNPOST
boxes; EPA guidance Section 3 into the reading graph.
