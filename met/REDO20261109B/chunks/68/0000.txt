
## METHOD_NOTES add EK -- 2026-10-18 10:42 CDT (11:42 EDT) (CEAR v1.0.29)  [private]

### 1. Table 1 (tab:programme) withdrawn to private speech
- Audit (TL): fragment rows ('noun: noun, noun'), styling inconsistent row to row, duplicates the guide for readers, and sits before the
  front matter that is meant to welcome six audiences. The one thing cited from it across the document is the grading rule.
- Action (patch_v7100co.py): the float is removed and saved to tex_staged/programme_table_old_v1.md; the grading rule becomes the
  derivation panel dr:grade after the abbreviations table (fallback: Table 1's old position); every reference to tab:programme is
  rerouted (the grading rule, or link Lk of the guide for readers); bibitem kass1995 for the Bayes-factor reading p = B10 / (1 + B10).
- The per-link estimands it held stay as private programme bookkeeping:
  L1 Pr(beta_T > 0 | y), Pr(beta_H > 0 | y); L2 B10 of the multiregression dynamic model, shift at tau; L3 hierarchical logit on (Delta t, Delta sigma);
  L4 BYM2 with spatial+, posterior of the grade contrast; L5 measure m admissible iff Pr(Delta U_g(m) > 0 for all g | y) >= 0.95.
- met/programme_links_v1.csv: standings rewritten as full sentences; the M route and the L2 standing point to dr:grade. Run
  hh_guide_build.py --check, then patch_v7100ch.py to refresh the inlined guide.

### 2. Directives appended (higher-numbered, per directive 14)
22. No central programme table: every analytic (sentence, table, figure, script) states its own assumption, the check, and the action if
    the check fails, beside the result; verdicts are graded by the grading panel dr:grade; programme bookkeeping is private speech.
23. Front matter (purpose, guide for readers) is written for every audience: Bayesian statisticians and computer scientists, policy
    analysts, urban and environmental planners, ecologists, freight carriers, truckers, and environmental-justice advocates; full
    sentences, one annotation style, no 'noun: noun' fragments; technical apparatus begins after the abbreviations table.
24. Every run longer than a few minutes goes through hh_autopush.py, so its log, heartbeat and outputs reach GitHub without supervision.

### 3. Faults from TL's run and their fixes
- hh_autopush v0.1 selftest failed on Windows: the live log was committed while open; Windows refuses to unlink an open file, so
  pull --rebase stopped and left .git/rebase-merge. v0.2: the live log is excluded and never committed; a closed snapshot is committed;
  a failed rebase is aborted, then quit. Native selftest (Linux): 4 commits, snapshot in, live log out, creds refused, concurrent commit kept.
  Windows locking is not reproducible here, so the Windows selftest is the gate.
- hh_l1_bb run: %DW% unset after the restart -> no station files -> 'No objects to concatenate'. patch_bb_v011: fallback to open_data/
  with the folder printed; to keep %DW% across restarts: setx DW "<path>" (new windows only).
- The v0.1 autopush still pushed the failure log (commit 2c60cdf, exit 1): the wrapper did its job in the one place it mattered.

### 4. Directive audit
Kept 2 (Lyddon -> posterior bootstrap pre-registered), 3, 4, 5, 6, 7 (co selftest caught 'read' in 'the same thresholds read'; rebuilt),
9, 10, 11, 14, 16, 17, 18 (main at 2c60cdf; DY, EK free), 19, 20, 21, 22-24 appended.
Not kept: 1 (graph not run: the five PDFs are not yet in literature\), 8 (no figure), 15 (awaits compile).
