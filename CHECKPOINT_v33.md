# CHECKPOINT_v33.md -- CEAR chat scaffold, v33 (2026-10-12 22:0x CDT / 23:0x ET, chat v1.0.19)
Read CHECKPOINT.md, v29-v32 first. D0-D13 and the prose rule stand. SKILL.md still not surfaced in the Space index.

## main at 42d4f8f (+ hh_style v0.2.1 if TL moved it): what is on main that was not at v32
hh_dump_consolidate.py v0.1.1 and its tables (met/aqs_region/*.csv.gz archive; met/aqs_region_coverage_v1.csv, _monthly_v1.csv,
aqs_monitors_region_v1.csv, aqs_sample_region_v2_span_v1.csv; ga511_events_v1 / _daily_v1 / _poll_log_v1; so2_monthly_0021_1002_v1.csv;
pm25_1002_method_timeline_v1.csv); hh_so2_cp_two_sites.py + met/so2_cp_two_sites_v1.csv; hh_style.py v0.2(.1) with --audit;
hh_figures_v3.py v0.4 (f42c7ad6c01e: tick-gap QA, codes in Fig 11, fig_so2cp); fig_so2cp.pdf/png, fig_femrecon redrawn; patch_v1019a/b.
met/aqs_sample_region_v2.csv (83 MB) untracked and ignored.

## Findings of record this chat (numbers live in the tables named)
- SO2 stop dated at both analysers (tab:so2cp, fig:so2cp): p99 single-break posterior 1002 -> 2025-10 (0.948), 0021 -> 2025-08 (0.803,
  2025-09 0.193); no mass before 2025 at either; share>=MDL at 1002 -> 2025-03 = the re-zero. The v7.84 hedge is withdrawn from both sides.
  The chat's earlier "0021 steps down in 2024" from the annual table was wrong; the monthly break is 2025-08.
- 1002 PM2.5 FEM: POC 3 method 236 -> 636 inside 2023; POC 23 (736) ends 2023-07; FRM POC 1 (145) from 2023-03 (tab:pm25method).
  All design windows on 636; pre-2023 placebo dates are a different instrument.
- West-side regulatory PM2.5 lineage: 0017 1999-2012 (1.3 km from 1002), 0091 1999..2019-06 (3.7 km), 1002 from 2017-11.
- TROPOMI fetch gap 2020-01-07..2025-05-31 (sat_tropomi/fetched.json); GA511 is a 3-day statewide snapshot (2026-10-01..04), no history.
- Figure stylometry audit of the 15 shipped PDFs (hh_style --audit): 8 OK; teal #13343B ticks and parchment came from the sandbox
  matplotlibrc leaking through a silent hh_style import (fixed in v3 v0.4 / style v0.2); Cmsy10 math and 5.2-6.5 pt labels in Figs 10,
  13, 14, 15 (hh_figures_v2.py, hh_figures.py) and three word collisions in fig_ladder remain -- next figure patch.

## Delivered this turn (TL commits)
- hh_preliminary_analysis_v795.tex (370,142 chars, sha1 4caaa4f92dfa) and build_v795.py + build_v795_edits.json (same result from v7.94):
  tab:so2cp, fig:so2cp, 8.4.5 paragraph and goal bar, tab:pm25method + 8.4.1 paragraph, S4 lineage sentence. Linkage audit clean.
  Two \paragraph{} heads are new to the document; if titlesec renders them oddly, TL says so and they become plain lead-ins.

## Next
1. Overleaf v7.95 twice; paste Overfull/Missing lines and the pages tab:so2cp / fig:so2cp / tab:pm25method land on.
2. patch on hh_figures_v2.py / hh_figures.py: mathtext to hh_style, labels >= 7.5 pt (Figs 10, 13, 14, 15), fig_ladder collisions.
3. DATA_GRAB_LEDGER.md lines: TROPOMI gap, GA511 snapshot, dbx_cear root; sat_batch.py for the TROPOMI gap.
4. Section 8.3 satellite table with a test (TEMPO vs TROPOMI baseline) -- v31 item 5; then the PurpleAir comb.
