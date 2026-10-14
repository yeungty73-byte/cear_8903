## AN. Count/night v2 read in full, Figure 17's standing, and the aggregation ceiling applied to the figures that ignore it (CEAR v1.0.23, 2026-10-14, Fable)
Sources read off main at 041f30c: met/hh_night_grid_v2.csv (block 1 and block 2 rows complete; block 4 rows truncated by the connector),
met/hh_night_jointcorr_v2.csv (complete), met/hh_count_covdiagnostics_v2.csv (ctrl25 Brampton--Louisville, both residualizations, lags 1/3/7,
blocks 1/2/4; the summer24/pre26/post26 windows and the B--G, L--I pairs are beyond the connector's truncation and are read next turn from an
attachment), COUNT_NIGHT_INITIAL_READING_v2.md, NIGHT_GRID_v02_SPEC.md, night_grid_stdout_v2.txt, hh_night_grid_v02.py, hh_port_trend.py.

### AN.1 Night share, 20:00--05:00, mean daily all-vehicle share on jointly complete weekdays
Levels (block 1): Brampton E 0.117 (summer24), 0.129 (ctrl25), 0.112 (pre26), 0.111 (post26); Brampton W 0.119, 0.120, 0.107, 0.112;
Louisville E 0.082, 0.080, 0.082, 0.076; Louisville W 0.090, 0.093, 0.089, 0.085. The night share on Louisville is two thirds of Brampton's
in every window; the ordering of the streets is a fixed property, not a window effect.
Contrasts whose one-week-block interval excludes zero: post26-ctrl25 Brampton E -1.86 pp [-2.66, -1.05]; post26-ctrl25 Louisville W -0.73 pp
[-1.72, -0.005], boundary; post26-summer24 Louisville E -0.58 pp [-1.18, -0.08]. Against pre26, all four night contrasts cross zero. No channel
excludes zero against both pre-year baselines. Block-2 intervals widen the ctrl25 levels on Brampton E and do not reverse any sign.
Reading. ctrl25 is the high-night window on Brampton (0.129 against 0.112--0.117 in the other three), so the only clear night contrast is a
contrast against the one window that sits above the rest, which is the A2 one-baseline problem the spec anticipated. The night share of
post26 is within the range of its three predecessors on every channel.

### AN.2 Where the post26 difference actually lies: dusk, not night
post26-ctrl25 dusk (17--20) Brampton E +3.09 pp [+2.29, +3.79], Brampton W +2.38 pp [+1.45, +3.39]; post26-summer24 dusk Brampton E +1.75 pp
[+0.92, +2.54], Brampton W +1.31 pp [+0.17, +2.43]; post26-pre26 dusk Brampton E +1.27 pp [+0.60, +1.98]. Brampton's dusk share rises
against all three baselines in the eastbound channel and against two in the westbound. Louisville's dusk share falls against summer24
(E -1.26 pp [-2.12, -0.26]; W -1.84 pp [-2.56, -1.19]) and is flat against ctrl25 and pre26. Louisville's day share (08--17) rises against
summer24 (+1.89 and +1.82 pp, both excluding zero) and against ctrl25 eastbound (+0.91 pp [+0.19, +1.84]).
Reading. The one shift that survives every baseline is a redistribution of Brampton's weekday profile toward 17--20, with Louisville's
profile moving toward 08--17. Neither is a night increment. The dusk bin is the bin AE-2 (Seinfeld p. 950) places at the stability transition,
so the physics cannot classify the hours in which the count shift sits; the count side can report the shift, the receptor side cannot yet
attach a sink to it.

### AN.3 Within-window stationarity (second half minus first half)
Night: summer24 Brampton W -1.76 pp [-2.81, -0.87] (block 1 and 2) and pre26 Louisville E -1.08 pp [-1.84, -0.09] exclude zero; the rest cross.
Dusk: pre26 Louisville E -2.47 pp [-3.60, -1.48]; day: pre26 Louisville E +1.79 pp [+0.39, +3.21]; dawn: pre26 Louisville E +1.76 pp
[+0.94, +2.30]. post26 is stationary in every bin and channel. Reading. The pre26 window drifts on Louisville eastbound within its 79 days;
the ctrl25 and post26 windows do not. A pre26 contrast on Louisville E is therefore a contrast against a moving baseline, and the summer24
night drift on Brampton W is a second instance. The pooled hour-of-day profile within a window is admissible for post26 and ctrl25 and is
not admissible for pre26 Louisville E.

