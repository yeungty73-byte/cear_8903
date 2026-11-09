## CL. Register check 2 read: the neutral-slice relation is concave in X; the remedy is the scale, not the slice -- CEAR v1.0.24, 2026-10-15, Fable
hh_bridge_neutral v0.1.2 (the parallel session's decile check) on the record: lower-five-decile slopes 186 (og), 35 (hh), 36 (wv) against
upper-five 2.1, -16.4, 3.3 -- concave at every receptor, which is the y ~ log10 X relation tab:bridge found on all hours. Read natively from
met/hh_bridge_decile_v1.csv: on the all-hours decile means, a linear fit explains 0.56 (og) and 0.55 (wv) of the variance, log10 X explains
0.87 and 0.90, sqrt X 0.72 and 0.75. So a linear beta on this slice is a scale-dependent summary (the BE/BK reading of tab:bridge, now
confirmed inside the neutral slice), and every tercile ratio in the 8.3 sentence was computed on the wrong scale.
Remedy (hh_bridge_neutral_log.py v0.1, selftest passes on a planted log relation): rebuild X exactly as hh_bridge_neutral.main does, transform
x = log10(X + x0) with x0 = 1e-4 (the lowest-decile median), rerun analyse() -- same slice, same tercile rule, same block bootstrap -- and
apply the decile check on the log scale with a pre-registered pass of lower-five / upper-five slopes within a factor of two. Expected: tercile
ratios fall or hold (a concave relation inflates the light-tercile slope relative to the heavy one only when X ranges differ by tercile, which
they do little here), the wv coefficient stays positive in ug/m3 per decade of X, and the verdict `bridge' stands or falls on the right
scale. If the log-scale decile ratio still fails the factor-of-two rule, the relation is not a power law either and the next scale is the
kernel's own saturation form (X/(1 + X/X_half)), which is a question for the bridge, not for the slice.
TeX: v7.100ay states the verdict rule in sentential form and names the concavity and the re-run, so the 8.3 sentence no longer presents a
scale-dependent number as a property of the trucks; the numbers themselves are replaced when the log run is read.
Register after this turn: network shift -> remedied (block se); neutral-slice linearity -> VIOLATED, remedy running; diurnal block length ->
open (week-block variant next); posterior calibration of tab:pool -> open (simulation-based calibration, the p. 188 contour test).
References to find (for TL and Gemini): Talts, Betancourt, Simpson, Vehtari & Gelman 2018, "Validating Bayesian inference algorithms with
simulation-based calibration" (arXiv 1804.06788) -- the calibration test for tab:pool; Politis & Romano 1994, "The stationary bootstrap",
JASA 89:1303 -- the block-length-free alternative to the 3-week block; Lahiri 2003, Resampling Methods for Dependent Data (Springer) -- block
choice for short series; Hoerl & Kennard 1970, Technometrics 12:55 -- the ridge the collinearity line cites through Li et al.; Hoeting,
Madigan, Raftery & Volinsky 1999, Stat. Sci. 14:382 -- BMA, the lineage of C10 and of Li et al.'s DBMA; Malings et al. 2019, AMT 12:903 --
PurpleAir-class calibration transfer across sites (A4); Concas et al. 2021, ACM TOSN 17:20 -- the low-cost-sensor calibration survey Li et al.
lean on; Gelb 1974, Applied Optimal Estimation -- the Kalman reference for the DLM-as-adaptive-regression sentence.
