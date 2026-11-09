## AO. SO2 at 1002 and the Drakewell counts through the screening battery (hh_metric_screen.py v0.1, run 2026-10-14; CEAR v1.0.23, Fable)
Sources: met/hh_metric_screen_so2_v1.csv (complete), metric_screen_stdout_v1.txt (the connector returned the SO2 block and the count rows for
030159, 290103, 290178 and the first half of 290189; the legacy-street rows 510107, 510649, 510129, 511113, 510138 are beyond its truncation
and are read next turn from a findstr paste).

### AO.1 SO2 1002, hourly ppb, 2024-01-01 to 2026-09-01, n = 22,383 valid hours
Distribution. Median 1.2, q95 3.0, q99 13.9; skewness 9.8, excess kurtosis 134. 87.5 percent of hours are at or below the 2 ppb MDL. Above the
MDL (n = 2,788) the log values still carry skewness 1.5 and excess kurtosis 1.5 with median log 0.96 (2.6 ppb) and q99 log 3.57 (35 ppb):
the above-MDL hours are themselves a mixture of a near-MDL body and an episode tail, not one log-normal population. Reading. The record is a
censored, intermittent episode series, not a continuous concentration field. A mean of SO2 at any level is a mean of a floor with a tail on
it, so the admissible statistics are the exceedance frequency (share of hours above MDL) and the magnitude of the exceeding hours -- the two
hh_port_trend.py already carries as share_ge_mdl and mean_ge_mdl -- and the 8.4.4/8.4.5 episode language is the correct form for this
metric; a monthly or yearly SO2 mean is not.
Seasonality. Hour-of-day explains 2.5 percent of variance, month 3.2, day-of-week 0.1, the hour x month interaction 2.0; the residual is 94
percent. Reading. There is no diurnal or seasonal profile to pool or to lose; the diurnal argument that governs PM2.5 (midday unstable
maximum) does not transfer to SO2 at this site, and the stack-tracer reading (S, Seinfeld p. 989) is consistent with a signal that arrives
when the plume does and not on a clock.
Dependence. Residual acf 0.72 at 1 h, 0.23 at 24 h, 0.12 at 168 h; first lag with |acf| below 0.1 is 32 h. Reading. Episodes persist for a
day and a half; any block bootstrap on SO2 hours needs blocks of two days or longer, and the 24-h and 168-h autocorrelations are what a
weekday-cycle reading would mistake for a schedule.
Aggregation ladder (between-level share of total variance). Day 0.33, week 0.16, month 0.11, year 0.05; median within-day CV 0.18, within-month
1.21, within-year 1.65. Reading. The day already discards two thirds of the variance and the year 95 percent; the SO2 ceiling sits below the
PM2.5 ceiling -- at the hour, organised into episodes -- and the figure that compares SO2 across windows must compare episode counts and
magnitudes, not means. tab:so2 and fig_so2cp are to be audited against this before any sentence in 8.4.5 is kept.

### AO.2 Counts, non-legacy stations (weekday window rows only, via hh_count_septest.load_daily)
Month explains 1--5 percent and weekday 7--57 percent of the variance of heavy and total counts at 290103, 290178 and 290189 (n = 199--222
weekdays); 030159 has 17 rows and is not read. Residual acf at one business day is 0.04--0.41, at seven 0.17 or less, and the independence lag
is 1--5 business days. Between-level share: week 0.15--0.41, month 0.03--0.22, year 0.00--0.06. Reading. On the counts the dominant structure
is the weekday, not the season; one-week blocks (the bootstrap's choice) exceed the independence lag on every channel read so far; monthly
aggregation keeps a fifth of the variance at most and the year keeps none, so the count ceiling is the week, and the heavy-dose-by-month
remark after tab:tadawin (v7.76) and the heavy-vehicle year-on-year ratios (x1.52, x0.75) are month and year statements made on a series
whose month and year levels hold 3--22 and 0--6 percent of its variance. They are to be restated as weekly-block contrasts or withdrawn
when the legacy-street rows confirm the pattern.

### AO.3 Figure 10 (fig_port_trend) anchors
findstr found no "by year" and no "excess_12m" in the TeX, so the by-year sentence is not in the manuscript; the caption at L1552 is the one
object left to audit for the monthly-vs-yearly basis. Its text is requested.

### AO.4 Carried into the TeX this turn (patch_v7100w.py)
Figure 17 caption rebuilt on the v2 tables; the 8.2.1 sentence rebuilt as one period; the count-side separability Oath as a two-argument dlw
after the Louisville-arc multiprocess line. Not carried: the SO2 ceiling sentence (8.4.5 anchor needed) and the count ceiling sentence
(legacy rows needed).
