# METHOD_NOTES_v1_add_HN.md — lane HN, CEAR v1.0.39, 2026-11-01 20:45 CST (21:45 ET)
Private speech. Concurrency: lanes R06–R11 (leungty@myumanitoba.ca session) active this evening; remote head d54753d5 at push time; HN adds new files only. HN = next free two-letter lane after HL (HM is the other session's prefix).

## HN-M1  Native result (EXECUTED, VERIFIED): observation-support vs physical-geography connectivity, four TEMPO support sites
Inputs: pair_overlap.csv (commit 939814fb; common/union hours of the six pairs) and sensor coordinates from site_cell_mapping.csv.
Rule: d_A(s,t) = 1 − |A_s ∩ A_t|/|A_s ∪ A_t|; d_G = haversine km; Vietoris–Rips flag filtration; H0 union-find, H1 Z2 reduction.
- d_A deaths: hudson–woodville 0.053402, ogeecheeton–hudson 0.121645, ogeecheeton–tybee 0.225326 — reproduces the directive's first native result to 6 d.p.
- d_G deaths: hudson–woodville 1.983 km, ogeecheeton–woodville 3.622 km, ogeecheeton–tybee 27.402 km.
- H1 empty in both.
- Bottleneck between H0 diagrams on max-normalised scales 0.246; Kendall τ over the six pairwise distances 0.87 (p 0.017). Merge ORDER nearly agrees (second merge differs: ogeecheeton joins via hudson in d_A, via woodville in d_G); merge SCALE does not: og–ty / hu–wo = 13.8 in d_G, 4.2 in d_A.
- Consequence (directive 3): availability connectivity cannot stand in for geographic connectivity; pooling the mainland triple must rest on d_G or on d_R, never on d_A. Grade (tab:programme): descriptive; n = 4 admits no sampling qualification, no posterior claim.
Full numbers: met/HN_tensor_topology_v1/native_support_vs_geography.json.

## HN-M2  New method beside old: hh_tensor_topology_v1.py (new file; nothing existing modified)
Axes fixed before any distance: site × hour UTC × variable; mask 0 = unavailable; structural absence listed in axes.json; zeros remain zeros.
Three filtrations kept separate: d_A (support), d_G (geography), d_R = 1 − Spearman ρ on ≥ 200 common hours (response-informed ⇒ exploratory).
Stability: 168-hour block bootstrap of d_R, bottleneck to the full-sample H0 diagram, q50/q95, labelled resampling stability, distinct from posterior uncertainty.
Bayesian layer: FBCP on the per-variable standardised tensor; CP rank via shared Ga(1e-6,1e-6) ARD precisions; Student-t predictive for unavailable hours.
Assumptions, checks, actions: (i) i.i.d. Gaussian noise after standardisation — residual ACF at lags 1 and 24 on observed entries; if ACF(24) > 0.3, re-shape to site × day × hour-of-day × variable so the diurnal cycle becomes a mode. (ii) Ignorable missingness given factors — compare residuals across flag/cloud/sza classes; if they differ, add flag class as a mode or weight the likelihood. (iii) Low CP rank — inspect λ; if nothing is pruned at R = 8, raise R and report.
Self-test (native): H0 deaths = MST weights; H1(unit square) = [1, √2]; bottleneck identities; FBCP rank 3 of 8 recovered, RSE 0.050 on 40 % missing, 90 % coverage 0.906.

## HN-M3  Manuscript consequences (staged only: tex_staged/HN_topology_panel_v1.tex)
- Fig. 10 year-aggregation contradiction: the FBCP temporal factor decides admissible aggregation — flat within a year licenses annual pooling, otherwise not. Until the local run, Fig. 10's caption must call the annual bars descriptive.
- SO2 and traffic metrics: additional variable-mode slices of the same tensor; same script.
- Traffic ⇄ residential pollution foundation: d_R between sensors conditional on truck-count tertiles is the first exploratory contrast; outside validated claims until fitted inside protected folds.

## HN-M4  Local run
Column names (site, time_utc, pm25, no2, so2) to confirm against inventory_3roots.csv before running. Outputs: met/HN_tensor_topology_v1/{axes.json, persistence.json, dist_*.csv, fbcp.json, fbcp_Xhat.npy, fbcp_predvar.npy}.
Inventory: inventory/inventory_delta_HN.csv lists every new file; merge into inventory_3roots.csv on the next local inventory pass.
