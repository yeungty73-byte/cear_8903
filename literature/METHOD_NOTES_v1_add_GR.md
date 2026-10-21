## METHOD_NOTES GR -- 2026-10-21 (CEAR v1.0.33, turn 21) -- conflict resolution rule, patch_aggbox_v1, credentials hygiene

Rule C2 (concurrency, appended). When a file is both edited locally by a patch script and replaced by a native push in the same turn, the local copy is
discarded in favour of origin: `git checkout origin/main -- <file>` then `git add <file>` and `git stash drop`; patch scripts that were already applied
to the local copy are superseded by the pushed full file, so the sequence never needs the stash. The cmd block below applies C2 to hh_scale_var_decomp.py.
patch_aggbox_v1 (fixture-tested on the three exact anchors, CRLF preserved, refuses a second run): \S5 -> \secref{sec:st}{\S5 Space--Time Dependence}
in the box title and in the tab:metricaudit caption; the Staircase line becomes four \dl lines with their own evidence pointers (composition;
standardised contrast; blocks; scale under F10), each under 420 characters, which removes the margin overrun and the tcolorbox overfull; no number
changed. The fourth line is the first F10 statement inside the TeX proper (the caption of fig:westside is the second).
Credentials. `dropbox_creds.txt` sits untracked in the repo root; it is added to .gitignore in the cmd block so a future `git add -A` cannot stage it.
D20 for this turn is to be closed by the compile in the cmd block: expect the line-1316 overfull to vanish; the microtype footnote notice stays justified.
Open: v0.3 of hh_scale_var_decomp (adjacent-block residual rho; censored SO2 at the MDL); fig:so2cp caption under F10f once so2_1002_hourly runs.
