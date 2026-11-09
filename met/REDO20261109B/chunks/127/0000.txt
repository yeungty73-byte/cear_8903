## METHOD_NOTES GQ -- 2026-10-21 (CEAR v1.0.33, turn 20) -- F10e base year, F10f hourly reduction, caption replace, D20 trace of the t19 compile

F10e. A year enters the year-effect design only with >= 300 days (--minday); the base is the first such year; partial years stay in the variance
shares (they are data) and are printed in the caption as flagged. Reason: the turn-19 caption compared every year to a 52-day November-December
2017 fragment; the two harmonics are identified across the full years and cannot rescue a base with one season.
F10f. Hourly input is reduced to daily means with >= 18 valid hours (--mincov); the hour-in-day share of the hourly variance is printed first (identity
scale, because hourly SO2 has a mass at and below the MDL and zeros are not logged); the daily series then follows F10a-e. For fig:so2cp the rule is
that the monthly p99 is a within-month statistic of the hourly law; the caption carries the hour-in-day and month-in-year shares and the share >= MDL
(already in met\hh_aggaudit_so2_M5_v2.csv) rather than a year effect. Timestamps: datetime_gmt minus five hours (fixed EST, J2), or date_local + time_local.
Implemented and tested: hh_scale_var_decomp v0.2 (full file replaces v0.1.1): selftest is a FIXTURE test -- a 2020-11-01 start makes 2020 partial, base
moves to 2021, the 0.25 shift is recovered as 0.221 [0.154, 0.280] SUPPORTED_POS, the null 2022 contrast is UNRESOLVED; the hourly fixture (8,760 hours
with every seventh value missing) reduces to 365 days with hour-in-day share 0.98 (scale_decomp_v02_selftest_stdout.txt). patch_fig10_f10 v0.3 adds
--replace (removes the existing F10 sentence by regex, then rewrites) and names the base year from the year_effect CSV; fixture passed.
D20 trace of the turn-19 compile (prelim_log_t19_warnings.txt): (1) microtype 'Unable to apply patch footnote' at input line 206 -- a package-level
notice from microtype against the footnote macro, not a document fault; justified, left. (2) tcolorbox 'upper box part has become overfull' at input
line 1316, 3.0 pt -- a box in the fig:so2nwr neighbourhood (lines 1455 region is so2nwr; 1316 is before it, the fig:neutralslice or ladder block); to
be traced to the exact environment by printing lines 1300-1320 (cmd block) and fixed by a breakable option or one line less; not yet fixed. (3) Overfull
vbox 3.0 pt while output active -- the same box. Hygiene: 0 residual hits, 0 private-speech edits (tex_hygiene_t19_stdout.txt).
Assumptions and checks for v0.2: (i) the fixed EST offset is exact for AQS datetime_gmt (AQS reports standard time); (ii) 18 of 24 hours is the AQS
75 per cent completeness criterion; (iii) the year effect is identified only across full years -- a series with fewer than two full years returns None
and the caption says 'single year'. Queued: v0.3 prints adjacent-block residual rho for the BB; a censored (Tobit-type) treatment for SO2 days at the MDL.
Still open from GM: SO2 and traffic space-time (CBPF); SIGNPOST columns; maneuver mode; 2025 columns; W4; log-log plot; Z4; B1; W5 throughput; J5.
