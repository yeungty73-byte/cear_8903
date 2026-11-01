# R04_PARTITION — conditional loss, sampling units, and topology

R03 anchor: 11a7b654521ae6adc0bdb892617066ab59313c9a. Preserve R03 forecasts and all original models. No new fitted model or causal claim is introduced.

## Reading

Chazal, F., & Michel, B. (2021). An introduction to topological data analysis: Fundamental and practical aspects for data scientists. Frontiers in Artificial Intelligence, 4, 667963. Native canonical graph/radius run: 82 nodes, 969 positive-PMI edges, radius 2.074, 18 radius phrases. Bibliographic fragments entered the cover; expanded reading used PDF pages 20–23 rather than treating the cover as sufficient. Support-estimation rates require explicit sampling assumptions; bootstrap validity is specific to the object and assumptions. The survey discusses persistence of regression functions, which is distinct from persistence of predictor point clouds.

Maroulas, V., Nasrin, F., & Oballe, C. (2020). A Bayesian framework for persistent homology. SIAM Journal on Mathematics of Data Science, 2(1), 48–74. Native canonical graph/radius run: 80 nodes, 806 positive-PMI edges, radius 1.276, 10 radius phrases. Expanded PDF pages 9–11: assumptions M1–M3 and Theorem 3.1 specify a Poisson-process intensity model and marked observation kernel; Theorem 3.1 also states independent observed diagrams. This is not a posterior for the pollutant-response regression, and is not implemented by assigning bootstrap weights to squared prediction errors.

## Rule before the partition audit

For each preserved prediction table, define paired daily loss difference as reference squared error minus candidate squared error. Keep the same observed dates for both losses. Compare seven fixed k=12 contrasts at block lengths 14 and 28 days. Retain the R03 fold-split construction beside calendar blocks anchored on 1970-01-05 without a fold-label component. Missing dates are never compressed into adjacency.

For each partition, draw 6000 independent Exp(1) weights on the observed blocks and use the same weights for every contrast. The loss functional is sum(weight times block loss sum) divided by sum(weight times block observation count). Normalized block weights have a Dirichlet(1,...,1) distribution; the reported quantity is an observation-count-weighted block-loss functional, conditional on fixed predictions and observed support. It is not a parameter posterior or posterior predictive distribution for new outcomes. Exchangeability of the chosen blocks is an assumption, not established by their count. No verdict is issued for fewer than 30 blocks; that threshold is an inherited workflow safeguard, not a theorem establishing sufficiency. Dependence and reuse of development windows remain obstacles even above the threshold.

Check: point losses must be invariant to partition; calendar results must be invariant to fold relabeling; identical predictions must yield zero paired losses. Action on invalid dates, duplicate days, nonfinite predictions, mismatched manifests, or note collisions: stop without replacing R03. Report cross-specification common dates and equality of stored responses; do not pool specification counts as independent sample sizes.

## Native scope and findings

Parsed the supplied R03 console output: 120 primary rows across 24 cases, displayed to six decimals. Weather-local beats the background model in 24 cases. Sensor-local beats weather-local in 16; centroid-local does so in 16. Both original sensor and centroid linear models beat all three local candidates in four cases: road 510129, PM2.5, HH and WV, F8 and F9. These are descriptive dependent-specification counts, not binomial trials or a model selection rule.

Three available daily tables were reconstructed natively, matching the printed primary RMSEs; both available legacy NO2 prediction tables were reproduced within 1e-12. The 28-day calendar partition has seven blocks for each NO2 table versus nine fold-split blocks, and four for the PM2.5 table versus five. Point losses are unchanged. No 24-table native refit is claimed. The local R04 entry point audits all 24 archived R03 prediction tables, reruns canonical Maroulas reading from the verified R02 source inventory, and appends these notes. Native Chazal reading artifacts remain in the delivered research bundle.
