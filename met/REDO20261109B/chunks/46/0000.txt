
## METHOD_NOTES add DO (2026-10-16, CEAR v1.0.27) — weighted D2 result read under DM §3; wind-speed confound of the dose; adjusted rerun pre-registered

### 1. Result (traffic_dose_stdout_v1.txt; 17,218 h; 3-day blocks; B = 300)
| cell | T1 dose β [95 %] | T2 high-w − low-w | T3 lag0 − lead3 | dose verdict | cone k=3 |
|---|---|---|---|---|---|
| wv–Louisville | −0.051 [−0.094, −0.001] | +0.342 [0.129, 0.573] | −0.014 | NONE | NONE |
| hh–Louisville | 0.024 [−0.063, 0.123] | −0.096 [−0.752, 0.454] | 0.032 | NONE | NONE |
| wv–I-516 | 0.160 [0.034, 0.271] | 0.001 [−0.225, 0.210] | 0.072 [0.006, 0.136] | TIMING-ONLY | NONE |
| wv–Brampton | 0.107 [0.021, 0.187] | −0.042 | 0.084 [0.015, 0.151] | TIMING-ONLY | NONE |
| og–I-516 / og–Brampton | 0.136 / 0.104, both > 0 | 0.051 / 0.033 | 0.056 / 0.032 | TIMING-ONLY | TIMING-ONLY |
| og–Louisville | 0.047 [−0.009, 0.115] | −0.061 | 0.024 | NONE | TIMING-ONLY |
| hh–I-516 / hh–Brampton | 0.083 / 0.007 | −0.309 / 0.021 | — | NONE | NONE |
Stand-in 510649 segment: mean w NS vs EW differs by ×1.03–1.78 (wv ×1.78 the largest, 1.5 km); the verdict does not depend on it because T1 fails at both orientations' scale.

### 2. Reading under the rule (DM §3, fixed before the run)
Both port-free cells NONE → the refutation of the foundation stands, now against the stronger test. Contrast with the cone (directive 9): the dose weight lifts wv from NONE to TIMING-ONLY at the two routed stations (T1 excludes zero, T3 excludes zero, T2 does not), consistent with wv being the receptor nearest a truck route (600 m) and with a shared rhythm rather than a plume.

### 3. Assumption check that the run itself raised (directive 3)
w ∝ 1/U (Oath 1), so X̃ carries the hour's wind speed; local PM₂.₅ also rises in light wind. T1 is therefore confounded by U, and the one cell with T2 > 0 (wv–Louisville) shows the pattern a confound produces: high-w hours = light-wind hours, where traffic and PM co-move, while the dose anomaly itself is negatively related to excess. The dose test must partial out U and class before T1 can be a dose slope.

### 4. Pre-registered adjusted rerun (hh_traffic_dose_test v0.2, next turn)
T1′: regress excess and X̃ each on log U, class dummies and month×hour (the latter already removed), then β of the residuals, 3-day blocks. T2′: same contrast within U terciles (so high-w vs low-w is compared at like wind speed), pooled by inverse variance. Rule: DOSE ⇔ T1′ > 0 ∧ T2′ > 0 at a port-free cell; TIMING-ONLY ⇔ T1′ only; NONE otherwise. If wv–Louisville's T2′ survives with T1′ > 0, the foundation becomes "established as a dose at wv–Louisville" and the Status line is rewritten once; if T2′ collapses, the confound explanation stands and is written in.

### 5. Figure
fig_dose_cone (hh_fig_dose_cone.py v0.1): (a) T1 per cell with verdict; (b) direction contrast, dose (navy) beside cone (amber) — a complementary pair per directive 8; hh grey. VQA clean natively. Back-link to §7.5.

### 6. Housekeeping
`set B=...&...` fails in cmd because of the ampersand in the filename; use `set "B=..."` with the quotes around the whole assignment (run block). The two Schulte excerpts did not get written for that reason; retried this turn.
