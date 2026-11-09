## METHOD_NOTES add FJ -- 2026-10-19 14:20 CDT (15:20 EDT) (CEAR v1.0.30, second session)  [private]
### TL run (13:56 CDT): W4 on the 1002 windows, tau grid to 365
| event | smoke days out | all days | n | Pr(c > 0) | Pr(b < 0) | tau mode | tau share |
| 2022-08-31 JDP extension | unresolved | unresolved | 559 | 0.023 | 0.027 | 365 | 0.97 |
| 2023-07-26 DDI | SPIKE-REFRACTORY | REFRACTORY | 580 | 0.966 | 0.997 | 365 | 0.95 |
Smoke days excluded: 47 of 821 (Medium or Heavy at any site). W4_agree is false for 2023: removing smoke days raised the spike term over the
threshold (0.89 -> 0.97) while the refractory term held (0.994 -> 0.997).
Reading, which overrides the labels: tau sits on the 365-day grid edge with 0.95-0.97 of its mass, as it sat on 180 before the grid grew.
A 'spike' with a 365-day decay inside a 364-day post-window is a near-linear decline, so c and b are two names for one slow fall: at 1002
PM2.5 falls through the four quarters after July 2023 relative to the four before, with no short spike. The 2022 result has the same tau
and the opposite sign (Pr(b < 0) 0.027 means Pr(b > 0) 0.97): a rise through the year after August 2022, i.e. the same hump viewed from
its other side (the two windows overlap by eleven months, FF). The pair therefore describes one hump in 1002 PM2.5 centred near mid-2023,
and nothing in the model distinguishes a connector effect from the regional PM2.5 course of 2022-2024 (the 2023 fire season raised the
Southeast's summer; the smoke mask removed 47 days but not the regional background).
Rule, fixed now, before any panel: W5 regional control. The series enters as y_t - r_t with r_t a daily PM2.5 record at a regional AQS
site outside the Savannah airshed but inside the Southeast background (candidates in met/aqs_region_*: Brunswick 13-127, Charleston
45-019, Jacksonville 12-031), chosen by the longest overlap; verdicts are graded on the differenced series; the raw-series result is kept
beside it as Descriptive. Patch openwin v0.2 adds --control FILE --control-col with the same tolerant column matching. The tau edge rule (EQ)
stands: a share on the grid edge is 'decay scale at the grid edge; trend, not spike'.
### AIS 2024-2026: route found in the documentation
The --probe returned 404 on every zip name for 2025, as the Hub implies: 2024 on are daily CSV.zst, listed behind a 'See File List' link the
page renders in the browser, and the 2024 monthly zip we pulled is a legacy mirror. Two routes, both under directive 21:
(a) TL copies the 2025 'See File List' link (right-click in the browser) and pastes it; hh_ais_pull v0.3 follows that listing and reads
.csv.zst through the zstandard package (installed).
(b) AccessAIS: draw the frame box (lat 31.85-32.25, lon -81.25 to -80.55), dates 2024-01-01 to 2026-06-30, download the clip (well under
2 GB), place it in open_data/ais/; hh_ais_pull gains --local FILE to run reduce() on it. Route (b) needs no URL discovery and is the one
proposed; the plan is this paragraph, reviewed by TL before the click.
### Cleaning
The command line that appended FH also carried the autopush line on the same line (a missing newline in the paste), which cmd then
parsed as file names; nothing ran twice and nothing was damaged; FH is appended once (the second type was a repeat and appended again --
remove the duplicate block with the run block's line below).
