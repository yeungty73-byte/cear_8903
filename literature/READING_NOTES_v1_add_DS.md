
## READING_NOTES add DS -- 2026-10-17 (CEAR v1.0.28)

Texts read natively this turn (TL's variety pack): Dupont, Wood & Augustin (2022); Riebler, Sorbye, Simpson & Rue (2016); Rossi, Allenby & Misra (2024, 2nd ed.).

**Spatial+ (Dupont et al. 2022) -> L4.**
- Spatial confounding bias in a spatial model arises from smoothing, not from collinearity alone: without the smoothing penalty the spatial model's covariate estimate is unbiased.
- Spatial+ replaces the covariate x by its residual after a spatial smooth (thin plate spline) of x, keeps the spatial term in the response model, and so keeps the column space of the spatial model while decorrelating the covariate from the smooth; it extends to non-Gaussian responses through the PIRLS weights.
- Condition: the covariate must be spatially dependent but not fully spatial, and its effect linear.
- Consequence: in L4, HOLC grade and the freight-tracer exposure are spatial covariates; both enter as spatial+ residuals, and the condition is checked by the deviance a spatial smooth explains in each.

**BYM2 (Riebler et al. 2016) -> L4.**
- b = sigma (sqrt(1 - phi) v + sqrt(phi) u*), u* the ICAR effect scaled so its generalised variance is 1; phi is the share of variance that is spatially structured.
- PC priors: on sigma, P(sigma > U) = alpha (example U = 1, alpha = 0.01); on phi, P(phi < 0.5) = 2/3, which shrinks toward no spatial structure unless the data require it.
- Consequence: the four-community health model is BYM2 with these PC priors, the graph scaled before fitting, sum-to-zero per connected component.

**Hierarchical multinomial logit (Rossi, Allenby & Misra 2024) -> L3.**
- Random-coefficient logit with a normal (or mixture-of-normals) first stage; a sign constraint enters by reparametrising beta = -exp(beta*), and a standard diffuse prior on beta* induces a strongly informative prior piling mass near zero on beta, so their modified default prior (tighter, centred at a small value) is used instead.
- Consequence: in the L3 route-share model the travel-time coefficient is sign-constrained through beta_t = -exp(beta_t*), with the modified prior, and the implied prior on beta_t is drawn and shown before the fit.
