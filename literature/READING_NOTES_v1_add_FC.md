## READING_NOTES add FC -- 2026-10-19 19:05 CDT (20:05 EDT) (CEAR v1.0.31)  [private]
### Ferguson, T. S. (1973). A Bayesian analysis of some nonparametric problems. Annals of Statistics 1(2), 209-230. Graph fer86a, native.
Prose extract of pp. 2-3 and 7-12 (the formula-garbled OCR lines dropped; the full txt is in text_lit for the local radial run). Seeds:
dirichlet process; parameter a; support; discrete; posterior; point mass; prior information; sample of size. 63 nodes, 359 PMI edges.
Lift: prior information 8.69 (one sentence, p. 3), posterior 3.53, discrete 2.99, point mass 2.52, sample of size 2.34, parameter a 1.99,
dirichlet process 1.79 (22 sentences, the hub). Stdout in graph_fer86a_stdout.txt.
### Quotations with consequences
1. p. 2, properties (I) and (II): "The support of the prior distribution should be large" and "Posterior distributions ... should be
   manageable analytically. These properties are antagonistic." -- The L1 v0.3 design sits exactly on this trade: the refit-t GP is (II)
   without (I); the BB is (I) without a predictive; the Lyddon MDP (FA) buys (I) at the price of one extra parameter c.
2. p. 2, main theorem: posterior of P given X_1..X_n is Dirichlet with parameter a + sum of point masses. -- With a = c f_theta this is
   literally Lyddon's eq. (4); rule C1's reading of c as an effective sample size is Ferguson's a(whole space) and needs no new argument.
3. p. 3: "P chosen by a Dirichlet process is discrete with probability one ... we expect eventually to see one observation exactly equal
   to another." -- Consequence for the residual-law question in FN: the DP residual model gives a predictive but never a density; the
   cool-season coverage test (>= 0.90 on held-out weeks) is therefore the right criterion and a density-based one (KS, Jarque-Bera) is not.
4. p. 8, Proposition 1 and its warning: a and P share expectations, E P(A) = a(A) over a(whole), yet "a and P may be mutually singular."
   -- The centering t density tells us where mass sits on average, not what any posterior draw looks like; the TeX wording for L1 v0.3
   must say 'centred on' and never 'distributed as'.
5. p. 9, Proposition 3 and the support remark: the support contains every Q absolutely continuous with respect to a, and nothing else.
   -- Rule C4 (new): the centering t must have support on the whole real line for residuals (it does); a bounded centering, had we used a
   Beta on a clipped range, would have excluded every excess beyond the clip from the posterior's support.
6. pp. 11-12, the gamma-increment construction: P = sum_j P_j delta_{V_j} with normalised jumps and V_j iid Q. -- This is the
   stick-breaking that Lyddon's aNPL truncates; with c small the first few jumps hold almost all the mass, which is why the pure BB
   (c = 0) reweights observed weeks and nothing else. One sentence for the derivation box, beside Lyddon quotation 6.
### Honest limits
Only prose was graphed; Section 5 (the two-sample Mann-Whitney and the quantile sign test, pp. 13-22) was beyond the connector copy and is
the next radial expansion, because its two-sample form is the shape of the heavy-against-light contrast.
