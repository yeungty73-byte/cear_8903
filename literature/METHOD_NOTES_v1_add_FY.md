## METHOD_NOTES FY -- 2026-10-20 (CEAR v1.0.32, turn 1) -- AIS exposure units, cross-chunk reduction, AQS daily multiplicity, LST day

Standing. The v0.1.1 tables met/ais_pm_2023_bb_terms_v1.csv and met/ais_pm_2023_bb_terms_shift1_v1.csv are withdrawn as TeX
candidates: their exposure is message counts (U1), their sample is doubled (J1), and their day key is UTC against a local PM day (J2).
Nothing in the TeX cites them yet; nothing has to be removed. The data behind them (met/ais_hourly_2023_v1.csv) stays; it is the wrong
aggregate of the right stream.

Rules fixed before the next run.
U1 (units). Exposure per hour x class x mode = number of distinct MMSI observed in that hour in that mode (vessel-hours). Premise: a
   Class A unit reports every 2-10 s underway and every 3 min at anchor (NAVCEN), so n_rows(underway) / n_rows(anchored) is 18-90 for
   one vessel-hour each. Consequence for v0.1: hotelling = points - moving_points is dominated by the transit rows of the same hour;
   the planted-effect selftest of v0.1 could not detect this because its fixture generated counts, not reports.
U2 (reduction). Reduce to one row per (hour, MMSI, cls) across chunks, then count. Witness (ais_v02_selftests_stdout.txt): nine
   vessels in one hour, time-ordered halves; v0.1 max-over-chunks returns 8, v0.2 returns 9.
U3 (missing speed). SOG 1022/1023 codes and NaN are 'unknown', never 'hotel'; status 1 or 5 can rescue an hour with no speed to
   'hotel'. Transit threshold 1 kn (EPA 2022 Table 3.11). Mode definitions: transit if any report > 1 kn; hotel if speeds are present and
   all <= 1 kn, or no speed but status in {1, 5}; unknown otherwise.
J1 (one row per day). Filter sample_duration and pollutant_standard before the date becomes a key; assert no duplicate date_local;
   print the duplicate structure. Default standard = the most frequent; the choice is printed. Both standards share the same daily
   mean at 1002 in the fixture; whether they do in the real file is printed, not assumed.
J2 (day key). Convert AIS and KSAV hours to Etc/GMT+5 (local standard time, the AQS daily convention) before aggregating; the
   --shift option of v0.1.1 becomes a lag test only. Boundary days with fewer than 20 hours (2022-12-31, 2023-12-31) are dropped, not scaled.
J3 (honesty gate). If the input is the v0.1 message-count file the script runs, suffixes every output MSGUNITS and drops the verdict
   column. Legacy comparability is preserved; verdict eligibility is not.
J4 (hour 0). Kept. The hour-0 share of vessel-hours is printed against 1/24 per file and per year; rule V4 (drop hour 0, scale 24/23)
   is retired until that share departs from 1/24 in the v0.2 output.
V6 (demoted). "Ships keep no week" is a hypothesis: hh_ais_pm_2023_v02 prints mean cargo transit vessel-hours by weekday beside
   the weekday dummies; the discriminator claim is admitted only if the exposure itself is flat across the week under the BB rule.

Assumptions, checks, actions (per result).
Vessel-hours as time in mode: assumes one position report per vessel within the hour suffices to place it in the frame for that hour;
   checked by the hours_present count per day (>= 20) and by the hour-0 share (J4); if a day fails, it is dropped, never imputed.
Mode threshold 1 kn: assumes the EPA transit band; checked by rerunning with 0.5 and 3 kn (add --threshold next patch) and
   comparing the cargo_transit posterior; if verdicts flip, the threshold is reported as a sensitivity in the caption.
BB over weeks: unchanged from EN; adjacent-week residual rho printed; two-week blocks if rho > 0.2.
Log PM: unchanged; the clip at 0.5 ug/m3 is printed if it binds (add count next patch).

Cost. v0.2 re-streams the 2023 national files (about 80 GB compressed, ~8 h on the previous run through hh_autopush.py). The index
(met/ais_bulk_index_v1.csv) is reused; nothing is downloaded twice within a run; one file on disk at a time.

Graph tooling. patch_graph_v055.py: seed and --terms phrases are exempt from the template-clique drop. Witness: ais86a dropped the seed
'navigational status' and the given phrase 'speed over ground'; ais86b kept both and the top edge became moored--navigational status,
the hotelling sub-mode distinction the EPA guidance makes. Run python hh_reading_graph.py --selftest after the patch (the sandbox copy
omitted the selftest body; the repo copy has it).

Still open, next turn (not done this turn, stated so): the fig 10 year-aggregation contradiction against the day-only claim; SO2 and
traffic distribution and space-time diagnostics; the six prose columns in the prelim PDF to be moved into SIGNPOST derivation boxes;
inventory refresh after this pull (hh_inventory3.py) so inventory_3roots.csv records the new files.
