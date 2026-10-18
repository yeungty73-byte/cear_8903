## METHOD_NOTES add ES -- 2026-10-18 15:05 CDT (16:05 EDT) (CEAR v1.0.30, second session)  [private]
### Delivered natively through the GitHub connector (push_files), after three MISSING commits from the other session
hh_lane_savannah_v2.py (selftest passed here: Identity K exact, X2 gate, E2, E3), READING_NOTES EF, METHOD_NOTES ER, and the benchmark
met/lane2022_savannah_five_stratum_contributions_v1.csv (the other session's CSV, 10 rows). fig_lane_split.pdf is binary and goes
through TL's copy (the connector writes text).
### hh_aggaudit_metrics.py v0.1 -- the undiagnosed metrics (TL's gap: SO2 and traffic were never screened)
Rules M1-M7 fixed before the run (docstring). Native run on met/so2_monthly_0021_1002_v1.csv and met/tada_heavy_monthly_v1.csv (the
latter truncated by the connector at station 051-9216 and the four sparse stations 0109, 0264, 0387, 9216 left out; the TL run on the
full file is the file of record). Results: SO2 0021 normal, 1002 log-normal (skew 1.29); cool - warm +0.552 [0.284, 0.828] Pr 1.000 and
+0.291 [-0.051, 0.622] Pr 0.953; site x season Pr 0.879 unresolved (SO2 separable across its two sites, unlike PM2.5); 18 of 20
site-years admissible, 2026 incomplete at both; M5 flagged 0021 2023-05/06 (p50 1.6-1.7, p99/p50 < 7). Heavy counts: cool - warm negative
at all 12 stations (8 contradicted, 4 unresolved); 22 of 66 pairs INTERACTION-PRESENT; 19 of 36 site-years admissible; heavy share
rising at 051-0700 +0.0144 per year [0.0077, 0.0211] Pr 1.000, 051-1113 +0.0236 [0.0150, 0.0318] Pr 1.000, 051-0129, 051-0649,
051-0509; falling at 029-0103, 029-0189, 051-0138; PC1 0.40, mean pairwise r 0.235 (no dominant common factor).
Assumption record: normal posteriors on monthly means (M1 shows 1002 log-normal, so its M2 contrast is a mean contrast on a skewed
series; action: rerun M2 on log(mean + 1) next turn as a sensitivity, rule fixed now); flat priors; months treated as exchangeable
within season (no month-to-month dependence modelled; action: block by quarter in a v0.2 if the within-season lag-1 correlation of the
monthly means exceeds 0.3 -- to be computed next turn before any rerun).
M5 miss, recorded honestly: receptor 1002 shows share_ge_mdl 0.53-0.87 and p50 1.9-2.2 for 2024-10 to 2025-02, then p50 0.1 from 2025-03;
the p99/p50 < 8 condition held only for the last two months, so no run of three formed. Candidate rule M5b for next turn, fixed now:
share_ge_mdl > 3 x the site median for >= 3 consecutive months flags BASELINE-SHIFT; the 2025-03 drop is then a zero reset. Until it runs,
1002's 2024-10 to 2025-02 months are suspect in every SO2 figure that touches them (fig:so2cp, tab:so2nwr).
### hh_dasgupta_decomp.py v0.1 -- reading EG upgrades Identity K to two factors
two_factor(N, E, n, e): I effect, J effect, rate effect; I + J + rate = gap (DG1), order-free (DG3), collapses to Identity K (DG2), and
reproduces Das Gupta's Table 1 one-factor age row (3.27 = -1.28 + 4.55 per 100) from his Appendix Tables 1-4 marginals (DG4). Planned
use (rule before run): I = HOLC stratum (A-D, N), J = tract heavy-traffic tercile from met/tada_heavy_monthly_v1.csv routed through
hh_linesource_weight (or corridor distance band until the routing exists), rates = CACES NO2 and PM2.5; uncertainty by the E2 block-group
Dirichlet weights and E3 scenarios of hh_lane_savannah_v2; graded by dr:grade. No TeX claim until that run exists.
### TeX
patch_v7100ct.py: tab:metricaudit and the admissibility panel after the aggaudit panel; selftest passes (banned tokens absent, braces,
idempotent). Caption follows Object -> Premise -> Rule -> judgement -> back-link. The caption queue of ER (89 of 91 floats) is untouched
this turn; hh_caption_dump.py writes the captions of the ten worst floats to tex_staged/captions_worst10_v1.md for the next pass.
### Directive 15
No compile this turn; the two lines of the last build (microtype at preamble line 206; page-level overfull on p. 52) still need the log text.
