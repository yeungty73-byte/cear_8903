# METHOD_NOTES 2026-11-10b: ISYE 6420 credibility, checks after commit 8fd7017

## Class 83, year 2 payroll (was UNCERTAIN)
- The scan prints 30.58. 315; the page image could not be decoded (JBIG2), so the cell was tested against the printed statistics.
- With 3058.315 the Buhlmann-Straub values equal the book: 0.19540, 0.00062318, 313.55, 0.039499.
- 3053.315, 3068.315, 3038.315, 3008.315, 3858.315 and 305.8315 all break the match; 3058.815 breaks the eighth decimal of tau^2.
- Status: resolved to within about 0.4 of 3058.315. The third decimal is not identified by this test.
- Side effect: any error of a few payroll units in a large class in years 1-6 would break the same match.

## M3 NegBin-Lognormal (checks the Gamma shape of class rates)
- log theta_i ~ N(m, s^2); m ~ N(-3, 2^2); log s ~ N(0, 2^2); log phi ~ N(2, 2^2). Same sampler, seed 1.
- Largest split R-hat: M2 1.005 (this run), M3 1.002.
- Year-7 log score: M2 -335.25, M3 -335.62; difference -0.37, standard error 0.58. Not distinguishable.
- 90 percent interval coverage: 112 of 128 for both. Error (8.14): M2 13.00, M3 12.35.
- Randomised PIT, Kolmogorov-Smirnov p: M2 0.30, M3 0.29. Uniformity not rejected.
- Largest change in a class mean: 50 percent, class 70 (zero claims on payroll 287.9). Zero-claim classes depend on the prior shape near zero.
- Action: M2 kept as primary; M3 reported as sensitivity; zero-claim classes flagged.

## Correction
- Coverage of 112 of 128 is not evidence of narrow intervals: expected 115.2, binomial sd 3.4.
- Poisson-Gamma at 107 is 2.4 sd low; plug-in Buhlmann-Straub at 104 is 3.3 sd low.
