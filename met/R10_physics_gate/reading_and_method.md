# R10 physics-transfer gates

Read: Tartakovsky, Barajas-Solano and He, conditional Karhunen-Loeve expansions, DOI 10.1016/j.jcp.2020.109904; Oppenheimer, Doman and Merrick, Buckingham Pi, DOI 10.1016/j.jcp.2022.111810. Full extracted article text inspected natively; figures not visually verified. Other supplied articles remain pending.

Three synthetic tests passed. Matching marginal ranges does not imply joint convex-hull coverage: training (0,0),(1,1), test (0,1). Noisy Gaussian conditioning does not force latent values to equal observations: prior variance 1, noise variance .25, observed value 2 gives mean 1.6 and variance .2. UL/K is dimensionless for velocity U, length L and diffusivity K; this does not supply an observed K or establish dynamic similarity.

Consequences: retain an explicit noisy observation model; evaluate joint support and local density within training folds; compare physically justified dimensionless features against raw standardized features before selecting a neural architecture. Covariance truncation is not persistent homology, and a covariance-based inverse solver is not automatically Bayesian posterior sampling. Do not infer transport coefficients from unsupported station derivatives. No new empirical fit, topology calculation, or promoted manuscript is claimed.

PICKLE Table 2 reports Gaussian subsampled cKLI-theta error .014 versus PINN .072. The prose's '414% smaller' is not a valid percentage reduction: these table values imply 80.56% lower error. Verify equations and percentages instead of copying them. Its noisy-conditioning discussion and noiseless numerical tests must not be conflated.

Buckingham Pi Table 11 reports jet-fuel sMAPE 16.5 for the neural model and 17.8 for the dimensionless elastic-net alternative. Representation deserves an ablation independent of architecture; these are literature experiments, not CEAR results.
