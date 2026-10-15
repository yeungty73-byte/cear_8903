## BN. Zimmerman & Ver Hoef (2024), stat85d.part1: pp. 30, 32, 39, 55, 57, 121, 131, 132 -- the model-class pages -- CEAR v1.0.23, 2026-10-14, Fable
p. 30 (1.3). Gauss--Markov: Sigma = sigma^2 I; "A spatial linear model is defined in this book as a linear model for spatial data for which the
elements of Sigma are spatially structured functions of the data sites"; the spatial Aitken model Sigma = sigma^2 R with R "known (i.e.,
completely specified by the modeler)". Earns (7, one clause): the site model with Driscoll--Kraay errors is an Aitken-type correction with R
estimated from the residuals rather than specified, which the book's Chapter 5 treats as the route to GLS "insofar as the estimation of the
mean structure is concerned".
p. 32. Sigma(theta) = sigma^2 exp(-||s_i - s_j||/alpha): "Small values of alpha correspond to weak spatial correlation ... The advantage of
estimating theta is that it allows the data themselves to inform the modeler as to the nature and strength of the spatial covariance ... The
disadvantage is that it considerably complicates inference for beta." Earns nothing new beyond the kernel-form sentence of note R.
p. 55 (2.x). e(S_i) = Z(S_i) + delta(S_i): "Z ... 'noiseless' versions of y_i - x_i' beta ... delta ... measurement errors that are independent
of the Z"; Z itself "the sum of a zero-mean mean-square continuous process ... whose range of correlation exists and exceeds the minimum
distance between data sites, and an independent zero-mean process ... whose range" is below it (micro-scale). Earns (A4 / 8.4, one sentence):
the nugget at a receptor is two things the book keeps apart -- instrument error and sub-receptor-spacing variation -- and the T640/PurpleAir
reconciliation (tab:femrecon) estimates only the first; the second is the within-block variation that one sensor per block cannot see, and it
sits inside delta_s as noise, not inside the kernel as signal.
p. 57 (exercise 12): C(h) = C_Z(0) + sigma_0^2 at h = 0, C_Z(h) for ||h|| > 0; "sigma_0^2 satisfies the definition of the nugget effect".
Earns: the formal line for the A4 sentence above.
p. 121 (5, GLS). "GLS, like OLS, requires the specification, up to a multiplicative constant, of the covariance structure of model errors.
Since the correlation structure generally is unknown, not even GLS is quite suited for the task. However, the likelihood-based estimation
methods ... are essentially equivalent to GLS insofar as the estimation of the mean structure is concerned". Earns (7 / 8.5.1): the
restricted-likelihood route and the DK route estimate the same mean structure; the choice between them is a choice of how R is learned, not
of what beta is -- which is why the Bayesian window contrast (AR(1) integrated) and the DK site model are reconcilable in one sentence.
p. 131 (5.3--5.4). Effective sample size n* = 0.52n and 0.66n in the toy examples: "the effective sample size depends not only on the covariance
structure of the spatial linear model, but also on its mean structure." Spatial mixed model y = X beta + Z b + d, Var(b) = sigma^2 G, Var(d) =
sigma^2 D, R = Z G Z' + D. Earns (8.2 count ceiling, one clause): n_eff = n(1-rho)/(1+rho) of hh_window_bayes is the time-series case of the
book's n*, and the book's warning that n* depends on the mean structure is why the step regressor's n_eff is computed on the two-window
residual, not on the raw series.
p. 132 (5.5, spatial confounding and the red shift). "classical spatial mixed linear model with measurement errors, for which Z = D = I so that
R = G + I and y = X beta + b + d, where b represents an n-vector of site-specific random effects and d represents a measurement error vector."
Earns: the formal object behind the 8.5.1 "unified assignment--dispersion model" sentence (random site effects plus measurement error); the
confounding discussion itself was read at p. 137 (note T) and its ruling stands (design variable -> variance, not bias).
Status in tab:adm: none changes. Owed: A4/8.4 nugget-decomposition sentence (pp. 55, 57), 7/8.5.1 GLS-equivalence clause (p. 121), 8.2 n_eff
clause (p. 131). Queue next: met83h parts (chapter-vocabulary Stull pages) once on main; Mensink & Jorba 2022 terms build.