### AN.4 Joint intervals: the channels are coupled under the bootstrap
Correlation of the night-contrast draws across channels (post26-ctrl25, block 1): Louisville E--W 0.84, Brampton E--W 0.65, Brampton E--Louisville
E 0.56, Brampton E--Louisville W 0.55, Brampton W--Louisville E 0.47, Brampton W--Louisville W 0.43. Against pre26 the cross-street
correlations fall to 0.12--0.35; against summer24 Brampton W--Louisville E is -0.02. Reading. Four pointwise intervals on four channels
are not four tests; the effective number is nearer two against ctrl25 and nearer three against pre26. The spec's joint-interval Oath is
owed and is now computable from these draws; a Bonferroni reading of the four night contrasts against ctrl25 leaves only Brampton E.

### AN.5 Count covariance diagnostics, ctrl25 Brampton--Louisville (the part the connector returned)
rho0 0.52 (window-mean residualization) and 0.49 (weekday-linear), intervals wide (block 1: [0.07, 1.07] and [-0.02, 1.11]). Cross-covariance
asymmetry positive at every lag, 0.16 (lag 1), 0.32 (lag 3), 0.20 (lag 7); its interval excludes zero at lag 3 block 1 [0.01, 0.67] and at
lag 7 block 4 [0.14, 0.25] and crosses elsewhere. rho_ba at lag 3 is -0.33 [-0.63, -0.08] (block 1) and [-0.68, -0.07] (block 2): Louisville's
residual three business days earlier is negatively related to Brampton's today. Separability residuals a and b are within +-0.15 of zero with
intervals that cross zero at lags 1 and 3 and exclude it narrowly at lag 7 block 4 (a [0.005, 0.39], b [0.005, 0.27]). kappa_guarded is
unusable: NaN at lag 3, 149--415 valid draws of 600. Reading. The additive diagnostics are the ones to carry, as the initial reading said. On
this window and pair the count residuals are consistent with separability at lags 1 and 3 and marginally not at lag 7 with three blocks,
which is too few blocks to carry; the asymmetry sign (Louisville leads Brampton at lag 3, negatively) is the first directional statement the
counts have produced, and it is exploratory, conditional on ctrl25 alone, and not causal. The three remaining windows decide whether the
sign persists.

### AN.6 The aggregation ceiling and the figures that cross it
Section 5/7's screening (kappa separability, Gneiting fit, Driscoll--Kraay bandwidth) licensed aggregation of the receptor record up to the
day and not beyond; the ceiling exists because the seasonal and diurnal components are resolved at the day and lost at the year. Two
figures in the current build aggregate past it. (i) The port-trend panel (hh_port_trend.py, fig_port_trend) computes a within-month contrast
(port-share days minus other days of the same month), which is admissible because each month's contrast is a difference between days of
one month and the seasonal mean cancels; the 12-month centred mean of that monthly series is a smoother and is also admissible; the
by-year table printed to the console (mean of monthly excesses by calendar year, port_days summed) is not, because it weights months
equally regardless of n_port_days and reports a yearly level after the screening said the yearly level is where the information is lost.
Remedy: the caption and 8.4 cite the monthly contrast and the trend coefficient h (share x t, estimated on daily data with month-of-year
effects, HC1 and month-block bootstrap), and the by-year sentence is withdrawn or restated as "the 12-month centred mean of the within-month
contrast", which is what the figure draws. (ii) Figure 17 v1 pooled hours within a 79-day window; v2's first/second-half rows (AN.3) are the
stationarity check the pooling needed, and they pass for post26 and ctrl25.
Two metrics were never screened at all: the SO2 hourly record at 1002 and the Drakewell daily counts. hh_metric_screen.py v0.1 (this turn,
selftest passes) runs the same battery -- distribution and log-normality above MDL, sequential variance shares for hour/dow/month and the
hour x month interaction, residual autocorrelation and the independence lag, and the hour -> day -> week -> month -> year ladder with the
between-level variance share -- so that the ceiling for SO2 and for counts is stated from the data before 8.4.5 or 8.2 aggregate either.
Spatial separability for SO2 is untestable with one site and is said so; for counts it is hh_count_septest's.

### AN.7 What Figure 17 may now be cited for
"Across the three pre-windows the weekday night share (20--05) on Brampton Road and Louisville Road is unchanged after the opening within
one-week-block intervals, except Brampton eastbound against the 2025 control alone; the shift the counts do record is Brampton's evening
share (17--20) rising by 1.3--3.1 pp against every baseline and Louisville's daytime share rising against two. The intervals are pointwise
and the channels are correlated at 0.4--0.8 under the bootstrap." Status in tab:adm: none changes. The caption lives in tex_staged/
fig17_caption_v2.tex and the 8.2 Oath line in tex_staged/sec82_count_oath_v2.tex until the live anchors are pasted.

### AN.8 Open before the next TeX patch
(1) attach met/hh_count_covdiagnostics_v2.csv whole (the other three windows and two pairs); (2) paste findstr /N for "fig:nightgrid",
"fig:porttrend" (or the port-trend label in use) and "by year" so the two captions and the by-year sentence can be anchored; (3) run
hh_metric_screen.py on the machine and paste the two printed tables; its outputs go to met/.
