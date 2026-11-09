## METHOD_NOTES GO -- 2026-10-21 (CEAR v1.0.33, turn 18) -- fig 10 contradiction resolved by rule (F10a-d), distribution diagnostics, hh_scale_var_decomp v0.1, patch_fig10_f10 v0.1

The contradiction. sec:st establishes that the hourly law is non-Gaussian, spatially separable only up to the day, and seasonal, so inference
stops at the day; fig 10 displays annual means as if a year were an admissible unit. Resolution: an annual mean is a descriptive location of a
seasonal mixture, admissible only with its between-year variance share printed beside it (F10a); a cross-year statement is inferential only as
the year effect of the daily model with two harmonics, day-of-week and holiday, Bayesian bootstrap over two-week blocks (F10b, EN); the raw
annual difference stays beside it as the old method. Working scale by diagnostics (F10c): log when skew > 1, skew(log) nearer 0 and <= 5 per
cent non-positive values; zeros and sub-MDL counts printed, never silently logged (SO2 at 1002 has many sub-MDL days: expect the identity scale
or a censored treatment in a later patch). Grades under tab:programme (F10d).
Implemented and tested natively: hh_scale_var_decomp.py v0.1 -- nested day<week<month<year sums of squares, scale diagnostics, year-effect BB.
The selftest is a FIXTURE test (3 synthetic years, lognormal, two harmonics, a 0.25 log shift in 2023): within-year share 0.96, shift recovered
0.230 [0.167, 0.287] SUPPORTED_POS, null 2022 contrast UNRESOLVED (scale_decomp_selftest_stdout.txt). Not yet run on real series: that is the
cmd block (SO2 42401 and PM2.5 88101 at 1002, 24-HR BLK AVG; AIS transit and hotel 2023) -> met\scale_decomp_*.csv, met\year_effect_*.csv.
patch_fig10_f10.py v0.1: read-only mode lists every figure environment with ordinal, label and caption head and flags annual/yearly captions, so
the label of 'fig 10' is read from the file rather than guessed; --apply appends the F10 sentence (share, year effect, back-link to sec:st) to
one labelled caption with a .bak; fixture test passed (fig10_patch_fixture_stdout.txt). The TeX itself is not touched this turn: the patch runs
after hh_scale_var_decomp has produced the numbers, then hh_tex_hygiene.py and the compile (D20).
Assumptions and checks: (i) the nested decomposition needs near-complete years -- days per year are printed and a year under 300 days is flagged;
(ii) BB over blocks assumes exchangeable two-week blocks after the harmonics -- adjacent-block residual rho to be printed in v0.2 (queued);
(iii) the log scale assumes multiplicative error -- rejected by F10c when non-positives exceed 5 per cent.
Traffic-pollution foundation (outstanding item), formalised for the SIGNPOST panel from Karner Q1, Q4, Q5:
  Let d(r) be the distance from receptor r to the nearest truck corridor and S the stable-night indicator.
  P1 (daytime gradients end at 115-570 m)  and  not S  and  d(r) > 570 m   =>  the traffic increment at r is within background noise.
  P3 (stable nights extend the reach to 2-3 km)  and  S  and  d(r) <= 3000 m  =>  a measurable increment at r is admissible.
  P2: PM2.5 is the weakest tracer, NO2 the strongest daily tracer.
  Therefore the community-scale traffic test is a conditional contrast (S = 1, sector from corridor) against (S = 0, same sector), by receptor,
  NO2 (TEMPO) primary and PM2.5 secondary; the perimeter street names from Kait populate d(r).
