## READING_NOTES add FD -- 2026-10-19 20:10 CDT (21:10 EDT) (CEAR v1.0.31)  [private]
### Chipman, George and McCulloch (2010). BART: Bayesian additive regression trees. Annals of Applied Statistics 4(1), 266-298. Graph bart86a, native.
Prose extract pp. 1-11 (Sections 1-3.2; the connector copy stops at the partial-dependence definition). Seeds: regularization prior;
weak learner; partial dependence; variable selection; backfitting; interaction effect; shrinkage; default. 63 nodes, 333 PMI edges.
Lift: weak learner 4.73, default 4.26, variable selection 4.25, shrinkage 3.67, partial dependence 3.25, interaction effect 3.19,
backfitting 1.72, regularization prior 1.70 (the hub, with 'trees' at 27 sentences). Stdout in graph_bart86a_stdout.txt.
### Quotations with consequences (for the queued BART run on met\l1_design_no2_v1.csv and the PM2.5 twin)
1. p. 2: "BART is not equivalent to posterior averaging of single tree fits of the entire function f." -- The verdict machinery must read
   BART's draws as draws of one sum, not as a model average; Pr(effect > 0) is taken on the posterior of the partial-dependence
   difference, never on per-tree splits.
2. p. 4: terminal-node parameters are main effects when a tree uses one input and interaction effects when it uses more -- "the
   sum-of-trees model can incorporate both." -- This is the instrument for the heavy x wind x season interactions that the BB (linear in
   its columns) cannot see; rule B1: the BART run reports inclusion frequency for heavy, light, wind, month and their pairs.
3. p. 4: "we sacrifice Bayesian coherence by using the data to calibrate our priors, [so that] our priors are not in severe conflict
   with the data." -- Stated beside the result as an assumption (directive 22), with the Y range used for the mu prior written down.
4. p. 6: alpha 0.95, beta 2 give prior mass 0.05, 0.55, 0.28, 0.09, 0.03 on 1-5 terminal nodes; p. 7: k = 2, sigma prior (nu, q) =
   (3, 0.90); p. 8: m = 200 and "it seems only important to avoid choosing m too small." -- Rule B2: the defaults are the first run;
   k in {1, 2, 3} and m in {50, 200} as the sensitivity grid; a verdict stands only if it holds across the grid (same device as the
   c-grid of FA).
5. p. 10: "restarts of the backfitting MCMC algorithm give remarkably similar results ... we run one long chain." -- Rule B3: two
   chains anyway, and the verdict is read from both; a disagreement is reported as unresolved.
6. p. 11: intervals "widening at x values far from the data" and the partial-dependence function as the marginal-effect summary. -- The
   heavy-class effect is reported as the partial dependence at the 25th and 75th percentiles of heavy count, with its interval; that is
   the quantity the FREIGHT-LINKED verdict of EV is restated on when BART runs.
### Honest limits
Sections 4-8 (probit BART, the 42-dataset bake-off, timing) unread; the probit form matters only if a threshold-exceedance outcome is
ever modelled, which the current design does not.
