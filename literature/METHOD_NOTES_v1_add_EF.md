
## METHOD_NOTES add EF -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. L1 joint model implemented (hh_l1_joint.py v0.1), as pre-registered in ED s.2 with two amendments from DT
- beta integrated out (collapsed sampler); only the six covariance parameters are sampled; beta drawn exactly per draw.
- Bounded log-uniform priors on the spatial decay c (1/20 to 2 per km) and temporal scale A (1/60 to 2 per day); half-normal on sigma, tau.
Selftest (native, 360 receptor-days, two chains of 1,200): planted beta_H = 0.5 recovered at median 0.57 with Pr(beta_H > 0 | y) = 1.000; held-out-week coverage 0.92; interaction b planted 0.8, posterior median 0.52 (weak identification with three receptors, as BCG predict). Short chains fail the R-hat and ESS gate by design, so the selftest reports the gate instead of asserting it.

### 2. Run plan
NO2 first: about 1,000 receptor-days, 4 chains of 3,000, an estimated 30 to 40 minutes. PM2.5 after: about 2,100 receptor-days, 2 chains of 1,500 (several hours). With the line-source weight file the volumes are dilution-weighted; without it the run is flagged unweighted and its verdict is the weekly-cycle model, not the dose model.

### 3. Decision
FREIGHT-LINKED at receptor scale iff R-hat <= 1.01, ESS >= 400 for every covariance parameter, held-out coverage in [0.90, 0.98], and Pr(beta_H > 0 | y) >= 0.95. Old methods beside: fig:weekend contrast, class regression.
