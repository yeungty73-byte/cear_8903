## CG. Li, Hoi, Mok & Yuen 2023, bay84a.part2 -- pp. 214, 263, 264, 269, 293, 309 (ch. 5, the Kalman-filter adaptive model and dynamic Bayesian model averaging) -- CEAR v1.0.24, 2026-10-15, Fable
Three pages earn, and the third names this study's own sensor.
pp. 263-264 (5.3, the adaptive model). "An adaptive linear regression-based air quality model (also known as dynamic linear model in other
applications) has the following form: z_k = beta_{0,k} + beta_{1,k} x_{1,k} + ... + n_k" with "time-varying model coefficients" estimated by
"the standard Kalman filter algorithm", the parameter vector following "beta_{k+1} = beta_k + F_k"; the motive is that a nonadaptive model's
coefficients "are fixed" and drift. Earns one sentence (7.5, beside the DLM of tab:dlm and the Student-t refit): the local-level model this
report fits to the daily delta_d is the m = 0 case of the book's adaptive regression -- the intercept alone drifts -- and the q^{1/2} at the
grid floor (tab:tdlmexact) is the Kalman perturbation variance Q estimated at zero, which in this literature's own terms is the statement
that the coefficient did not drift across tau; the book's remedy for a poorly chosen Q, Bayesian selection of Q and sigma^2 (5.3.3), is M4's
marginal-likelihood selection by another name. Owed.
p. 269 (initialisation and Q). "Apart from using a noninformative Gaussian prior, users can opt to use the estimated parameter vector and
the covariance matrix of the nonadaptive linear regression model for constructing the initial Gaussian distribution"; "large measurement noise
variance corresponds to smaller Kalman gain". Earns one clause for the assumption register: the DLM's week-1 state (hh has none) is the
book's initial Gaussian, and the honest initialisation for og and wv is the pre-period OLS vector and covariance, which is what
hh_dlm_t_exact's Frisch-Waugh-Lovell routine supplies; no sentence beyond the register.
p. 293 (5.5, dynamic Bayesian model averaging, applied to "the low-cost sensor (Purple Air)"). The evidence of each candidate at each step is
the likelihood times "the Ockham factor which penalties more to the model with less robustness", Table 5.4 gives the eleven-step recursion,
and 5.5.3 models "measured PM2.5 concentration of the low-cost sensor (Purple Air)" because the regulatory network "is sparse" and each station
"only represent[s] the air quality over its neighboring region". Earns one sentence (8.4 or 8.5): the one published Bayesian treatment of the
PurpleAir record on the shelf is an adaptive model averaged over candidates with an Ockham penalty -- the device C10 applies across error
models and M4 applies across likelihoods -- and its motive, a sparse regulatory network whose stations represent their own neighbourhoods,
is 8.4.1's three-sites-to-one history read from the sensor side. lihoimokyuen2023, ch. 5. Owed. p. 214 (SVR table: Fabregat et al. 2021
model Barcelona port and cruise traffic from hourly vessel counts) is noted for 8.2.2 -- the vessel-call series is a regression input in that
literature, not a null -- no sentence. p. 309 is a reference page. tab:adm: none changes. Register rows added: DLM initialisation (week-1 state
= nonadaptive OLS prior), Q selection = M4. Queue: the ch. 5 input-selection pages (5.2) and ch. 6 if the comb reaches them under seeds
`evidence; Ockham; model class; transitional model'.
