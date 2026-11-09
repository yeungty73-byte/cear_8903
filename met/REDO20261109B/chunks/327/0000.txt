## READING_NOTES GQ -- 2026-10-21 (CEAR v1.0.33, turn 20) -- the turn-19 run read back: PM2.5 at 1002 under F10, SO2's real location, what the inventory already held on SO2 distribution

PM2.5 1002, 24-HR BLK AVG, POC min, westside file (scale_decomp_pm25_1002_west_stdout.txt): n 2989 over 2017-2026, so the 1002 FRM-equivalent daily record
begins in November 2017 (52 days), not 1999 -- the 1999 start of fig:westside belongs to 0017 and 0091. Skew 2.20 identity, 0.25 log -> log scale.
Shares: year 0.035, month-in-year 0.122, week-in-month 0.264, day-in-week 0.579: the annual bars carry 3.5 per cent of the variance; week and day
carry 84 per cent. Year effects relative to 2017 (a 52-day base, which v0.2 now forbids): 2018 -0.17 [-0.31, -0.07] SUPPORTED_NEG, 2020 -0.13
SUPPORTED_NEG, 2024 -0.25 [-0.38, -0.15] SUPPORTED_NEG, 2025 -0.19 SUPPORTED_NEG; 2019, 2021-2023, 2026 UNRESOLVED. Raw annual means 10.75 (2017,
52 days), 8.46, 8.97, 8.91, 10.16, 9.69, 9.51, 8.08, 8.53, 8.91. Read: against a November-December base every year looks lower because the base is a
winter fragment -- the seasonal harmonics cannot absorb a base year that has no summer. With base 2020 (first >= 300-day year) the contrasts are to be
re-read; the caption already in the TeX (turn 19) carries the 2017 base and is replaced by --replace in the cmd block.
Partial years: 2017 (52), 2022 (279), 2026 (243 to June 30) are flagged; 2018 (315), 2019 (318) pass the 300-day rule but sit near it.
SO2 daily does not exist in met\aqs_daily (the westside file is 88101 only: 0 rows for 42401). SO2 hourly exists at met\aqs_region\hourly_42401.csv.gz
(full AQS header: site_number, date_local, time_local, sample_measurement, detection_limit, qualifier) and met\aqs_hourly\h_42401_2024..2026.csv
(site, poc, param, duration, datetime_gmt, value, qualifier). The inventory also holds met\screen_parity_so2_v1.csv with share_nonpos, skew, skew_log,
boxcox_lambda, eta2_month, rho1, n_eff per site and metric, and hh_aggaudit_so2_M1..M5 (skew, excess kurtosis, Shapiro p raw and log, cool-warm
contrast, site interaction, quarter balance, p99 over p50 with share >= MDL) -- the SO2 distribution and space-time diagnostics were run before
(turn-era FX-GB) and the claim 'we did not diagnose SO2' in the turn-18 brief is therefore too strong: what was not done is the F10 scale
decomposition with the hour-in-day share, which v0.2 --hourly supplies, and the join of those audits to fig:so2cp's caption.
AIS hotel (scale_decomp_ais_hotel_stdout.txt) was staged; its shares are read next turn beside transit.
