## READING_NOTES add EO -- 2026-10-18 19:05 CDT (20:05 EDT) (CEAR v1.0.30, second session)  [private]
### Correction to EN
The 1991 bootstrapping paper is Hjort, N. L. (1991), Bayesian and empirical Bayesian bootstrapping, University of Oslo and Norwegian
Computing Centre, May 1991 -- not Laird and Louis. Q-EN3 is Hjort's. The text_lit slug keeps the old file name; the citation is corrected here.
### Hjort (1991) -- graph bb86b, seeds 'prior sample size; empirical Bayes; smooth functional; bias correction'
Top edges: empirical bayesian--bayes solutions 4.05; prior sample--sample size 3.87; empirical bayes--bayes solutions 3.76. Radial windows:
Q-EO1 (p. 3) "When the prior sample size parameter a goes to zero (corresponding in a certain sense to the case of a 'noninformative
nonparametric prior' for F) the BB becomes Efron's classic bootstrap."
Q-EO2 (p. 13) "In the best case one has m previous measurements X0_i that come from the same F as the new X_i's. Then one may use a = m
(indeed the 'prior sample size') and F0 equal to a smoothed empirical distribution or some fitted normal".
Q-EO3 (p. 14) "a frequentist inspired double bootstrap method for fitting a good weight a / (a + n) in the mixture a / (a + n) F0 + n / (a + n)
F_n was suggested in Hjort (1988)"; Section 6B: cross validation, and Rubin-Efron "as empirical Bayes solutions".
Q-EO4 (p. 10) a Bayesian bias correction of the BB percentile interval "is not concerned with frequentist coverage probabilities, but is a
simple way of repairing the BB estimate".
Consequence: R14's prior mass a need not be a fixed grid. Hjort gives two principled settings -- a = m when F0 comes from m earlier
measurements of the same kind, and a chosen by cross validation of the mixture weight a / (a + n). For L1 v0.3: F0 is the third-form GP
predictive fitted on the pre-period, m is the number of pre-period receptor-days, and a is fitted by leave-one-week-out predictive score;
the grid {0, a_cv, 2 a_cv} replaces {0, 10, 50} (METHOD_NOTES FC).
