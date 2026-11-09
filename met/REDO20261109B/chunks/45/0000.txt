
## METHOD_NOTES add DN (2026-10-16, CEAR v1.0.27) — hourly dilution weights computed; weighted D2 rerun implemented; what the weight run already shows

### 1. Weight run (linesource_weight_stdout_v1.txt; 17,218 hours; 1,569 unique wind cells; routes 510129 I-516 (47 segments) and 510107 Brampton (39))
| receptor–station | arrived share | mean w (s m⁻², per unit line emission) | HV/exact | LE/exact |
|---|---|---|---|---|
| wv–510129 | 1.000 | 2.9e-3 | 1.004 | 1.015 |
| wv–510107 | 0.958 | 4e-4 | 1.022 | 1.013 |
| hh–510129 | 1.000 | 5e-4 | 1.012 | 1.071 |
| hh–510107 | 0.973 | 2e-4 | 1.043 | 1.004 |
| og–510129 | 0.958 | 1e-4 | 1.007 | 1.020 |
| og–510107 | 1.000 | 1e-4 | 1.013 | 1.060 |
| ws–510129 / 510107 | 1.000 | 3e-4 / 2e-4 | 1.053 / 1.011 | 1.113 / 1.017 |
Readings. (a) The arrival flag is no longer informative: with 39–47 segments of varying orientation some segment always has the wind within 89° of its receptor-pointing normal; the information is in w itself, so the D2 rerun splits hours by w terciles rather than by a flag. (b) wv–I-516 carries a mean weight 6–30 times the others, consistent with its 600 m distance (CV); og's weights are an order of magnitude lower, consistent with 3.4–8.5 km. (c) HV sits within 0.4–5 % of the exact integral and LE 0.4–11 % high — the paper's ordering, on our geometry. (d) Louisville Rd 510649 has no route line; hh_traffic_dose_test.py gives it a 200 m stand-in segment at the station point (N–S, with E–W as sensitivity), legitimate at ≥ 1 km where a short segment is a point source.

### 2. hh_traffic_dose_test.py v0.1 (selftest: DOSE / TIMING-ONLY / NONE recovered on synthetic data)
Xdose_{s,t} = Σ_r H_r(t) w_{s,r}(t), anomalised by month×hour. T1 β(excess ~ z(Xdose)) with Pr(β>0); T2 β_H(upper-tercile w) − β_H(lower-tercile w); T3 lag-0 minus lead-3. 3-day calendar blocks, paired. The cone verdict (k = 3) prints beside each cell.

### 3. Rule (unchanged from DM §3, restated for the run)
DOSE at a port-free cell (wv–510649, hh–510649) ⇔ T1 excludes zero ∧ T2 excludes zero → foundation Status: refuted → established as a dose at that cell. TIMING-ONLY ⇔ T1 only. NONE otherwise → refutation stands with the stronger test on record. og cells are reported for contrast only (port bearing, CV). Convective hours are not split out in v0.1; that sensitivity follows DG's reading.

### 4. Assumption obligations met this turn
Steady wind: the weight uses the hour's KSAV-aligned direction and speed (drct, ws_ms). Class: pg_class → Briggs urban class. Removal: none applied (< 6 %). Range: segments ≤ 250 m, exact integral. Open: depressed-roadway σ_z near I-516 (DF plan a), Monin–Obukhov σ_z (DF plan b).

### 5. Directive audit
1 reading: DF from the graph output (page plan pre-registered); 2 method upgrade: dose test implemented; 3 assumptions: §4; 4 native analytics: selftest here, hourly run on Tim's machine; 5 TeX: result panel line written after the run, under §3; 7 banned tokens: none introduced; 9 contrast: cone verdict beside dose verdict; 10 rule set; 11 pushed natively.
