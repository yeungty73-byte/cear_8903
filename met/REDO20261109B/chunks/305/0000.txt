## READING_NOTES add FA -- 2026-10-19 16:40 CDT (17:40 EDT) (CEAR v1.0.31)  [private]
### Lyddon, Walker and Holmes (2018), Nonparametric learning from Bayesian models with randomized objective functions. NeurIPS 31. arXiv:1806.11544v2.
Graph lyd86a, native, on text_lit/dbx_cear/literature/2018 Nonparametric learning ... .txt (pp. 1-8 of the connector copy; the appendix and
supplement were truncated and are queued for radial expansion on the local run). Seeds: concentration parameter; posterior bootstrap;
misspecif; centering model; pseudo-sample; effective sample size. 78 nodes, 453 PMI edges; lift ordering: effective sample size 4.61,
posterior bootstrap 4.41, pseudo-sample 3.84, concentration parameter 3.46, centering model 3.04. Top edges: argmax expected--expected
utility 3.78; pseudo-sample--mixing posterior 3.08; predictive--posterior predictive 3.27. Stdout in graph_lyd86a_stdout.txt.
### Quotations with consequences (page numbers of the arXiv v2)
1. p. 1: "A concentration parameter, c, in the nonparametric prior quantifies trust in the baseline model ... c -> infinity recovers the
   standard model-based Bayesian update while c = 0 leads to a Bayesian bootstrap estimator." -- This is exactly the dial FN wrote as
   'a' for L1 v0.3; the letter changes to c to match the source. The two endpoints already in the repo (refit-t GP form; hh_l1_bb.py)
   are the c = infinity and c = 0 faces of one object.
2. p. 3, eq. (4): posterior F | theta, x ~ DP(c + n, c/(c + n) f_theta + 1/(c + n) sum delta_x_i); "The concentration parameter c is an
   effective sample size, governing the trust we have in f_theta." -- Rule C1: c is reported in days of receptor data, beside n, never
   as a bare number; c = n is the equal-trust point and joins the grid {0, c_cv, 2 c_cv, n}.
3. p. 5, Algorithm 1: draw theta^(i) from the mixing posterior; draw T pseudo-observations from f_theta^(i); weights ~ Dirichlet(1, ..., 1,
   c/T, ..., c/T); solve the randomly weighted objective. -- Rule C2: the mixing posterior is the refit-t GP posterior already fitted
   (hh_nu_select nu per site); pseudo-days are drawn per site and season; T = n per draw (the Dirichlet(1,...,1,c/T,...) form makes T a
   discretisation choice, not a model choice). The weights fall on week blocks, as in hh_l1_bb.py, with the pseudo-days forming their
   own blocks; the dependence rule of EN (two-week blocks when adjacent-week residual correlation > 0.2) is unchanged.
4. p. 5: aNPL -- stick-breaking Beta(1, c) terminated when the unaccounted mass times c/(c + n) falls below epsilon; "epsilon = 1e-4 and
   c = 1 only utilizes the centering model for n < 10,000." -- Rule C3: with n ~ 600 cool-season days per site, the model is not switched
   off by aNPL at any c we would entertain; the adaptive form is therefore not needed and the fixed-c grid stands.
5. p. 6, Theorem 1: "The posterior predictive of the MDP with c = 0 asymptotically dominates the standard Bayesian posterior predictive
   up to o(n^-1)." -- Consequence for the FN gap ('what does next quarter look like'): the MDP marginal (6) is itself a predictive --
   a mixture of the centering t-density and the empirical measure with weights c/(c + n) and n/(c + n). So the predictive that the pure
   BB lacked exists under c > 0 and is the quantity to score on held-out cool-season weeks (coverage >= 0.90, the test the three GP forms
   failed). The claim is predictive dominance in KL, not a correct residual law; statements about the law itself remain out of scope.
6. p. 7: "convex combinations of (randomly-weighted) empirical sufficient statistics and model sufficient statistics from the parametric
   posterior. The distribution of the random weights is governed by c and n only." -- Reading aid for the ND panel: the whole method is
   one convex combination; the derivation box for L1 v0.3 can be written as that single line plus the Dirichlet weights.
7. p. 2: WLB "provides an exact representation of uncertainty for the model parameters that minimize the Kullback-Leibler divergence ...
   regardless of model validity." -- The target of L1 under misspecification is the KL-nearest member of the heavy/light/wind/month
   family, which is what FREIGHT-LINKED-BB and TRAFFIC-LINKED-BB (EV) were already estimating; the wording of their Status lines may
   state 'KL-projection coefficients' without further hedging.
### Honest limits
The connector text stops at p. 8; the supplementary guidance on setting c (their Section 1) is unread, so c_cv by Hjort's cross-validation
(ET) remains our rule for the data-chosen point. No Lyddon appendix claim is used.
