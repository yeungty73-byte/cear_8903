# sampler_pilot_review.txt -- radius 1.443 (edge length 1/PMI), seeds ['posterior', 'prior', 'sampling', 'covariance'], 7 phrases in radius, 6 paragraphs of 10 (R4b), coverage 7/7

## p.1 para 2 -- hits: posterior

Current empirical evidence:7538946ff2a60f9a3bf2f4d07e0e094ed587bee0. Both geometry variants report140/144held-out observations inside95% intervals. This is a descriptive coverage count,not admission of a nonconverged posterior. All7covariance/noise hyperparameters fail the recorded Rhat/ESS criteria. The sensor beta_H and beta_L marginal diagnostics are much better,but cannot validate the joint posterior.

## p.1 para 3 -- hits: posterior; sampling; prior; against; gaussian; elliptical

## Elliptical slice sampling
Examined:TuringLang/EllipticalSliceSampling.jl README.md,Git blob6de90a9b281d6a688c3d912f63c1fcadc01fd03b.
Source:https://github.com/TuringLang/EllipticalSliceSampling.jl/blob/HEAD/README.md
The package identifies its target as models with multivariate Gaussian priors and cites I.Murray,R.Adams and D.MacKay(2010),Elliptical slice sampling,PMLR9:541-548. The primary paper is identified here;this turn did not obtain and examine its full PDF. The implementation below is independently written and checked against a Gaussian posterior oracle.

## p.1 para 4 -- hits: covariance; prior; gaussian; elliptical

Adjustment:map each existing independent prior to a standard normal through its own CDF/inverse CDF. This preserves the half-normal scale priors,uniform log c/log A priors,Beta(2,2)alpha and uniform b. It does not substitute Gaussian priors for them. Apply elliptical-slice updates in two blocks:covariance(5coordinates)and seasonal noise scales(2coordinates). The grouping is motivated by the actual diagnostic failures and prevents one narrow noise-scale direction from determining every covariance proposal.

## p.1 para 6 -- hits: sampling; prior

## Interweaving
Examined:Gregor Kastner,Dealing with Stochastic Volatility in Time Series Using the R Package stochvol,updated article/vignette source,sections Model specification,Prior distribution,and MCMC sampling. Returned content was bounded;the entire vignette and all cited papers were not examined.
Source:https://github.com/gregorkastner/stochvol/blob/HEAD/vignettes/article.Rnw
Git blob:db70996c09215759eb65a0929193d8bdcdd74887.
The discussion motivates moving between equivalent parameterizations rather than assuming one dominates everywhere. Its financial stochastic-volatility priors and observation model are NOT imported into CEAR.

## p.1 para 7 -- hits: covariance; prior

Our derived scale move is specific to the existing CEAR half-normal seasonal-scale prior. For group s,let lambda_i=omega_i/tau_s^2 and q_s=tau_s^2. Given lambda,the observation covariance is unchanged. Combining tau_s~HalfNormal(0,1),omega_i~Gamma(nu/2,rate nu/2),and the change-of-variables Jacobian gives:
 q_s | lambda ~ Gamma(shape=(n_s nu+1)/2,rate=(1+nu sum_i lambda_i)/2).
After drawing q_s,set tau_s=sqrt(q_s),omega_i=lambda_i q_s. This is an exact conditional update under the stated model,not an ad hoc variance inflation. We call it scale interweaving;we do not claim to have implemented the stochvol algorithm or proved a guaranteed efficiency improvement.

## p.1 para 8 -- hits: posterior; prior; against; gaussian; elliptical

## Native work completed
Checked the prior-transform Jacobian against the published CEAR prior density;the difference is only the omitted constant normalization of the two uniform log-priors. Tested round trips,conditional-variance invariance,the derived Gamma density,and a blocked elliptical sampler against a known Gaussian posterior. A40,000replicate prior-stationarity experiment returned mean tau0.79954(expected0.79788),mean omega0.99958(expected1),and tau/mean-omega correlation-0.00435(expected0). A short joint-kernel test retained paired z/omega/beta indices. These are software/mathematical checks,not full sampler SBC or empirical convergence.

