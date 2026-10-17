
## METHOD_NOTES add EI -- 2026-10-17 18:44 CDT (19:44 EDT) (CEAR v1.0.29)  [private]

### 1. L1 second form, NO2 joint (TL run, 4 x 10,000)
- Mixing fixed by the rotation: ESS 459-592 (all >= 400); R-hat 1.005-1.013 (sigma 1.0127, A 1.0131 just over 1.01).
- Coverage 0.873 (13 held-out weeks); LOWO cool 0.868, warm 0.959; tau_warm / tau_cool = 0.117.
- Yeo-Johnson lambda 0.988: skew 1.51 -> 1.21. Transform near-identity -> tail is episodic, not a power shape.
- Posteriors (not interpreted, checks failed): Pr(beta_H > 0) 0.858, Pr(beta_L > 0) 0.873; b median 0.77 [0.20, 0.99].
- Verdict: CHECKS-FAILED.

### 2. Third form (hh_l1_joint_v3.py v0.3), fixed before its run
- t nugget, nu = 4 (sensitivity nu = 8), omega by Matheron's rule every 5 iterations; kriging weights use tau^2 nu/(nu-2); intervals simulated.
- R12 (higher-numbered rule): TRAFFIC-LINKED iff checks pass and Pr(beta_H + beta_L > 0 | y) >= 0.95. Reason: VIF 2.5 and both class
  posteriors near 0.86 -> the weekly cycle is split between two correlated standardised covariates; the sum is the identified quantity.
  FREIGHT-LINKED (beta_H alone) takes precedence when it holds.
- 14,000 iterations for R-hat (sigma, A at 1.013).
- Reported: share of days with posterior mean omega < 0.5 (overall and cool season): the days the t nugget treats as episodes.
- If coverage still < 0.90: next is the scan-count nugget (patch hh_weekend_contrast to write n scan-hours per day), then a skewed nugget.
- Native selftest (planted t(2.5) nugget): Gaussian LOWO 0.95, t4 0.96; 2% of days down-weighted; Pr(sum > 0) 1.000. The gain on the
  fixture is small; the fixture's one season switches the seasonal nugget off.
- Runtime: about 40% above v0.2 per iteration (two extra factorisations every fifth iteration): joint 4 x 14,000 about 3 h.

### 3. TeX: patch_v7100cm.py adds three lines to the L1 panel (second-form staircase, transform note, third-form remedy) before Status.

### 4. Directive audit
Kept 1 (cov86b full-text graph read; grep list set), 2 (Q-DU5 -> t nugget), 3, 4, 5, 6, 7, 9, 10 (R12 before the run), 11, 16, 17, 18
(main at da78488 checked; DW, EI free), 20, 21. Not kept 8 (no figure); 15 pending your compile.
