# Sampler pilot assessment: inspect covariance geometry before another fit

Checkpoint:3f380b2d0ec27dc992d0dda0708d977b93dcddd6.

The elliptical/interweaving pilot used12147.343sampling seconds versus700.844for MH(17.332times). Its minimum covariance bulk ESS was10.563versus4.394(2.404times),so the provisional minimum ESS/second was7.210times lower. Both runs fail numerical checks;these ESS estimates are not validated asymptotic efficiency measurements. The pilot compares equal iterations,not equal computational budgets. No sampler winner is admitted.

All four elliptical chain means for c lie between0.05284and0.05347 against a lower bound0.05;A means lie between1.8548and1.8952 against an upper bound2. Chain means alone do not determine boundary occupancy. The saved-draw script computes occupancy of1%,5%,10%edge regions in the original log-uniform prior coordinates,without changing those priors.

The existing latent covariance implies C(h,0)/C(0,0)=exp(-ch) and C(0,u)/C(0,0)=1/(1+A|u|^(2alpha)). Thus1/c is the spatial e-folding range;A^(-1/(2alpha)) is the temporal half-correlation lag. At the elliptical CHAIN-MEAN parameter vectors,spatial ranges are18.70–18.93km and one-day latent correlations0.345–0.350. These are functions evaluated at chain means,NOT posterior means of nonlinear functionals. The short MH chains give materially different temporal shapes. Native calculations therefore identify covariance structure as a concrete review target,not proof of multimodality,impropriety,or a required wider prior.

Additional reading:Stan User's Guide,Problematic Posteriors,sections on collinearity,invariances,proper priors and constrained scales. Retrieved source blob419c94b985bb0c8078aa05cf0fd9d820b0617399 at https://github.com/stan-dev/docs/blob/HEAD/src/stan-users-guide/problematic-posteriors.qmd . The returned source was bounded. Relevant lesson:proper priors do not necessarily remove difficult posterior geometry;reparameterization and model simplification are distinct from adding substantive information. The generic documentation is not a proof of nonidentifiability of this CEAR covariance.

Next executed task is saved-draw analysis,not another long sampler run. It verifies every NPZagainst its job manifest,preserves chain identities,computes draw-wise covariance functionals,rankRhat/bulk/tail ESS,variance tradeoffs and boundary occupancy. It does not import or execute the model,alter the chain files,reweight draws,change a prior,or edit manuscript claims. A well-behaved invariant functional alone does not override the joint diagnostic gate.

No new causal statement follows. Widening c/A bounds would change the prior and must be a separately justified sensitivity experiment. A stochastic-volatility or shared-episode model remains a different scientific model,not a substitute for understanding this computational failure.
