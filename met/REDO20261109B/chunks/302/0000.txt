## READING_NOTES add EX -- 2026-10-19 14:40 CDT (15:40 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), sections 2 and 4 -- graph bb86h, seeds 'bias correction; percentile interval; skewness; transformation'
Top edges: percentile--becomes efron 3.26; confidence interval--confidence intervals 3.43; classic--classic bootstrap 3.43.
Q-EX1 (p. 4) "it may be considered a bit annoying that the skewness of" the BB posterior and the true posterior differ (eq. 2.3) -- the BB
matches the first two moments, not the third.
Q-EX2 (p. 10) "the bias correction is not concerned with frequentist coverage probabilities, but is a simple way of repairing the BB estimate
of G_n so as to get the mean of h(theta(F)) straight"; (p. 11) "It should also be possible to construct a Bayesian skewness correction, cf.
(2.3), but this is not pursued here."
Q-EX3 (p. 22) "the distribution of F - F_{n,B} is typically skewed", so an asymmetric band can be preferable to the symmetric one.
Consequence: the opening-window posteriors for b and c are reported as quantile intervals (asymmetric) and the point as the median, which
the script already does; the second-moment match means the Pr thresholds are honest to second order and the skewness is unmodelled -- a
line for the Status wording when an interval is lopsided. No new code.
