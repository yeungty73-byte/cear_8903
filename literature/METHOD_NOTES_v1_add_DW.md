
## METHOD_NOTES add DW -- 2026-10-17 (CEAR v1.0.28)  [private; appended rules R7, R8]

### 1. Weekend contrast, TL run (rule DV s.2, fixed before the run)
- NO2 (TEMPO, 337-339 days): C~ = 0.62 [0.44, 0.80], 0.59 [0.43, 0.73], 0.39 [0.24, 0.52] x 10^15 molec cm-2 at wv, hh, og  =>  SUPPORTED at all three; ordered by distance 0.6, 1.04, 3.4 km. Tybee raw weekly contrast +0.11 x 10^15, removed by construction.
- PM2.5 (335-825 days): C~ = +0.07, -0.13, +0.16 ug m-3, every interval contains 0  =>  NOT-DETECTED; MDI 0.31, 0.50, 0.28.
- r_H = 0.12-0.22 at Louisville, Brampton, I-516  =>  instrument relevance A1 met by a wide margin.
- Consistent with Karner-type gradients: a steep-gradient tracer carries the weekly freight signal to 3.4 km in a column measurement; PM2.5 mass does not at the record's resolution.

### 2. Limits and the next pre-registered test
- L1 TEMPO pixel ~2 x 4.75 km at nadir; three receptors may share or neighbour pixels  =>  the distance ordering is weak evidence of a gradient.
- L2 column, not surface concentration.
- L3 cars also fall on weekends  =>  C~ is traffic-attributable, not yet freight-attributable.
- Test (two contrasts, two classes): e_d = a + b_H H_d + b_L L_d + eps with H = FHWA 8-13, L = FHWA 1-3 from the same Drakewell files. Contrasts weekday-minus-Sunday and Saturday-minus-Sunday give two equations; identified iff det [[dH1, dL1], [dH2, dL2]] != 0, i.e. Saturday's heavy:light ratio differs from the weekday's. Rule: CI95(b_H) > 0 => freight-attributable NO2 increment; else traffic-attributable only. Interval: week-block bootstrap of the 2 x 2 solve.

### 3. Figure and table assumptions (R8)
R8: each figure script writes met/fig_<name>_assumptions_v1.csv; hh_figtab_assumptions.py stacks them with seeded table rows into met/figtab_assumptions_v1.csv. A VIOLATED core row removes verdict marks and Status lines until its action is done. Seeded state: tab:did, tab:hac, tab:model, tab:sep VERIFY; tab:pool OPEN; fig:westside VIOLATED (R4 redraw pending).

### 4. Palette roles (hh_palette_v2), CIELAB analysis
NO2 2E8FB0 (L 55, hue 237) vs PM2.5 D9722E (L 59, hue 56): hue gap 180. Site triad og 3E6B3E (L 41, hue 141), wv A8305E (L 40, hue 1), hh 4796D1 (L 60, hue 261): gaps ~120; og-wv share lightness, so marker shape and position separate them. Contrast on white: 3.2-6.5 for marks; all text in ink 14141A. Old method = same hue tinted 55 % toward white (lightness step), new = full strength.

### 5. R7 (amends reading-graph settings for short documents)
For documents of <= 30 pages: --window 80 (80-word units) and --maxdf 0.6; seeded lift ranking unchanged. Cause: Karner 2010, 11 pages, gave 1 grep-eligible phrase under maxdf 0.25.

### 6. Figure QA (hh_palette_v2.audit)
Checks: text box inside page; no text-text overlap > 1 px; no data line clipped by axis limits; legend not over axes. v0.1 figures failed on off-page axis labels and clipped intervals (hh-Brampton T1 to -0.208; hh PM2.5 raw to -0.92); v0.2 sets limits from the data and reserves a legend row under constrained layout.
