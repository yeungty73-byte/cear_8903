
## METHOD_NOTES add EG -- 2026-10-17 14:16 CDT (15:16 EDT) (CEAR v1.0.29)  [private]

### 1. Why the L1 runs produced nothing (from l1_joint_*_stdout_v1.txt and the code)
- F1: --geom default met/polygon_geometry_v1.csv does not exist; centroids are in met/receptor_polygon_geometry_v1.csv. Both runs stopped there.
- F2 (latent): weight-file receptors are wv/hh/og; v0.1 matched 'wo'/'hu'/'og' -> wv and hh silently dropped.
- F3 (latent): UTC hour column -> tz-aware day key, unmergeable with naive Drakewell days; now Eastern local days.
- Fix: patch_l1_v011.py (6 exact-string edits). Chains raised to 6000 iterations (ESS >= 400 for adaptive RWM in 6-D).

### 2. Rules fixed before the rerun
- hh_l1_gate.py G1-G7: geometry, weight codes, sample >= 100, VIF(H,L) < 10, |skew| <= 1, daily lead-lag gap <= 0.10, half-mean shift <= 0.5 sd.
  G1-G3 STOP; G4 -> one-class fits only; G5-G7 FLAG with stated consequence.
- hh_l1_classes.py implements R11: joint, H-only, L-only with identical data, priors, chains, seed.
  CLASS-ROBUST(H) iff joint and H-only both pass checks and both give Pr(beta_H > 0 | y) >= 0.95; SUPPRESSION-SUSPECT iff signs differ.

### 3. Screen parity synthesis (native, from parity_*_stdout and met/screen_parity_heavy_v1.csv)
- Calibration: hh L* 55 h (in 48-61), 1002 SO2 33 h (vs 32). og/wv/ty 78-83 h -> PM2.5 block 4 d.
  Aggregation audit: k = 1, 3 fall short of the block; k = 5 meets it with identical Delta, beta -> no verdict changes.
- Likelihood: PM2.5 gamma (log over-corrects); SO2 1002 log; SO2 0021 24% <= 0 -> censored; trucks Gaussian.
- Weekday share of truck variance 0.70-0.86 at 510107, 510129, 510649 (0.55-0.88 across 19 stations).
- Trend posteriors (normal approx to block bootstrap, flat prior): PM2.5 wv 0.997, og 0.88, ty 0.80; SO2 1002 > 0.999; trucks 510107 > 0.999 down,
  510129 0.001 (up), 510649 0.68. 0021 descriptive (L* > 240 h).
- Thesis consequence: route reallocation, not volume loss -> L2 invariance and L3 route choice are the explanation owed.
- Open: b_wv - b_ty needs one joint bootstrap of the excess.
- TeX: patch_v7100ck.py writes tab:parity + panel after the aggregation panel (Sec. 8), bibitem gneiting2002.

### 4. Directive audit
Kept 1 (graph run natively on the Gneiting excerpt), 2 (G6 from Q-DU1), 3, 4, 5, 6, 7 (patch selftest scans banned tokens and prose slashes),
9, 10, 11, 16, 17, 18 (commits checked twice; hh_l1_joint changed only by patch; DU and EG free), 20, 21.
Not kept: 8 and 15 (no figure, no compile here). Sandbox wiped between test and push: patch_l1_v011, hh_l1_gate, hh_l1_classes and
patch_v7100ck passed selftests here, then were pushed from the tested text; the first run-block step reruns every selftest as the gate.
