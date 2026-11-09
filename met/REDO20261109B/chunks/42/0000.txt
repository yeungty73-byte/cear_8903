
## METHOD_NOTES add DK (2026-10-16, CEAR v1.0.27) — standardised intervals read under DJ §2; og indicator withdrawn

### 1. Result (aggaudit_A_std_stdout_v1.txt, B = 400, calendar blocks k = 1, 3, 5)
| site | Δ* (3-day) | β* (3-day) | verdict | DJ §2 consequence |
|---|---|---|---|---|
| og | 0.14 [−0.43, 0.59] | 0.02 [−0.24, 0.33] | neither | indicator label withdrawn; counted-road layer at og rests on port-bearing geometry alone (CV) |
| wv | 0.34 [−0.30, 0.78] | 0.51 [0.20, 0.82] | dose-shaped | stands; read with tab:coincidetest as a shared daily rhythm |
| hh | 0.44 [−0.40, 1.32] | 0.14 [−0.70, 0.89] | neither | unchanged (984 h) |
No verdict changes across k = 1, 3, 5. Raw 3-day for contrast: Δ_og 0.59 [0.04, 1.11]; β_wv 0.51 [0.20, 0.84].

### 2. Correction to v7.100bq
The Staircase and caption sentence "β_wv falls from 0.50 to 0.23" came from a least-squares fit through nine standardised decile means. The estimand the figure and the rule use is the hourly within-exposed slope; standardised by month-weighted WLS it is 0.507, unchanged. patch_v7100br replaces the sentence and says why. Lesson recorded: a slope through decile means is not the slope of the hours; do not quote one for the other.

### 3. Formal statement now in the Status line
Let Δ*, β* be the standardised contrasts with 3-day block intervals I(·). Rule R: indicator ⇔ 0 ∉ I(Δ*) ∧ 0 ∈ I(β*); dose-shaped ⇔ 0 ∉ I(β*); neither otherwise. og: 0 ∈ I(Δ*) ∧ 0 ∈ I(β*) ⇒ neither. wv: 0 ∉ I(β*) ⇒ dose-shaped. hh: both contain 0 ⇒ neither.

### 4. Figure
hh_fig_neutral_slice.py v0.4: panel (b) now draws the standardised intervals bold with the v0.3 raw intervals as thin whiskers above; VQA clean natively (0 flags). Panel (a) unchanged from v0.3.

### 5. Open from this turn
- Overleaf: one "too wide", one "too high" after v7.100bq; lines not yet in hand (see run block: hh_tex_logpages.py).
- Reading: text_lit/repo/2006 Approximating dispersion from a finite line source.txt is returned as binary by the connector (encoding); the excerpt command in the run block writes a UTF-8 copy of the Calder/Esplin/Luhar passages so READING_NOTES DE can be written from the text next turn. hh_reading_graph.py not run this turn.
- Westside figure hollow-marking (Q7) waits on the drawing script's name.
- Calder-weighted dose (Q8) waits on the reading.
