
## METHOD_NOTES add ED -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Thesis flow audit (state after TeX v7.100ci)
| Link | Claim | Evidence in the TeX | Bayesian form now | Gap |
|---|---|---|---|---|
| L1 routes -> receptor air (wind, storm/fog removal, line-source dilution, stability, non-separable space-time) | PM2.5: no road increment detectable at 0.6-3.4 km; coincidence with counted traffic is a shared daily clock. NO2: weekday-weekend excess at all three receptors, carried by combination trucks, at TEMPO pixel (network) scale | fig:dosecone, tab:coincidetest, fig:weekend, tab:covfit (Gneiting non-separable preferred), storm/fog panels, line-source panel | separate tests; posteriors mostly normal approximations to bootstrap (tab:programme rule); full Bayesian only for DLM, pooled hierarchy, dynamic model averaging | no single model in which truck volume enters through the dilution weight AND the residual carries the non-separable covariance; the tests are consistent but not joint |
| L2 invariance at connectors | heavy volume at the connectors did not shift at tau | fig:mdmbf, fig:networkprofile, tab:openings | multiregression DLM Bayes factor (Bayesian) | restate as B10 on the house scale; network shift still frequentist |
| L3 discrete choice explaining L2 | carriers keep routes and gate times because the connector's gain is small relative to habit and appointment constraints | carrier-gain derivation panel | formulated hierarchical logit | not estimated (needs route-level times and gate times) |
| L4 HOLC -> exposure -> health | | tab:health | descriptive | needs street perimeters (Kait), HOLC polygons, tract outcomes; exposure metric must follow L1: a freight-specific tracer (NO2-type), not PM2.5 |
| L5 joint-gain measures | timing measures (gate hours, appointments) are the candidate class | tab:measures, tab:remedy | Bayesian decision rule stated | needs L3 utilities and L4 effects |
Flow consequence: L1 separates tracers, so L4 inherits NO2-type exposure and L5 inherits timing measures; L2 and L3 explain why the connector did not move exposure.

### 2. Pre-registered: joint Bayesian model for L1 (script hh_l1_joint.py next turn)
Daily, receptors s in {og, wv, hh, ty}, days d (about 900): y_{s,d} = mu_s + f_{m(d),w(d)} + lambda_s g_d + sum_r wbar_{s,r,d} (beta_H H_{r,d} + beta_L L_{r,d}) + eta_{s,d}.
wbar: day-mean line-source weight, kernel B with meander, hours with storm or fog removal excluded from the mean. eta ~ GP(0, C) with Gneiting non-separable C(h,u) = sigma^2 psi(u)^{-1} exp(-c |h| psi(u)^{-beta/2}), psi(u) = a|u|^{2 alpha} + 1, plus nugget tau^2 per site. Priors: beta ~ N(0, 1) on standardised H, L; sigma, tau ~ half-N(1); c ~ Gamma(2, 2); a ~ Gamma(2, 2); alpha ~ Beta(2, 2); beta_sep ~ Beta(1, 1) (beta_sep = 0 is separable). Marginalised GP (n about 3600, dense Cholesky). PyMC, 4 chains.
Checks before reading beta: R-hat <= 1.01, ESS >= 400, posterior predictive coverage of held-out weeks within 0.90-0.98, posterior of beta_sep reported (non-separability as estimated, not assumed).
Decision: freight-linked at receptor scale iff Pr(beta_H > 0 | y) >= 0.95 with the dilution weight in place; tracer-specific (NO2 and PM2.5 fitted separately). Old method beside: the class regression and the weekend contrast.

### 3. Pre-registered: L3 aggregate Bayesian route-share model (script hh_l3_routeshare.py after the L1 model)
For each O-D market k (terminal gates -> I-16 west, I-95 north, I-95 south) and week t: route shares pi_{k,j,t} over alternatives j (Brampton Road Connector, I-516, SR 21, SR 25) from Drakewell heavy counts at the screenlines; utilities U_{kjt} = alpha_j + beta_t Delta t_{kjt} + beta_s Delta sigma_{kjt} + xi_{kjt}, Delta t and Delta sigma (mean and sd of travel time by hour) from routed travel times (Google Routes API with traffic, the existing key, sampled hours fixed in advance), xi ~ N(0, s^2). Dirichlet-multinomial likelihood on counts; hierarchical priors on alpha_j. Invariance in L2 is explained iff Pr(|beta_t Delta t_connector| < switching threshold | y) >= 0.95; threshold set from the carrier-gain panel before the run.

### 4. Directives appended (15-21; 1-14 unchanged)
15 Log hygiene: every compile is followed by the warning list; each warning is traced to its TeX lines and fixed or justified in the reply.
16 No private speech in the TeX: no notes files, notes letters, register versions, script versions or commit hashes; the justification is written where it is used; hh_tex_hygiene.py runs before each compile.
17 Every caption carries Object, Rule, Status (plus Comparison, Premise or Limit where present) and a back-link; the figure draws its rule as a region or threshold.
18 Concurrency: list_commits before every push; a file another session changed is altered only through a new patch file; notes letters checked for collision before use.
19 Wish list: any text or paper needed and not held is listed in APA for TL and Gemini.
20 Every inferential claim is Bayesian: posterior probability under a stated prior or a Bayes factor, graded by the rule of tab:programme.
21 Index before mirror; online-only files are never hydrated without a reviewed plan.

### 5. Wish list (APA; cited from memory, check on retrieval)
- Train, K. E. (2009). Discrete choice methods with simulation (2nd ed.). Cambridge University Press.
- Ben-Akiva, M., & Lerman, S. R. (1985). Discrete choice analysis: Theory and application to travel demand. MIT Press.
- Rossi, P. E., Allenby, G. M., & McCulloch, R. (2005). Bayesian statistics and marketing. Wiley.
- Banerjee, S., Carlin, B. P., & Gelfand, A. E. (2014). Hierarchical modeling and analysis for spatial data (2nd ed.). CRC Press.
- Cressie, N., & Wikle, C. K. (2011). Statistics for spatio-temporal data. Wiley.
- Wikle, C. K., Zammit-Mangion, A., & Cressie, N. (2019). Spatio-temporal statistics with R. CRC Press.
- Riebler, A., Sorbye, S. H., Simpson, D., & Rue, H. (2016). An intuitive Bayesian spatial model for disease mapping that accounts for scaling. Statistical Methods in Medical Research, 25(4), 1145-1165.
- Dupont, E., Wood, S. N., & Augustin, N. H. (2022). Spatial+: A novel approach to spatial confounding. Biometrics, 78(4), 1279-1290.
- Nardone, A., Casey, J. A., Morello-Frosch, R., Mujahid, M., Balmes, J. R., & Thakur, N. (2020). Associations between historical residential redlining and current age-adjusted rates of emergency department visits due to asthma across eight cities in California: An ecological study. The Lancet Planetary Health, 4(1), e24-e31.
- Gneiting, T. (2002) is held; Kozawa, Fruin & Winer (2009) is held.
