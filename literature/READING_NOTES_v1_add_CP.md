
## CP -- Talts, Betancourt, Simpson, Vehtari, Gelman 2018 (SBC, pp. 2-9); Mathieu-Campbell et al. 2024 (AMT 17:6735); Hanks et al. 2015 (Environmetrics 26:243)  [chat v1.0.25]

**Talts et al. 2018, read whole from the attached PDF (19 pp.).**
- p. 3, eq. (1): the data-averaged posterior returns the prior, so "any discrepancy between the data averaged posterior and the prior distribution indicates some error in the Bayesian analysis" -- the licence for testing a sampler without knowing the true posterior.
- p. 5, Thm 1: the rank of the prior draw among L exact posterior draws is "uniformly distributed across the integers [0, L]". p. 6, Alg. 1 is what hh_sbc_pool.py implements; the gray band is the 0.005-0.995 Binomial(N, 1/(L+1)) interval; "keeping N/B >= 20" bins.
- p. 7, Sec. 4.2 (the reading rule we used): a symmetric cup is over-dispersion, a cap is under-dispersion, and asymmetry is bias in the opposite direction -- "posterior samples biased to smaller values results in higher rank statistics". Our tau ranks had mean 0.58-0.59 of L on all three se designs: posterior tau biased low. That is the line the M3 sentence (v7.100ba) cites.
- p. 9, Sec. 5.1: MCMC output must be thinned to ~L effective draws or the histogram spikes at both ends; Alg. 2. We thinned 600 post-burn Gibbs draws to 99 (the chain's lag-1 autocorrelation on mu is ~0.3 here, so 600/99 is well past N/N_eff).
- p. 12, Sec. 6.2: the eight-schools centered parameterisation gives tau draws biased *above* the truth in HMC -- the funnel. Our defect is the opposite sign and a different cause (a grid density, not geometry), which is why the fix is a one-term Jacobian and not a reparameterisation.
- p. 15: the authors found global chi-square tests "did not perform particularly well" against the known failure modes; we report chi-square and the ECDF gap together and read the rank mean as the direction. Two sentences owed: M3 (landed in v7.100ba) and a METHOD_NOTES rule (CQ).

**Mathieu-Campbell, Guo, Grieshop, Richmond-Bryant 2024 -- the first of the two A4 papers.**
- p. 6735: RH is "the primary source of measurement error" in PurpleAir PM; the EPA Barkjohn model had "few sites in the southeastern US, the most humid region" -- five sites, four states (p. 6736). Zones 2A/3A; Savannah is in the study area.
- p. 6740, Table 1 (0.5 km buffer, hourly): Model 4 (PA, RH, T) RMSE 2.96, MAE 1.99, R^2 0.73 against Barkjohn RMSE 3.52, MAE 2.51; daily RMSE 2.24 vs 2.76. Error metrics fall "by 16-23 %".
- p. 6741, Table 2: the semi-supervised clustering splits at RH = 50 %; "the RH factor is 10 times greater in Cluster 2 (RH > 50 %) than Cluster 1" and the intercept is 5.5 ug/m3 higher -- the nonlinearity "associated with hygroscopic growth" emerges at RH 50 %.
- p. 6741: every retained PurpleAir reported RH 10-20 % *below* the nearest NOAA station, uncertainty rising with RH -- which bears directly on our RH >= 95 % fog predicate (8.4.5): a sensor-RH threshold of 95 % is a stricter ambient condition than it reads; KSAV relh is what hh_so2_storm_test uses, so the predicate is unaffected, but any receptor-RH correction would be.
- p. 6743: T640 FEMs carry "a positive bias of approximately 20 %" against other FRM/FEM -- the 1002 instrument in our FEM reconciliation is a T640; a sentence for 8.4 is staged (tex_staged/sec84_purpleair_rh_v1.tex), anchored by TL on the A4/correction-basis line.
- The second 2024 paper (physics-based calibration vs ML, file 71) is next turn's part 2.

**Hanks, Schliep, Hooten, Hoeting 2015 -- the paper behind Zimmerman-Ver Hoef p. 137 (READING_NOTES CJ).**
- p. 247, Sec. 5.1: Type-S error of RSR 0.218 against SGLMM 0.051 when the true model is the SGLMM; rising with the range of the random effect; p. 249 Table 1 (Gambia): RSR 0.70 vs SLM 0.069.
- p. 245-246: under a flat prior RSR's posterior mean is OLS and its variance is a *scaled-down* NS variance -- which is exactly why Zimmerman says "properly account for spatial correlation in the estimation of its variance": the eq:site estimator with day clusters + Driscoll-Kraay is the OLS-with-honest-variance route, not RSR.
- p. 252: "we recommend erring on the side of caution and employing the conservative SGLMM or RSR-PPD approaches". No TeX sentence owed beyond the C11 clause already in 7.4; one register row confirmed (eq:site: OLS + dependent-variance, not RSR).
