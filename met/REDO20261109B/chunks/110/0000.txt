## METHOD_NOTES FZ -- 2026-10-20 (CEAR v1.0.32, turn 2) -- storage routing for the AIS re-stream and the five-root inventory

Premise. C:\ (system, ~43 GB free) keeps a reserve; E:\ (~21 GB free) takes bulk; Dropbox is scarcest. One NOAA daily AIS file is
~230 MB compressed; hh_ais_bulk_v02 holds one at a time and deletes it, so the stream needs 0.3 GB of scratch, not 80 GB.

Rules (S1-S5; MACHINE_ROOTS_v2.md has the table).
S1 TMP and TEMP are set to E:\ais_tmp in the shell before the clip; tempfile.TemporaryDirectory() follows them. Check: the autopush
   log's first lines print `dir E:\ais_tmp` during the run; if a file appears on C:\Users\...\AppData\Local\Temp instead, the set
   failed and the run is stopped.
S2 Products above 200 MB go to E:\cear_8903, git-ignored, inventoried under tag e_cear.
S3 The Dropbox mirror stays the hh_pushdoc share set (prelim PDF, TeX, fig_*.pdf).
S4 hh_inventory3 v0.2.3 (patch_inventory_v023.py) walks five roots; missing roots print MISSING and the run continues.
S5 `fsutil volume diskfree` for C: and E: is printed into the autopush log before the stream starts, so a crash can be dated against
   free space.

Why the week first. `--days 2023-01-01 2023-01-07` runs seven files (~25 min) and prints, per file, msgs, vessel-hours and the hour-0
share against 1/24 (J4). Decision rule before the full year: if the hour-0 share of the seven files lies inside [0.030, 0.055] the
file-boundary artefact hypothesis of v0.1 (V4) is dropped; if it lies below 0.030 on five or more of seven, V4 is reinstated as a
stated rule in v0.2.1 (drop hour 0, scale 24/23) before the year is streamed. Either way the year runs once.

Assumption carried into the week run: the 1 kn transit threshold (EPA 2022). Check: the mode split printed per file; action if
vh_unknown exceeds 10 per cent of vessel-hours: inspect the Status column coverage before the year run (a --threshold flag is queued).
