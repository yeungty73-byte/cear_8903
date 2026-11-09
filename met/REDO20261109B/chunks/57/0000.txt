
## METHOD_NOTES add DZ -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Vehicle classes (hh_weekend_classes v0.1; TL run 2026-10-17, 10:10 CDT)
- NO2 (337-339 days): beta_H 2.91, 2.49, 2.12 x10^14 per sd (wv, hh, og), Pr(beta_H > 0) 0.9995, 0.9995, 1.000; beta_L null (Pr 0.53, 0.67, 0.26); corr(H, L) 0.77; VIF 2.5  =>  FREIGHT-SPECIFIC at all three under the rule fixed in DY s.2.
- PM2.5 (334-823 days): beta_L 0.69, 0.52, 0.33 per sd, Pr(beta_L > 0) >= 0.998; beta_H -0.42, -0.36, -0.11 (Pr(beta_H > 0) 0.0005, 0.018, 0.14); corr 0.79-0.81; VIF 2.7-2.8  =>  CAR-SPECIFIC at all three under the rule.

### 2. Amendment R11 (higher-numbered; DY s.2 unedited)
When two regressors with |corr| >= 0.7 carry opposite signs and both intervals exclude zero, the joint fit is reported beside the two one-regressor fits, and the class assignment stands only if the one-regressor fit of the assigned class has the same sign with Pr >= 0.95. Applies from the next run; the PM2.5 verdict above stays as computed, with the caveat written into the caption.

### 3. Pre-registered next (K7 of READING_NOTES DP)
Night-only weekly contrast, hours 03-07 local, wind <= 2 m s-1, same estimator and rule; og is inside the 2-3 km pre-sunrise footprint only there.

### 4. Staging fault in the last run block (mine)
The push line named literatureMETHOD_NOTES_v1.md without the backslash, so METHOD_NOTES_v1.md was appended locally but not staged. The run block below stages it.
