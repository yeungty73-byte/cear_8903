
## READING_NOTES add DT -- 2026-10-17 (CEAR v1.0.28)

Texts examined natively: Banerjee, Carlin & Gelfand, Hierarchical Modeling and Analysis for Spatial Data (TL's copy), Ch. 6.1 and App. A.2; Sahu, Bayesian Modelling of Spatio-Temporal Data with R (2022), Ch. 6.8 and 7.1; Nardone et al. (2020), figures only (text layer thin).

**Banerjee, Carlin & Gelfand.**
- Marginalise the spatial effect and, where possible, the regression coefficients before MCMC: the marginal covariance sigma^2 H + tau^2 I is better conditioned than sigma^2 H, and beta given the covariance parameters is drawn exactly afterwards (App. A.2.2, simultaneous-diagonalisation remark). -> hh_l1_joint.py samples only the six covariance parameters and draws beta by composition.
- Identifiability: for Matern-type covariances only the product of partial sill and decay is consistently estimable (Zhang 2004); recommendation: an informative prior (uniform over a stated interval) on the decay and a vague prior on the variance. -> c and A get bounded log-uniform priors; with three receptors the posterior of the interaction b is reported as weakly identified, not as a finding.
- Inverse-gamma variance priors with a small shape give near-improper posteriors; avoid. -> half-normal priors on sigma and tau.

**Sahu (2022).**
- Spatio-temporal models are built in three stages (data | process, parameters; process | parameters; parameters); a fully non-separable nT x nT covariance is avoided in practice by separability, at the cost of the interaction the data could reveal. Our n = 3 receptors keep the full Gneiting form tractable for NO2 (about 1,000 receptor-days); PM2.5 (about 2,100) is slower and runs with fewer iterations.
- Validation: RMSE, MAE, CRPS and 95 % coverage on held-out data, with K-fold or block hold-out; coverage far above 95 % is also a fault (intervals too wide). -> held-out weeks with the coverage band [0.90, 0.98] in the gate.

**Nardone et al. (2020).** Figures: age-adjusted asthma ED visit rate per 10,000 rises monotonically from HOLC grade A to D in each of eight California cities. Text not extractable here; the method section is needed (wish list) before L4's design copies it.
