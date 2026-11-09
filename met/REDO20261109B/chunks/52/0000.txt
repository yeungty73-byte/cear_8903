
## METHOD_NOTES add DU -- 2026-10-17 (CEAR v1.0.28)  [rules fixed before any real run]

### 1. The year-aggregation contradiction, located and stated formally
Screen claim (Sec. 5): "aggregate up to the day, not the year". Precise form:
- (A1) The day is u_min: the smallest unit integrating the diurnal cycle. It is not u_max.
- (A2) Ybar_T := |T|^-1 sum_{d in T} y_d estimates theta_T := (1/12) sum_k mu_{T,k} without bias  <=>  sum_k (pi_{T,k} - 1/12) mu_{T,k} = 0, where pi_{T,k} is month k's share of T's days.
- (A3) Var(Ybar_T) = |T|^-2 1' Sigma_T 1 > sigma^2 / |T| when rho > 0  =>  intervals need blocks >= L* (Tab. acf: 48-61 h for PM2.5).
- (A4) A contrast or trend across years has n = #years replicates, of unequal precision when coverage varies  =>  OLS on annual points is not admissible as the inferential line.
- (A5) A year-aggregated figure breaks (A2) when a year is month-incomplete, (A3) when it draws no interval, (A4) when it fits a line through year points. Westside Part B v3: 83 site-years pass the 50-day rule, 16 are quarter-incomplete, 6 carry hard flags.
Remedy = R4 below. The figure numbered 10 must be identified from the current .aux (the .aux on main is stale: 10 pages, one figure); candidates fig:westside, fig:porttrend.

### 2. Rules (hh_screen_parity.py v0.1)
- R1 |skew(y)| > 1 AND |skew(log y)| < 0.5  =>  Gaussian-likelihood methods on log scale.
- R2 every bootstrap block >= L*_s.
- R3 |rho_ss'(0)| >= 0.2 AND max_u<=6 |kappa(u) - 1| > 0.10 (both lead orders)  =>  non-separable  =>  cross-site contrasts remove the shared term first. |rho(0)| < 0.2  =>  kappa undefined, R3 n/a.
- R4 a year is drawn iff every month has >= 75 % of its days; drawn value = month-standardised mean with within-month block-bootstrap interval; inferential trend = slope of daily anomalies, block-bootstrapped; annual-point OLS drawn beside it, faded (new beside old). Inadmissible years drawn hollow at std_imputed, never dropped.

### 3. Parity validity check (decides whether the SO2 and traffic rows are reported)
The PM2.5 hourly row from the same code must reproduce Tab. acf: L* within +-12 h of 48-61 h and kappa deviation pattern of Tab. sep. If not, the parity code is wrong and its SO2 / heavy-traffic rows are withheld until fixed.

### 4. Key-phrase method (hh_corpus_keyphrase.py v0.1)
score = log1p(C-value) * log1p(G2 vs rest of corpus); keep G2 > 10.83, f >= 3, pages >= 2; nested shorter terms suppressed. G2 against the other documents removes generic academic vocabulary; page spread removes one-page artefacts. Outputs feed findstr /I /G: and hh_reading_graph.py --seed (semicolons).

### 5. Detectability bound for the foundation (script next turn: hh_detectability.py)
- MDI_s := 1.96 * sigma_a,s * sqrt((1 + rho1_s)/(1 - rho1_s)) / sqrt(n_s)  (exposed hours, AR(1) inflation).
- Delta_hat_s := q_bar * w_bar_s, q_bar = heavy veh/h * EF_PM2.5 (g/veh-m), w_bar_s from met/hh_linesource_weight_summary_v2.csv.
- Rule: Delta_hat_s < MDI_s  =>  the NONE verdict at s is uninformative and the Status reads "not detectable", not "refuted". Delta_hat_s >= MDI_s AND NONE  =>  "refuted" stands.
- Needed input (wish list): a heavy-duty diesel PM2.5 running EF (MOVES class 61/62) for 2024-26.

### 6. Prose walls
hh_wall_scaffold.py writes tex_staged/walls_v1.md. Rewrite order = the six largest lines in tex_prose_audit v6: L1772 (298 words, Network MDM), L969 (122, line-source Status), L1688 (97, terrain/freight land use), L1771 (85, count-side separability), L1029 (79, neutral-slice Status), L1283 (71, aggregation Staircase).
