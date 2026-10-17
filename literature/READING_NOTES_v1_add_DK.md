
## READING_NOTES add DK -- 2026-10-17 (CEAR v1.0.28)

**Object.** Foundation item (outstanding): traffic pattern -> residential pollution. Which tracer can carry a road signal to receptors at x_r = 0.6 km (wv), 1.04 km (hh), 3.4 km (og)?

**Source checked this turn (web).** UAV profiles beside elevated highways (Sustainability 12:1204, 2020): particle number spreads to ~100 m then declines; black carbon decays rapidly beyond ~50 m; PM mass varies far less with distance than PN or BC.

**Formal consequence.**
- (K1) Let l_k := e-folding distance of the road increment of tracer k. Delta c_k(x) = Delta c_k(0) exp(-x / l_k).
- (K2) l_BC, l_PN = O(10^2 m)  AND  x_r >= 600 m  =>  x_r / l_k >= 6  =>  Delta c_k(x_r) <= e^-6 Delta c_k(0) ~ 0.25 % (to be replaced by Karner 2010 values, Q-DK1).
- (K3) PM2.5 mass: road increment small relative to the regional term (Tab. covfit: l_s ~ 100 km)  =>  signal-to-noise at x_r is the binding quantity, not the sign of a slope.
- (K4) Hence the foundation Status "refuted" is admissible only if the test had power; otherwise the admissible form is "not detectable with PM2.5 at these distances". Rule: METHOD_NOTES DU s.5 (minimum detectable increment), set before any run.

**Pre-registered questions (grep seeds from hh_corpus_keyphrase.py, not chosen a priori).**
- Q-DK1 Karner, Eisinger & Niemeier 2010 (literature/2010 Near-roadway air quality...): distance to background by pollutant class; PM2.5 mass gradient present or absent.
- Q-DK2 HEI SR23 2022 (literature/...Special Report 23).txt): which TRAP surrogate (proximity, NO2, EC/BC, UFP) the panel rates with highest confidence for exposure contrast.
- Q-DK3 Zhu et al. 2002 (literature/2002 Study of ultrafine particles near a major highway with heavy-duty diesel traffic): UFP decay distance downwind of a diesel-heavy freeway; the I-516 analogue.
- Q-DK4 Hu et al. 2009 / 2013: pre-sunrise wide-area footprint (km-scale) -- the only regime in which l_k reaches x_r for hh and og.

**Compliance.** hh_reading_graph.py was not executed natively this turn: the text_lit .txt layers sit on TL's machine and several return as binary through the connector. The run block executes it with seeds from the key-phrase tool.
