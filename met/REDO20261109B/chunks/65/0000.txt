
## METHOD_NOTES add EH -- 2026-10-17 17:40 CDT (18:40 EDT) (CEAR v1.0.29)  [private]

### 1. L1 joint model, NO2, first real run (TL, 4 chains x 6000, three fits)
Gate: PASS (G1-G4, G6 0.066, G7 0.22-0.41 sd); FLAG G5 skew 1.30, 1.32, 1.15 (wv, hh, og).
Checks: coverage 0.764 / 0.759 / 0.761 (joint, H-only, L-only) vs [0.90, 0.98]; ESS min 126 / 117 / 93 (sigma); R-hat max 1.071 / 1.038 / 1.045.
-> CHECKS-FAILED in all three; no verdict. Posterior summaries kept in met/l1_classes_no2_v1.csv, not interpreted.
Acceptance 0.16-0.23 (near the 6-D optimum), so the low ESS is the sigma-c-A ridge, not step size.

### 2. Second form (hh_l1_joint_v2.py v0.2), rules fixed before its run
- (1) rotate: phi = log(sigma^2 c); (2) Yeo-Johnson on training rows; (3) seasonal nugget Apr-Sep vs Oct-Mar; holdout 0.20 of weeks.
- Thresholds unchanged: R-hat <= 1.01, ESS >= 400, held-out coverage in [0.90, 0.98]; FREIGHT-LINKED iff checks pass and Pr(beta_H > 0) >= 0.95.
- New diagnostic, not a pass condition: LOWO coverage by season; a season outside [0.85, 0.99] flags the verdict.
- If coverage still fails with skew removed: next suspects, in order, (a) heteroscedastic nugget by scan-hour count (needs n_scan in the
  daily file: patch hh_weekend_contrast to write it), (b) week-scale non-stationarity (TEMPO retrieval changes), (c) a t likelihood.
- Native selftest: planted skewed excess (1.05) -> lambda -0.58, skew 0.01; Pr(beta_H > 0) 1.000; zeroed-class hook verified.
  The selftest has one season only, so the seasonal nugget switches itself off there; the real run has both seasons.
- Runtime guide: v0.1 took about 2.5 h for 3 x 4 x 6000; v0.2 joint at 4 x 10000 about 1.5-2 h; --classes about 5 h (run overnight).

### 3. TeX (patch_v7100cl.py)
- L1 first-run panel after the parity panel: gates, failed checks, no verdict, remedy (directive 9: first form beside second).
- Log hygiene: 'Suppressing empty link' traced to \S\ref{sec:exact} in the tab:coincidetest caption; sections are unnumbered (aux shows
  empty numbers), so the ref expands empty -> \hyperref[sec:exact]{\S7.5}. Underfull at the L5 row and the 3 pt overfull vbox: cosmetic, justified.
- Residual version labels (old L1152, L1827) removed.

### 4. Directive audit
Kept 2, 3, 4 (selftests native), 5, 6, 7, 9, 10, 11, 15, 16, 17, 18 (main checked: 0d2fbc2; DV, EH free), 20, 21.
Partly kept 1: no new text read; reading carried from DT and DU; graph rerun fixed (glob). Not kept 8 (no figure).
