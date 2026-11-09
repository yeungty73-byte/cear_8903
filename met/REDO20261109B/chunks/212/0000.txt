## AQ. Block length on 79-day windows: the four-week rows, the artefact, and the interval of record (CEAR v1.0.23, 2026-10-14, Fable; TeX v7.100x = b0185e8, 407,967 chars, 3e7e277e33cf)
Sources: TL's paste of the block_weeks=4 window_contrast rows of met/hh_night_grid_v2.csv; hh_tada_extract_summary.py v0.2 (which does not
contain the tab:tadawin bootstrap -- that code was v0.1's and was lost with its sandbox); hh_tada_window.py v0.1 fixture runs this turn.

### AQ.1 What the four-week rows show
Night, post26-ctrl25, four-week blocks: Brampton E -1.86 pp [-2.63, -1.25], Brampton W -0.81 [-1.82, -0.11], Louisville E -0.42 [-0.81, -0.02],
Louisville W -0.73 [-1.26, -0.12] -- all four now exclude zero where at one-week blocks two did. Against summer24 and pre26 every night
contrast still crosses zero. Dusk: Brampton E +3.09 [+2.44, +3.65], W +2.38 [+1.72, +3.34] against ctrl25; +1.75 [+0.63, +2.54] and
+1.31 [+0.65, +2.22] against summer24; +1.27 [+0.77, +2.20] against pre26 (W crosses); Louisville W -1.84 [-2.40, -1.36] against summer24.
Every four-week interval is narrower than its one-week counterpart.

### AQ.2 Why narrower is wrong, shown on a fixture
A 79-day window holds 57 weekdays: twelve one-week blocks, six two-week, three four-week. On an AR(0.6) daily series with a planted +30
step (Monte Carlo sd of the window contrast 9.7, 95 percent width 37.9 over 400 replicates), the calendar-block bootstrap gives widths
34.1 / 25.6 / 17.3 at one / two / four weeks and the moving-block bootstrap (Kunsch) 28.7 / 24.5 / 18.6: both narrow as the block grows,
because a resample of three blocks has ten distinct outcomes and a variance biased down by (k-1)/k, and the moving scheme still draws
only ceil(n/L) blocks. The night grid's block_weeks=4 rows are that artefact; their exclusion of zero on Louisville is not evidence the
one-week rows lacked. The v7.100x Note's instruction to read the two- and four-week rows pointed the wrong way and is corrected in
v7.100y (patch_v7100y.py).

### AQ.3 The interval of record
Difference of window means with AR(1) effective sample sizes, n_eff = n(1-rho)/(1+rho) from the lag-1 autocorrelation of the within-window
residual, and a t critical value on n_eff(post)+n_eff(base)-2: coverage 0.94 on the fixture over 300 Monte Carlo windows (one-week
calendar blocks about 0.85; Bartlett HAC at bandwidth 5, 0.89). It is the count-side form of the Driscoll--Kraay correction the receptor
side already uses, which is the consistency the manuscript wants. hh_tada_window.py v0.1 computes it beside the one/two/four-week
calendar and moving-block intervals for every station and contrast (post26 minus pre26, ctrl25, summer24), writes
met/tada_window_blocks_v1.csv, and its selftest reproduces the +30, the collapse (34.1 -> 17.3) and the ar1_neff width (38.4 against 37.9).
tab:tadawin's intervals are to be re-cited from the ar1_neff rows once TL runs it; tab:heavydose (hh_tada_season.py) and hh_night_grid_v02
owe the same interval, and the Fig. 17 caption keeps its one-week numbers until then rather than moving to the four-week row.

### AQ.4 Open
(1) run hh_tada_window.py and paste the printed legacy/approach table; (2) attach met/hh_count_covdiagnostics_v2.csv whole; (3) the compiled
PDF's figure numbering for TL's "Fig 10" question (the fig:porttrend caption stands, AP.2).
