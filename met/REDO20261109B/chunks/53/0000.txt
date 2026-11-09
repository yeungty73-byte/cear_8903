
## METHOD_NOTES add DV -- 2026-10-17 (CEAR v1.0.28)  [private; rules appended, DU untouched]

### 1. Screen-parity v0.1 on TL's machine (withheld from the TeX under DU s.3 until the PM2.5 hourly reference reproduces Tab. acf)
- SO2, AQS 2024-2026, sites 0021 and 1002. 1002: lognormal, R1 log, rho1 0.72, L* 33 h. 0021: rho1 0.76, L* undefined within 240 h, 24.3 % non-positive  =>  censored (R6 below). Cross-site rho(0) = 0.039  =>  SO2 is not a regional field, consistent with one elevated point source (Sec. bearing panel). Daily-anomaly slopes -0.52 [-0.58, -0.47] and -0.60 [-0.71, -0.49] ppb per year over < 3 years. R4: 1002-2025 inadmissible by a hair (min month coverage 0.742 < 0.75); 2026 partial.
- Heavy trucks, 19 Drakewell stations, 2024-2026: Gaussian on the raw scale (no log); weekday share of variance 0.55-0.88 against month 0.004-0.44  =>  the weekly cycle dominates truck variation  =>  basis of hh_weekend_contrast. L* 2-4 d at most stations; long memory at 510107 (21 d), 510649 (10), 790018 (9), 519216 (150), 510138 (undefined)  =>  trend or regime change; changepoint check before any dose use.
- PM2.5 daily: aborted (value detector took 'County Code'); repaired in patch_parity_v02.

### 2. Weekend-contrast rule (fixed before the run)
On the adjusted contrast C~_s with week-block 95 % interval: SUPPORTED iff lo > 0 AND r_H <= 0.7; NOT-DETECTED iff 0 in interval (MDI reported); OPPOSITE iff hi < 0 (non-freight weekly source). Decision order: NO2 row first, PM2.5 row beside. A SUPPORTED at wv with NOT-DETECTED at og is the gradient the line-source weights predict (w_wv / w_og ~ 10^2).

### 3. Amendments (higher-numbered, DU R1-R4 unedited)
- R5 amends R3: kappa only at lags u with rho_s(u) >= 0.2 and rho_s'(u) >= 0.2; n_lags_valid reported; none valid => R3 n/a. Cause: daily counts past L* give ratios of near-zero covariances (|kappa - 1| to 10^3 in the v0.1 run).
- R6: share non-positive > 0.15 => censored likelihood (left-censored at the MDL); Gaussian and log-scale methods inadmissible for that series.

### 4. Figure 10
findstr on the pulled .aux returned only Table 10  =>  this .aux holds no tenth figure entry  =>  it is stale or not the Overleaf build. Identification needs the .aux downloaded from Overleaf after the double compile.

### 5. Walls (hh_wall_scaffold v1 on the current TeX)
Worst six: L1129 (525 words, M4 block, token closed), L266 (431, Proposition sign coincidence), L1777 (374, Network MDM, tokens carrying and registered), L998 (364, counted-road traffic), L1781 (342, Network MDM), L1792 (277, caption). The prose-audit v6 line list was from an older TeX; walls_v1 supersedes it. Rewrite order: L1777 first (two banned tokens), then L1129, L266, L998, L1781, L1792.
