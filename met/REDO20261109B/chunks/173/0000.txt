# METHOD_NOTES_v1_add_HN26.md — lane HN, CEAR v1.0.39, 2026-11-08 17:00 CST (18:00 ET)
Private speech. Inputs: TL's RUN_HN25 log and met/HN_physics_joint_v1/summary_T.json at 3d19fcf2; the attached M1 residuals.csv for the native variance test.

## HN-M72  Student-t fits (HN-M69 reading rule applied)
| ν | β median | 90 % | Pr(β>0) | φ og/hh/wv | outlier share (E[λ]<0.2) |
|---|---|---|---|---|---|
| 3 | 0.047 | (−0.008, 0.101) | 0.92 | 0.85/0.82/0.82 | 5.8/7.0/5.6 % |
| 5 | 0.061 | (−0.002, 0.123) | 0.94 | 0.84/0.79/0.80 | 3.0/4.0/2.9 % |
| 10 | 0.077 | (0.004, 0.148) | 0.956 | 0.81/0.74/0.77 | 1.2/1.5/1.1 % |
| ∞ | 0.110 | (−0.033, 0.254) | 0.89 | 0.67/0.59/0.65 | — |
All converged (R̂ ≤ 1.002, ESS ≥ 3 025). Reading: β falls monotonically with heavier tails and the interval narrows 2.6× — the Gaussian β was inflated by the few per cent of hours the t-model down-weights (7 % of Hudson hours at ν = 3); φ rises from 0.6 to 0.8–0.85 once those hours stop breaking the AR structure, so the Gaussian fit also mis-stated the error dynamics. Grade: Pr(β > 0) runs 0.89–0.96 and crosses 0.95 only at ν = 10 (0.956); a grade must survive the stated sensitivity, so the manuscript grade is UNRESOLVED, positive in expectation, with the ν range reported. Magnitude unchanged in kind (β·X̄ of order 0.01 µg m⁻³). Reporting model from here: Student-t, ν = 3 and 5 as the pair, Gaussian as comparator only. Answer to TL's question of 17:52 ET: the Gaussian law was never justified for the response (HM screening, Spearman choice in HN) and was run only to obtain a converged baseline; it is now retired as the estimate.
Defect recorded: the "residual kurtosis" line in summary_T.json is computed on raw residuals, not on λ-scaled innovations as the docstring promised — hence 72–152 under every ν. Reporting bug, fixed in t_v1.1 (HN-M74).

## HN-M73  Variance-regime test on the M1 residuals (native)
Rule fixed before the run: if the afternoon/midday residual sd ratio has Pr(>1) ≥ 0.95, the HN-M61 decoupling could be heteroscedasticity; otherwise it is a co-movement change. Result (168-h block Bayesian bootstrap, 300 draws, weekdays): og 0.97 (0.74, 1.28) Pr 0.43; hh 1.08 (0.80, 1.70) Pr 0.62; wv 1.05 (0.80, 1.34) Pr 0.58. Excess kurtosis 23–278 in every band at every site; |r| > 10 µg m⁻³ in 1.4–3.6 % of hours. Verdict: not a variance regime; heavy tails are global and episodic. Consequences: (i) Student-t is the error law for all hours, not an afternoon patch; (ii) the afternoon decoupling is a change in how the receptors co-move — the sea-breeze-phase interaction (HN-R21/R25) remains the first candidate and a scale term is not; (iii) the λ posteriors from the t fit identify the episodic hours and should be cross-tabulated with the smoke flag and the HM episode list (v1.1 output).

## HN-M74  t_v1.1 specification (rules before the run)
(1) kurtosis on λ-scaled whitened innovations η√λ/σ (target ≈ 3 under the right ν); (2) dose sensitivities beside linear X: log1p(X) and within-site rank(X), because X is zero-inflated (15.9 %) and right-skewed and the sign of β must not rest on the design tail; (3) write residuals_T3.csv with datetime hours and E[λ] per hour; (4) re-run hh_residual_topology_v1 on residuals_T3.csv — the persistence verdict is to be confirmed under the error law that fits; (5) ν ∈ {3, 5} reporting pair, 10 and ∞ as comparators.

## HN-M75  Repository
The t-fit commit 3d19fcf2 was already on the remote (launcher commit succeeded at 23:38 UTC 11-06); today's "no changes added to commit" was correct, not a failure. RUN_HN26 only pulls and clears the seven CRLF stashes after showing each.
