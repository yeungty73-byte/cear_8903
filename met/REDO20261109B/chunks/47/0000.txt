
## METHOD_NOTES add DP (2026-10-16, CEAR v1.0.27) — weight v0.2 (meander, parallel limit, h₀) and dose test v0.2 (wind-speed adjustment) implemented; what the selftest proved about the confound

### 1. hh_linesource_weight.py v0.2 (selftest: Calder 1.001; HV worst 0.6 % to 60°; RLINE limit at 88° err 4 % vs plain HV 22 %; f_r = 0.053 at U = 3, 0.581 at U = 0.6; upwind receptor receives meander-only weight; v0.1.1 reproduced by --v011)
Outputs w_exact, w_hv, w_le, w_meander, f_r, w_total = (1 − f_r)·w_exact + f_r·w_meander; summary adds meander share. Assumptions added to the register: σ_v floor 0.5 m s⁻¹ when no σ_θ column (state which the run used); U at 10 m, not plume height (open, DG e).

### 2. hh_traffic_dose_test.py v0.2 (--adjust; runs unadjusted and adjusted together)
Adjusted T1′, T3′: excess, X and H residualised on log U + class dummies (OLS over the cell's hours) after the month×hour removal. T2′: high-w minus low-w within each U tercile, pooled by inverse bootstrap variance. Rule (DO §4) unchanged.
Selftest, built to the confound of DO §3 (w ∝ 1/U; PM falls with log U): unadjusted verdicts og DOSE, wv TIMING-ONLY, **hh TIMING-ONLY although hh has no traffic signal at all**; adjusted verdicts og DOSE, wv TIMING-ONLY, hh NONE. So the v0.1 test can manufacture a timing-only verdict from wind speed alone, and the adjustment removes it. This is why the DO rule reads the adjusted verdicts and keeps the unadjusted ones only for contrast.

### 3. What the real rerun decides (rule restated)
Port-free cells wv–Louisville, hh–Louisville: DOSE ⇔ T1′ > 0 ∧ T2′ > 0 → foundation established as a dose at that cell; TIMING-ONLY ⇔ T1′ only; NONE otherwise → refutation stands. wv–I-516 and wv–Brampton, which rose to TIMING-ONLY unadjusted, are the cells where the selftest pattern predicts a fall back to NONE if their T1 was wind speed.

### 4. Directive audit
1 reading DG from text (pp. 80–94; 94–98 owed); 2 two upgrades implemented; 3 assumptions: h₀, σ_v floor, U height, barrier reach all stated; 4 native: both selftests; 5 TeX: Status rewritten after the run, not before; 8 colour: none new; 9 contrast: v0.1.1 weights and unadjusted verdicts kept beside v0.2; 10 rule fixed (DO §4); 11 pushed.
