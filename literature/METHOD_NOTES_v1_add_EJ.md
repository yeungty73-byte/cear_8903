
## METHOD_NOTES add EJ -- 2026-10-18 05:43 CDT (06:43 EDT) (CEAR v1.0.29)  [private]

### 1. L1 third form, NO2 joint (TL run, 4 x 14,000; laptop crashed after the push)
- t nugget: omega < 0.5 on 0.24% of days (0.79% cool) -> the heavy-tail hypothesis is rejected by the data.
- Coverage 0.866 (cool 0.860, warm 0.955); R-hat all <= 1.010; ESS sigma 198, A 206, alpha 367 (< 400). CHECKS-FAILED.
- Not interpreted, recorded: Pr(beta_H > 0) 0.91, Pr(beta_L > 0) 0.89, Pr(beta_H + beta_L > 0) 1.00, Pr(beta_H > beta_L) 0.47.
- Diagnosis: the cool-season deficit is correlated across days (multi-day episodes), so it lives in the GP variance, not the nugget.
  Candidate fix for a fourth form: season-specific GP variance, C = sigma(t) sigma(t') rho(h, u), sigma(t) in {sigma_cool, sigma_warm};
  a product of a function with itself times a valid correlation is valid. To be fixed as a rule before it runs, after the BB result.

### 2. Does the method presume a likelihood? Yes (answer to TL)
- v0.1-v0.3: Gaussian process prior on the latent field plus a Gaussian (v0.1, v0.2) or Student-t (v0.3) observation model. The mean
  function is flexible; the likelihood is preset.
- hh_l1_bb.py v0.1: no likelihood. Dirichlet weights over week-blocks (the zero-concentration limit of a Dirichlet-process prior on F);
  the estimand is the linear projection theta(F). Checks: BB1 adjacent-week residual correlation <= 0.2, else 2-week blocks; BB2 >= 30
  blocks; BB3 support limited to observed weeks (stated). Rules: FREIGHT-LINKED-BB on beta_H; TRAFFIC-LINKED-BB on beta_H + beta_L.
  Native selftest: planted effect on a skewed, autocorrelated excess -> Pr(beta_H > 0) 1.000 (blocks switched to 2 weeks, adjacent corr -0.35);
  null fixture -> Pr(sum > 0) 0.24, UNRESOLVED.
- The run also writes met/l1_design_no2_v1.csv (about 1,000 rows x 8 columns), so the next turn can run BB, BART and Dirichlet-process
  mixture variants natively in the sandbox instead of on the laptop.
- Next nonparametric layers, in order: (a) DP mixture of Gaussians for the residual (regimes: ventilated vs stagnant days) beside the GP;
  (b) BART for the mean with the same estimand read off by partial dependence; (c) a fourth GP form with seasonal sigma.

### 3. Unattended runs: hh_autopush.py v0.1
Tees the child's output to LOG, heartbeat to LOG.hb, commits and pushes every --every minutes and at exit (including a crash or a
non-zero exit), git pull --rebase --autostash before each push, never git add -A, refuses any path containing 'creds'.
Native selftest on a throwaway bare repo: 4 commits (running ticks and final, exit 3); a concurrent session's commit kept; creds unstaged.
Also: set Windows sleep to Never while plugged in (powercfg /change standby-timeout-ac 0), or the laptop sleeps mid-chain.

### 4. Directive audit
Kept 2, 3, 4, 5, 6, 7 (the cn selftest caught 'carry' and the line was rebuilt), 9, 10, 11, 16, 17, 18 (main at cffe20b; DX, EJ free), 19, 20, 21.
Not kept: 1 (no graph run this turn; wish list instead), 8 (no figure), 15 (awaits compile).
