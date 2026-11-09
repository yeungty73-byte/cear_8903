## METHOD_NOTES add FB -- 2026-10-18 18:45 CDT (19:45 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 18:24 CDT (commits 656ada7, 739e57d)
Four BNP texts on main under text_lit/dbx_cear/literature; the Lyddon graph can now run natively from the repo (next turn, with the
posterior-bootstrap rule). Rubin OCR done by TL; QA above (EN).
### Crawling: what the earlier NOAA/EPA crawls brought and what is next
open_data/storm (NOAA Storm Events 2017-2026, 550 MB) and open_data/frs plus echo (EPA Facility Registry and ECHO) came from the
hh_dot_open_data / hh_nei_echo_pull crawls; their use so far is the storm mask and the freight-facility density. Next crawl, planned not
run: NOAA AIS by hh_ais_pull.py v0.1 -- plan printed by --plan, selftest passes (box and type filters, duplicates, berth dwell); directive
21 asks TL to review the printed plan (box, dates, vessel types, output row) before --pull. First pull proposed: 2024-01-01 to 2024-01-31
through hh_autopush, to calibrate A2 (terminal coverage) and the per-day cost before the full 2024-01 to present run.
### Rule for hh_l1_bb v0.3, fixed before its run (from EN)
R14 prior mass: weights w ~ Dirichlet(1 + a f0_1, ..., 1 + a f0_n) where f0 is the normalised third-form GP predictive density at the
observed design points (Laird-Louis a F0 form; a = 0 recovers Rubin); a in {0, 10, 50}; FREIGHT-LINKED-BB and TRAFFIC-LINKED-BB are graded
only when the verdict is the same at all three a, else 'unresolved (not stable under prior mass)'. Check BB5: with a = 50 the effective
sample size of the weights, 1 / sum w_i^2, must stay above 0.5 n, else the prior dominates and the run is reported, not interpreted.
Together with R13 (lagged heavy term in the cool season) and standardised regressors.
### Directive-21 plan for TL's review (AIS)
Box lat 31.95-32.20, lon -81.25 to -80.80 (Fort Pulaski to Garden City); terminal sub-box lat 32.08-32.14, lon -81.17 to -81.10; vessel
types 70-89; 2024-01-01 to last published day; one row per vessel-day; national zips streamed and discarded. Say yes, or move a box edge,
before the run block's --pull line is used.
