
## METHOD_NOTES add EQ -- 2026-10-18 12:28 CDT (13:28 EDT) (CEAR v1.0.29)  [private]

### 1. Field run (TL, v0.2): TEMPO field grid too coarse for HOLC contrasts
Groups: NG 388, HHEJ 6, D 1, AB 1, E 1 -> every contrast TOO-THIN; Moran I 0.84 (SPATIAL). Descriptive only: HHEJ 0.27e15 above the
mapped-area mean. Weights fell back to 1 (no population column recognised in met/acs_bg_chatham_v1.csv). Remedy: the Lane block file.

### 2. Lane extended data (TL obtained): placement and handling
open_data/lane2022/: lane2022_README_HOLC_all.txt, lane2022_HOLC_pwms_20220304.xlsx (commit), lane2022_HOLC_all_20220304.csv (182 MB,
.gitignore; GitHub refuses files over 100 MB). hh_lane_savannah.py: inspect -> extract (chunked, Savannah GA rows) -> pwm (PWM by grade,
Lane intraurban statistic, published Savannah rows printed beside, check X1 within 1%). Native selftest passes on a fixture.
Rule before the block-level Bayesian step (written now, run after inspect gives the column map): Bayesian bootstrap over block groups
(Dirichlet weights x block population) for PWM contrasts D-A, D-B, C-A and intraurban I_D, I_A; HHEJ blocks (via the receptor polygons)
against other D blocks; within-grade race split. Grade by dr:grade.

### 3. Demetillo design on TEMPO pixels (hh_diesel_disparity.py v0.1)
sat_tempo/pixels.csv.gz header: time_utc, lat, lon, no2_trop, flag, cloud, sza, good, file -> scan-level, usable. Groups HHEJ vs CITY (<= 12 km)
vs OUT; Tue-Fri vs Sat-Sun, Mondays dropped, seasons apart; week-block Bayesian bootstrap; DISPARITY and DIESEL-SHARE graded; R reported.
Checks Q1-Q4. Native selftest: planted weekday-only excess -> R 0.68 (planted 0.69).

### 4. Build
Local build succeeded (TinyTeX 2025 frozen archive): 2 lines -- microtype warning at preamble line 206 (preamble font setup, cosmetic,
to be confirmed from the log text) and an overfull vbox on page 52 with no input line (page-level). Directive 15 open until the log lines are seen.

### 5. Directive audit
Kept 1 (die86a native), 2 (Q-EE1..5 -> design), 3, 4, 5, 6, 7, 9, 10, 11, 14, 16, 18 (main at 296d7c5; EE, EQ free), 19, 20, 21, 22, 23, 24.
Not this turn: 8, 17; 15 partly.
