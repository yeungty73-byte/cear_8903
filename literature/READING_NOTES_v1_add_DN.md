
## READING_NOTES add DN -- 2026-10-17 (CEAR v1.0.28)

**Sources applied this turn (house holdings): Kass & Raftery 1995 (literature/1995 Bayes Factors.pdf); Robert 2007, The Bayesian Choice (decision-theoretic foundations).**
- (B1) A one-sided test of H1: theta > 0 against H0: theta <= 0 under a flat (or symmetric, diffuse) prior gives Pr(H1 | y) close to the one-sided frequentist confidence level; at prior odds 1 the Bayes factor equals the posterior odds. => every bootstrap or CR1 interval on record converts into Pr(H1 | y) through the normal approximation, without a new run.
- (B2) Kass-Raftery grades 2 ln B10: 0-2 not worth more than a bare mention, 2-6 positive, 6-10 strong, > 10 very strong. => tab:programme cites the scale; captions state Pr(H1 | y) and, where large, B10.
- (B3) Decision theory (Robert 2007): an action is chosen by posterior expected utility; for several parties, a Pareto-admissible action raises each party's utility. => L5 rule: measure m admissible iff Pr(Delta U_g(m) > 0 for every group g | y) >= 0.95.
- (B4) Joint hypotheses from marginal posteriors: Frechet lower bound Pr(A and B) >= Pr(A) + Pr(B) - 1, valid under any dependence. => fig:femrecon joint sign test.

**Pre-registered questions for the next reading-graph run (seeds: bayes factor; posterior odds; prior odds; decision; utility).** Q-DN1: Kass-Raftery treatment of one-sided tests and the Lindley paradox for point nulls (do our point nulls need a proper prior?). Q-DN2: Robert ch. 2 and 5 on loss functions for multi-party decisions.
