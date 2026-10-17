
## READING_NOTES add DV -- 2026-10-17 17:40 CDT (18:40 EDT) (CEAR v1.0.29)  [private]

### Graph rerun failed on the file name, not on the text
graph_cov86b_stdout.txt: 'no whole-text file matches ... Space-Time Data.txt'. The repo name carries an en dash (Space–Time); the cmd line
carried a hyphen. Rerun with a glob (run block): text_lit\repo\literature\2002 Nonseparable*.txt.

### Reading carried into method this turn (from DT and DU, not new text)
- Banerjee, Carlin & Gelfand (2014), sec. 6.1.1.1, as recorded in DT: with few sites only the product sigma^2 c (variance times decay) is
  consistently estimable. The first NO2 run shows it: ESS lowest on sigma (93-126) and on A, the two scale parameters on the ridge.
  -> hh_l1_joint_v2 samples log(sigma^2 c).
- Gneiting (2002), Q-DU5: transform to approximate marginal normality before fitting a Gaussian space-time covariance (square root for
  wind). The NO2 excess can be negative, so Yeo-Johnson replaces the square root; lambda fitted on training rows.
- Gneiting (2002), Q-DU1: full symmetry. The daily gate G6 passed at 0.066 while hourly gaps were 0.07-0.17 -> the advective lead is
  sub-daily, so the fully symmetric family is admissible at the daily scale.
