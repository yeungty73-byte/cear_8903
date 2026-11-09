## BI. Count-side covariance, all four windows and three pairs, from met/hh_count_covdiag_summary_v1.csv (1,260 rows of 2,100; 228 intervals excluding zero) -- METHOD_NOTES, CEAR v1.0.23, 2026-10-14, Fable
Read so far (the stdout head, ctrl25 only; the summary CSV is on main after TL's push and the other windows are read from it next).
ctrl25, Brampton--Louisville: crosscov_asymmetry +0.32 at lag 3 (1-wk blocks, [0.01, 0.67]; weekday-linear +0.36 [0.02, 0.79]) and +0.20 at lag 7
(2- and 4-wk blocks); rho_BA(3) = -0.33 [-0.64, -0.08] under both residualizations and both block lengths -- Louisville three business days
earlier relates negatively to Brampton today; separability residuals excl. 0 only at lag 7 with three blocks (not carried) and residual_b at
lag 3 (-0.05, barely). Unchanged from AN.5.
ctrl25, Brampton--Grange: asymmetry +0.33 at lag 7 under every block length and both residualizations ([0.09, 0.68] at 1-wk); rho_AB(3) = -0.16
[-0.34, -0.03] (Brampton three days earlier relates negatively to Grange today); rho_BA(7) = -0.19 [-0.43, -0.03]; separability residuals at lag 7
positive (+0.24, +0.23) and at lag 3 negative (-0.19), both excluding zero under 1-wk blocks -- the one pair where separability fails at a
lag that one-week blocks resolve. Reading: Brampton and Grange are not space--time separable at the weekly scale on the 2025 control; their
joint residual has a lead--lag structure the MDM's "parameters independent across nodes" assumption does not carry.
ctrl25, Louisville--I-516: rho_BA(1) = +0.12 to +0.19 excluding zero under both residualizations (I-516 one business day earlier relates
positively to Louisville today); asymmetry crosses zero at 1-wk blocks; the 4-wk rows (three blocks) are not read.
Reading across the three pairs on ctrl25: every directional statement the counts yield is at the 1--7 business-day scale and is conditional
on one window; the sign pattern (L leads B negatively at lag 3; B leads G negatively at lag 3; I leads L positively at lag 1) is consistent
with a single mechanism -- approach-road volume one to three days ahead of the legacy-street volume, in opposite sign -- and is the
hypothesis the summer24, pre26 and post26 rows either repeat or break. Status in tab:adm: none; the 8.2 Oath line gains the Grange pair's
non-separability once the four windows are read together.
