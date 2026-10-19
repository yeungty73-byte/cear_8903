## READING_NOTES add ET -- 2026-10-19 03:20 CDT (04:20 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), section 6B -- graph bb86g, seeds 'double bootstrap; cross validation; training set; smoothed empirical'
Top edges: training set--empirical 3.12; dirichlet process--dirichlet 2.48.
Q-ET1 (p. 14) "the kind of schemes described above can be used on the basis of only the given data set, by dividing it into a small training
set and the remaining test set, or by some more elaborate cross validation strategy. A simple version of this is as follows: pick a data
points to constitute the training set, from which the nonparametric guess on F is F_a, the empirical c.d.f. for these."
Consequence, the operational form of R14's a_cv for L1 v0.3 and for hh_opening_windows v0.2: the pre-period is split by week into a
training set (the prior guess F0 = the pre-period seasonal cycle fitted on those weeks) and a test set; a is chosen to minimise the
leave-one-week-out predictive score of the mixture a / (a + n) F0 + n / (a + n) F_n on the test weeks. Hjort's own choice a = m (the
training size) is the default when the score is flat in a.
