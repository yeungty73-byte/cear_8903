# Count/night v2: initial interpretation from TL's console, 2026-10-14

Both script selftests and data runs returned zero; all seven expected CSVs were fresh.
No figure or TeX was rebuilt in this interpretation.

Night estimand: mean daily all-vehicle volume share in 20:00-05:00 on jointly complete
weekday dates. Common sample sizes: summer24 51/57, ctrl25 57/57, pre26 56/57,
post26 57/57. The displayed one-week-block intervals are pointwise, not simultaneous.

Against ctrl25, Brampton E falls 1.862 percentage points, interval [-2.664,-1.054].
Against summer24, its interval crosses zero; all four pre26 comparisons cross zero.
Louisville W's ctrl25 upper endpoint is -0.005 percentage points: treat this as
boundary-sensitive, particularly with 600 draws and block-length sensitivity pending.
No channel has a one-week interval excluding zero against both pre-year baselines.
This is not an equivalence result and is not a causal connector effect.

The original 18:00-06:00 and new 20:00-05:00 bins are different estimands. The removed
hours are 18:00, 19:00 and 05:00. On identical support their share, added to the core-night
share, recovers the original overnight share exactly. Compute this identity on aligned
records before allocating a change to transition hours; do not subtract differently
supported or differently weighted summaries as though they were identical.

The pasted covariance excerpt is only summer24 Louisville/I-516, not the full report.
It contains ratio diagnostics retaining only subsets of 600 draws and four-week rows
with only three blocks. Do not interpret an interval excluding kappa=1 after guarding
its denominator as a calibrated separability rejection. Prefer the additive covariance
diagnostics; inspect windows, residualization, lags, block count, and block-length sensitivity.

Needed before caption replacement: the complete night grid (all block lengths and drift
rows), coverage table, joint-correlation table, and complete covariance diagnostics.
