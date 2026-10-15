## AS. The count-side interval made Bayesian: hh_window_bayes.py v0.1 (CEAR v1.0.23, 2026-10-14, Fable; main 3c97341)
TL's question: still Bayesian all the way? The receptor side is (normal--gamma DLMs, the MDM, Bayes factors, posterior probabilities in
tab:pool and tab:hac). The count side's intervals were not: tab:tadawin and tab:heavydose carried block bootstraps, and the ar1_neff t interval
of AQ.3 was a frequentist stopgap chosen for calibration. It is superseded this turn and stays on file as a check, not as a result.

### AS.1 The model
y_t = mu + delta 1[post26] + e_t, e_t = rho e_{t-1} + eps_t, on the two windows in calendar order with the inter-window gap as a stationary
restart (Prais--Winsten weight sqrt(1 - rho^2) on each window's first day). Reference prior on (mu, sigma^2); Zellner g-prior on delta with
g = n (unit information), so BF10 for a step against no step is closed-form (Liang et al. 2008; Robert 2007 ch. 4); rho uniform on a grid of
191 points over (-0.95, 0.95), integrated exactly -- the delta posterior is a mixture of Student-t densities over the rho grid, nothing is
sampled. The reference-prior (g -> infinity) interval is reported beside the g-prior one; it coincides in form with the ar1_neff interval,
which is the bridge from AQ.3. GARCH is not in scope: no estimand in Section 8 is a conditional variance, and the screens (AO, AP) show
weekday and seasonal means with AR(1)-type memory, not volatility clustering.

### AS.2 Selftest (AR(0.6) daily, planted +30, 57-weekday windows)
delta 36.6 [12.8, 59.5] with g = n; rho 0.57 [0.43, 0.71]; log10 BF10 2.62. Null series: log10 BF10 -0.93 and the interval covers zero.
Reference-interval coverage 0.958 over 120 Monte Carlo windows (ar1_neff 0.94; one-week calendar blocks about 0.85; four-week 0.6).
Output per station x baseline: posterior mean and 95 percent credible interval of delta, Pr(delta < 0), rho posterior, log10 BF10, the
reference interval, the plain difference of means. met/hh_window_bayes_v1.csv.

### AS.3 What it is for in the TeX
tab:tadawin's two contrast columns become posterior means with credible intervals and gain Pr(delta < 0) and log10 BF10, in the form of
tab:pool; the 8.2 dl lines L1467--1471 cite the same rows; tab:heavydose's ctrl25/post26 intervals follow by the single-window form (ar1_ci
is the reference-prior case of the same model with delta absent). The night grid's per-channel share contrasts take the same model on the
daily share series, written after the covariance table is read whole. The derivation panel in 8.2 gains one line stating the model and
its priors; the Section 5/7 parallel (DK on the receptor side, AR(1)-integrated normal--gamma on the count side) is the sentence that
reconciles the two sides' error models.

### AS.4 Hyper-modern, queued and not built tonight
(i) Gaussian-process regression with a Matern-3/2 kernel on the weekday series and a step mean, rho replaced by a length scale -- the
screens' independence lags (8--16 business days) are the prior centre for that length scale; (ii) a negative-binomial state-space model for
the heavy counts when a station's daily mean falls below ~50 (none of the five core stations does); (iii) the shelf's
"Air Quality Monitoring and Advanced Bayesian Modelling" (Li, Hoi, Mok, Yuen 2023) goes through hh_reading_terms / hh_reading_graph next for
the receptor-side analogue of (i). Each is a method change with a citation owed before it enters Section 8.

### AS.5 Page 44
No Overfull line in prelim_log.txt, so the box that leaves the page is not a paragraph overflow but a box that cannot break across pages (a
dl or a tcolorbox inside a float or a minipage). The lines of the FEM panel are requested with their numbers so the culprit is anchored.
