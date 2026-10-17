
## READING_NOTES add DU -- 2026-10-17 14:16 CDT (15:16 EDT) (CEAR v1.0.29)  [private]

### Gneiting (2002), JASA 97(458), 590-600 -- read for the L1 joint residual
Graph: hh_reading_graph.py v0.5.4 on a page-marked excerpt of the repo text layer (pp. 2, 3, 5, 7, 8), tag cov86a, run natively;
seeds "space-time interaction; full symmetry; separable model"; 33 nodes, 139 PMI edges. Top lift: full symmetry 4.01, separable model 3.53,
correlations 1.62, environmental 1.55, lags 1.40. Strongest edges: full symmetry--environmental; separable model--correlations;
lags--separable model; stationarity--residual field. --question "space-time interaction;full symmetry;separable model;correlations;environmental;lags".
Limit: excerpt, not the whole paper, so the global PageRank is the excerpt's; the sandbox node and edge tables were lost in a wipe,
so the run block reruns the graph on the excerpt and on the full text layer.

Quotes (radius = the edge's sentence window):
- Q-DU1 (p. 3, full symmetry--environmental): "The assumption (5) of full symmetry is often violated when environmental, atmospheric, or
  oceanographic data are influenced by dynamic processes such as prevailing winds or ocean currents."
- Q-DU2 (p. 5, separable model--correlations): "the case beta = 0 corresponds to a separable model, in which the spatial correlations
  for different values of the temporal lag u are proportional to each other."
- Q-DU3 (p. 5, validity): with tau >= beta d / 2 and tau >= d / 2 fixed, "the purely spatial covariance function and the purely temporal
  covariance function are independent of beta" -- beta is then interaction alone.
- Q-DU4 (p. 7, lags--separable model): "a meaningful distinction between separable and nonseparable covariance structures may not be
  feasible at higher lags."
- Q-DU5 (p. 7): square-root transform "to make the marginal distributions approximately normal", seasonal effect removed first.
- Q-DU6 (p. 2, stationarity--residual field): "Z(s;t) will denote a transformed variable or a residual field"; "stationarity in space
  and time needs to be assessed from case to case."

Method consequences (implemented this turn):
1. hh_l1_joint family C = sigma^2 psi^-1 exp(-c h psi^(-b/2)), psi = A|u|^(2 alpha) + 1, d = 2: tau = 1 >= b d/2 = b for b in [0,1],
   alpha in (0,1] -> valid (Gneiting eq. 14, gamma = 1/2). Kept.
2. Q-DU1 -> gate G6 (hh_l1_gate.py). Hourly PM2.5 kappa already shows lead-lag gaps 0.07-0.17 (5 of 6 pairs > 0.10); the daily gap is
   checked before the run; if > 0.10, b is reported as a range.
3. Q-DU4 -> b is identified from short lags only; with daily data and three receptors b stays a range (agrees with BCG).
4. Q-DU5, Q-DU6 -> gates G5 (skew of the standardised excess) and G7 (half-mean shift) before MCMC.
