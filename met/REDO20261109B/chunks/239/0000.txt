## CJ. Zimmerman & Ver Hoef 2024, stat85b parts 1-2 -- pp. 32, 39, 55, 57, 79, 137, 155-157, 166, 207, 216, 238, 399 (covariance structures, ESDA, GLS and confounding, isotropic models, likelihood) -- CEAR v1.0.24, 2026-10-15, Fable
Reading one of two this turn. Four pages earn, and two of them close assumption-register rows.
p. 79 (3.6.3, additional structure in the dependence). "A graphical diagnostic for assessing separability of the covariance function may be
constructed from the sample acf ... Under separability, we should expect the sample acf {C(h_u, h_v)} to be approximately proportional to
{C(h_u, 0) C(0, h_v)}, and consequently that the matrix whose (k, k')th element is C(h_u_k, h_v_k') should be well-approximated by a rank-one
matrix. A scree plot of the eigenvalues ... A large drop from the first to the second eigenvalue ... supports a separability assumption." Also:
"At least three directions are needed to distinguish isotropy from geometric anisotropy, and four or more" for non-geometric. Earns one
sentence (5, the tab:sep Reading; in v7.100ax) and one tool: tab:sep tests separability by the ratio rho_s(u) at three lags; the book's
scree test is the model-free complement and is the next version of hh_count_septest (register row `separability: ratio test -> add scree').
For the receptor anomalies the space axis has four sites, so the matrix is 4 x K and its second eigenvalue is the statistic.
p. 137 (5, spatial confounding). Restricted spatial regression and its Hughes-Haran variant "yield inferior inferences and we strongly
discourage using them. Instead, we recommend sticking with the GLS-based analysis ... For those data analysts who are extremely concerned
that spatial confounding has adversely affected their GLS-based analysis, we suggest that they either revert to an OLS-based analysis, or
use the OLS estimator but properly account for spatial correlation in the estimation of its variance." And on bias: it "only arises if the
regression variables are regarded as random variables and are correlated with the spatial random effects". Earns one sentence (7, beside
the CR1/DK3 line): the estimator of eq:site is exactly the book's fallback -- OLS with a dependence-aware variance (day clusters, Driscoll-
Kraay) -- and its remaining hazard is not confounding bias but under-coverage, which C11's wild-cluster bootstrap measured at 0.04. Owed.
pp. 55, 155 (measurement error as nugget). The residual "may be decomposed into two or more additive components ... Z(s) ... and delta(s) ...
measurement errors"; the nugget is "the jump in C(r) at the origin" and a covariance with nugget "could result from homoscedastic, spatially
uncorrelated measurement errors". Earns one clause (5 or 8.4): the PurpleAir A/B channel disagreement (the B/A ratios of the health remark)
is the direct estimate of the nugget this book defines, so the west-side cluster's within-cluster correlation (0.88 og-wv) is a correlation
of the signal above a measured nugget, not of raw readings. Owed, low priority.
p. 157 (geometric anisotropy): "the form of anisotropy observed most often in practice is a direction-dependent range", parameterised by an
angle and a ratio (eq. 6.8). Noted beside BF's p. 118 (the haul-road residual anisotropic along the road axis): the kernel's Gaussian
footprint is a geometric anisotropy with the angle set by the road bearing, which is the register's form for the `spatial twin' remark.
p. 207 (likelihood-ratio tests "predicated on ... increasing-domain asymptotics"; REML comparisons valid only across covariance structures)
earns a caution for M4: the marginal-likelihood comparison of Gaussian vs t is across likelihoods with the mean structure fixed, which is the
permitted case. pp. 32, 39, 57, 166, 216, 238, 399 earn nothing new (overview, exercises, index).
Reading two of two: the met83e comb (Stull, the pre-strip-list hand comb) -- its index holds thermo-diagram, front and thunderstorm pages
(120, 125, 157, 161, 335, 414, 433, 435, 438, 513, 515, 653) and the two already read (733, 749); it is retired without reading, and the
pedagogy strings that chose it are the ones strip_v1.csv now removes. The queue for the next turns: bay84a ch. 5.2 under `evidence; Ockham;
model class; transitional model'; Seinfeld disp83k/m/n only after the earlier chats' notes (v1.0.21-22) are checked for them.
References to find (TL/Gemini): Hughes & Haran 2013 (restricted spatial regression; J. R. Stat. Soc. B 75); Paciorek 2010 (spatial
confounding; Statist. Sci. 25); Zimmerman & Ver Hoef 2022 (RSR inference; Amer. Statist.); Hoeting et al. 2006 (model selection under spatial
dependence; Ecol. Appl. 16); Kelly et al. 2017 and Zheng et al. 2018 (OPC-type PM sensor nonlinearity, from Li et al. p. 136); Concas et al.
2021 (ACM Trans. Sens. Netw. 17, LCS calibration survey); Malings et al. 2019 (AMT 12, general calibration of low-cost gas sensors); Miskell
et al. 2019 (Atmos. Environ. 214, hierarchical sensor network); Hoi, Yuen & Mok 2009 (Atmos. Environ. 43, time-varying PM10 model).
