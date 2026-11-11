# METHOD_NOTES 2026-11-10: ISYE 6420 credibility, Klugman (1992) Data Set 2

Source: Klugman, S. A. (1992). Bayesian Statistics in Actuarial Science. Kluwer. Data on PDF pp. 190-201; analysis on pp. 132-136 and 158-159.
Script: credibility_ds2.py (numpy, pandas, scipy, pypdf). One run reproduces every number below. PyMC version not yet executed.

## Rules fixed before the runs
- Train on years 1-6, score year 7 (the split in the book, PDF p. 132).
- Hyperpriors: log mu ~ N(-3, 2^2); log alpha ~ N(0, 2^2); log phi ~ N(2, 2^2).
- Seeds: 6420 (grid draws), 1 (MCMC), 7 (predictive draws).

## Data
- 931 rows = 133 classes x 7 years; 15,621 claims in total.
- 130 classes and 767 class-years have payroll in years 1-6; 128 classes have payroll in year 7.
- 11 rows on PDF pp. 193 and 196 repaired by hand after OCR damage.
- UNCERTAIN: class 83, year 2 payroll set to 3058.315; the scan prints 30.58. 315. Check against the page image.

## Baseline replication (Buhlmann-Straub)
- sigma^2 0.19540, tau^2 0.00062318, K 313.55, collective mean 0.039499. All equal the printed values.
- Six class estimates of Table 8.8 equal the printed values to 5 decimals.
- Prediction error (8.14), inferred as sum of P_i7 (theta_i - Y_i7 / P_i7)^2, gives 15.55; the book prints 15.55.

## Models
- M1 Poisson-Gamma: class rates integrated out; hyperposterior on a 220 x 220 grid.
- M2 NegBin-Gamma: Metropolis-within-Gibbs, 4 chains, 12,000 iterations, 4,000 burn-in.

## Assumption checks
- Poisson equidispersion within class: Pearson dispersion 2.20 on 637 df. Violated. Action: M2 added.
- Dispersion by class payroll tercile: small 2.66, mid 1.71, large 2.45. No monotone growth with payroll. Action: one common phi kept.
- Sampler correctness: M2 forced to the Poisson limit gives mu 0.0415, alpha 1.439; grid gives 0.0415, 1.433.
- Convergence of M2: largest split R-hat 1.002 over 133 parameters.
- Yearly pooled rate between 0.0231 and 0.0257 over seven years. Action: no trend term.
- Prior sensitivity of M2, sd 2 widened to 5: largest change in any class mean 2.2 percent.
- NOT checked: Gamma shape of the class-rate distribution.

## Year-7 holdout, 128 classes
| Model | Error (8.14) | Log score | 90 percent interval coverage |
|---|---|---|---|
| No pooling | 12.31 | -362.41 | 105 |
| Buhlmann-Straub | 15.55 | -366.56 | 104 |
| M1 Poisson-Gamma | 12.44 | -350.48 | 107 |
| M2 NegBin-Gamma | 12.99 | -335.33 | 112 |

Book values for error (8.14): normal-model Bayes 13.20; transformed Poisson 13.15; Buhlmann-Straub 15.55.
K: Buhlmann-Straub 313.55; book normal-model Bayes 111.34; M1 34.8; M2 35.3.
