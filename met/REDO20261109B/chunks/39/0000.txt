
## DG -- Model-assumption verification, state on 2026-10-16 (met/assumption_register_v3.csv)  [chat v1.0.25]
Verified or remedied (13): site model; daily DLM; anomaly screen; network shift (normality partial); cone test (k = 1, 3, 5); transport test on route lines; DBMA under prior sensitivity; SO2 kernel regression and dating; storm-fog test; C12; PurpleAir error via T640; TEMPO (declared descriptive); parallel trends bounded (contrast recorded, M* = 0.24 and 0).
Open (5), in order of consequence:
1. Cross-site pooling (eq:11): site errors share days; pooled se understated by sqrt(1 + 2 rho). Remedy A3, joint day-block bootstrap and GLS. This touches the reader guide's `one number'.
2. One-day bootstrap blocks in the neutral slice and class increments: shorter than the 48-61 h dependence. Remedy: 3-day blocks (the coincidence test showed verdicts robust to k; the slice exclusions must be rechecked).
3. Bootstrap intervals worded as posteriors where no likelihood is written.
4. DBMA to the Raftery 2010 standard: floor c, reference prior Var(y), predictive residual check.
5. SBC on the pooling grid (formality); hh neutral slice open on 984 h (data, not method).
Closed this turn: wv neutral-slice `dose shape' assigned to timing on the route-line transport test (v7.100bo); og placed outside the physical range of every counted route (foundation line 23).
