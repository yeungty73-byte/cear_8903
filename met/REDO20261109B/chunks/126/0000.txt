## METHOD_NOTES GP -- 2026-10-21 (CEAR v1.0.33, turn 19) -- v0.1.1 loader, patch_fig10 v0.2 with --from-tag, the fig:westside apply sequence, F10 at month grain for fig:so2cp

Failure and fix. scale_decomp_so2_1002 and _pm25_1002 died on KeyError 'parameter_code': met\aqs_daily\d_1999_2026_plus_epd_v1.csv carries
site,poc,param,duration,date_local,mean,max,... (and is 88101 only, by its sibling's name d_1999_2026_88101.csv), while aqs_westside_daily_1999_2026_v1.csv
carries the full AQS header. patch_scale_v011 adds a column-alias table, prints the row count after each filter, and stops with a message instead of a
traceback. SO2 therefore runs on the westside file; PM2.5 on either (both in the cmd block, so the two files can be compared on 88101 at 1002).
patch_fig10_f10 v0.2: --from-tag composes the caption sentence from met\scale_decomp_<tag>.csv and met\year_effect_<tag>.csv (latest year against the
base year, grade with the underscore escaped); an idempotence guard refuses a caption that already carries 'Rule F10:'. Target label fig:westside. The
tag for that figure is pm25_1002_west (westside file, 88101, 1002, 24-HR BLK AVG, POC min) -- the FRM series the figure draws; the T640 and the two
other monitors are not covered by one tag and the caption says so through the share for 1002 FRM only (stated, not hidden).
F10 at month grain (new, for fig:so2cp): the monthly p99 of hourly SO2 is a within-month order statistic; the admissible caption line is the between-month
share of the hourly variance and a note that p99 of n ~ 720 hours has a sampling width that the hourly bootstrap (one-week blocks, rho near 0 for PM;
to be measured for SO2) supplies. Implementation queued as hh_scale_var_decomp --grain hour (v0.2): nesting hour < day < week < month.
Assumptions unchanged from GO; one added: the alias loader assumes a column named 'mean' is the daily arithmetic mean (true for d_1999_2026_*; the
header of any new file is checked against bigcsv_profile_v1.csv before it is passed).
Sequence for this turn's cmd block: patch -> selftest -> four real runs -> fig listing unchanged -> apply on fig:westside from tag pm25_1002_west ->
hh_tex_hygiene -> compile -> log check (D20) -> pushdoc.
