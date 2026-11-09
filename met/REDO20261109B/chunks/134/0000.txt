## METHOD_NOTES GX -- 2026-10-22 (CEAR v1.0.33, turn 27) -- the inventory made incremental (rules I1-I4); why the turn-around was the inventory

Diagnosis. hh_inventory3 v0.2.3 walked five roots and, for every file on every run, read it once for the header (2 MB), once in full for the SHA-1
(cap 1 GB), and for JSON a third time in full for the profile; E:\cear_8903 alone holds 5,919 .nc4, 912 .json.gz and 121 geodatabase tables
(inventory_3roots_summary.csv), and the repo another 1,383 CSV and 9,674 txt. The cost was O(total bytes) per run with nothing retained
between runs, so each turn paid for the whole archive again.
Rule I1 (memo). The state carried between runs is the previous inventory itself plus (size, mtime_ns) per file, in inventory\inventory_cache_v1.csv.gz.
The transition is one os.stat per file: equal signal -> reuse sha1, header, lines and both profiles; changed or new -> recompute; absent -> drop. The
cost becomes O(files) stats plus O(changed bytes) reads; a turn that changed twenty files reads twenty files.
Rule I2 (correctness). The signal (size, mtime_ns) is the file system's own change record; a same-size, same-mtime rewrite is the one case the memo
misses, and --full exists for that case (run it after any bulk copy that preserved timestamps). The duplicate map and the summaries are recomputed
from the full table each run, so they are never stale even when every file is reused.
Rule I3 (scope). --roots=repo,dbx_cear restricts a turn's walk; the E: roots are skipped when the drive is unmounted (as before).
Rule I4 (witness). The first stdout line reports files seen, reused, rehashed, dropped and seconds, so the saving is a number in the pushdoc, not a claim.
Test (fixture, 31 files): first run 31 hashed; second run 31 reused, 0 hashed; one edit and one delete -> 1 hashed, 1 dropped; --full -> 30 hashed.
The cache is local state and goes in .gitignore (cmd block); the inventory CSVs it produces are pushed as before.
No literature read this turn: the turn was spent on the tool you named; the reading resumes next turn (Mapping Inequality's appraiser text for D16,
and Mohai and Saha 2015 in full). Hygiene and compile unchanged from t26.
