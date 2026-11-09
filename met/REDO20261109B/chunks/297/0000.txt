## READING_NOTES add ES -- 2026-10-18 20:25 CDT (21:25 EDT) (CEAR v1.0.30, second session)  [private]
### Carota (2009), Beyond objective priors for the Bayesian bootstrap analysis of survey data -- graph bb86f, seeds 'informative prior; finite population; total prior weight; sensitivity'
Top edges: suitable informative--population proportions 2.42; probabilities--constraints multinomial 2.42; sample--distinct values 2.38.
Q-ES1 (p. 2) a = sum a_j "is called the total prior weight"; the multinomial likelihood is the product of p_j^{n_j} over the observed counts.
Q-ES2 (p. 4) the a_j "can be interpreted in terms of counts of 'conceptual observations' from the discretized version of the model M_i, while
the total prior weight ... which controls the prior variance of p_j, turns out to express our prior degree of belief in this discretized
version" -- the prior 'size' of a parametric model embedded in the BB.
Q-ES3 (p. 7) Aitkin's flat informative prior misleads because its parameters are "constrained all to take the same value ... before the amount
of the total prior weight" is set; the remedy is a prior whose shape follows the model and whose weight is graduated.
Q-ES4 (p. 8) variance homogeneity, "and more generally constraints on the multinomial probabilities", enter the BB "by graduating the total
prior weight" with the a_j set from a Box-Tiao variance-component model.
Consequence: the seasonal-variance fourth form for L1 can be carried as Carota's graduated prior rather than as a new likelihood -- a_j
proportional to the GP predictive at each design point with season-specific total weight a_s; R14's a becomes a pair (a_cool, a_warm), each
fitted by Hjort's cross-validation (EO). Rule written for L1 v0.3; not run.
