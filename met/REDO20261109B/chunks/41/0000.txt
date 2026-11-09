
## METHOD_NOTES add DJ (2026-10-16, CEAR v1.0.27) — repaired aggregation audit written in; standardised intervals pre-registered; westside pull

(DI is reserved: a local file READING_AND_METHOD_NOTES_DI.md was copied to literature\ on 10/16 but never committed; this entry does not reuse its letter.)

### 1. What the v2 audit outputs decided
- Part A composition: χ²(decile×month) = 409 (og), 310 (hh), 569 (wv), p ≈ 0. Max |standardised − raw| decile mean = 0.42 / 0.54 / 0.36 µg m⁻³, all beyond the 0.15 tolerance set in DH → **fig:neutralslice is redrawn standardised** (hh_fig_neutral_slice.py v0.3; VQA clean, 0 flags, run natively this turn).
- Recomputed on standardised decile means: Δ_og 0.59 → 0.18; β_wv 0.50 → 0.23; Δ_hh 0.81 → 0.85; β_og 0.03 → 0.19; β_hh 0.11 → 0.01 (met/hh_neutral_slice_v03_summary_v1.csv). Reading: roughly two thirds of og's "indicator" step and half of wv's slope were month composition. The verdict labels under 3-day blocks (og indicator, wv dose-shaped, hh neither) are therefore labels on the raw contrast and are marked provisional in both the Status line and the caption.
- Part A blocks: 1→3→5-day blocks barely move the intervals (Δ_og lower bound 0.078 → 0.040 → 0.095; β_wv 0.245 → 0.200 → 0.167). Rule 1 now holds for this figure.
- Part B: of 14 site-years ≥ 50 days, 1002 2017 (1 quarter, 54 d) and 2023 (3 quarters, 200 d) are quarter-incomplete; 2018–2022 balanced means move by ≤ 0.083. The daily file holds no 0017/0091 rows beyond 4–5 days in 2011–12 and no 1002 rows after 2023, yet fig:westside draws 0017 1999–2012, 0091 1999–2019 and 1002 2017–2026 (met/aqs_westside_annual_1999_2026_v1.csv). Those years are **unassessed, not passed**. Also noted: the figure's 1002 2021 (10.159) and 2023 (9.507) differ from the daily-file means (10.08/10.30 and 10.12), so the figure's annual series came from a different pull; the westside pull (hh_aqs_daily_westside_pull.py) resolves both.

### 2. Pre-registered reading of the standardised intervals (hh_aggregation_audit.py v0.1.3 --standardised, 3-day blocks)
- og: if CI(Δ_std) excludes 0 → indicator stands at reduced size (~0.18); if it covers 0 → og's indicator label is withdrawn and the counted-road exposure layer at og rests on the port-bearing geometry alone (CV: all three og stations sit at 352–14°).
- wv: if CI(β_std) excludes 0 → dose-shaped on the standardised contrast, still to be read as a shared daily rhythm per tab:coincidetest; if it covers 0 → wv's slope was composition and the "dose-shaped" label is withdrawn.
- hh: untouched (984 h); any verdict other than neither is treated as a data artefact until the hh record lengthens.
- Either way the Status line is rewritten once, with raw and standardised side by side (contrast rule).

### 3. Foundation Status line
correct_evidence_v1.py (10/16) replaced the pre-registered verdict "Refuted at the counted stations" with "a transport-specific association has not been established". The pre-registration (CZ) governs: both port-free cells returned NONE at k = 1, 3, 5 and on route lines. patch_v7100bq restores the verdict and keeps the valid caveat that an interval covering zero is not equivalence. Dialectic question for Tim (Q6 below) if you disagree.

### 4. Edits in patch_v7100bq.py (8 anchors, selftest 0 skipped, idempotent)
Staircase restated on v2 outputs; neutral-slice Status (v0.3); foundation Status; tab:aggaudit rows neutralslice (R1 yes (3-day); R3 fails) and westside (R3 partial); fig:neutralslice caption SEASONAL AUDIT (v0.3) note replaces the v1 note; fig:westside caption QUARTER AUDIT note before its \tabback; changelog. If the fig:westside caption and \label sit on different lines the patch prints SKIP for that item and nothing else changes.

### 5. Assumption register deltas (for v4)
- neutral_slice: Rule 1 → verified (3-day blocks); Rule 3 → fails, standardised redraw done, standardised interval owed.
- westside_annual: 1002 2017/2023 flagged; 0017/0091/1002-post-2023 → unassessed pending pull.
- foundation: status restored to pre-registered refutation; equivalence caveat recorded.

### 6. Dialectic questions
Q6. Do you accept restoring the pre-registered foundation verdict with the caveat, or do you want the weaker "not established" wording kept and CZ amended (which the amendment rule allows only by a new, higher-numbered entry)?
Q7. For the westside figure, once the pull returns: drop quarter-incomplete years, hollow-mark them, or keep them with the balanced mean overplotted?
Q8. The Calder-weighted dose (READING_NOTES DD) changes the exposure definition. Should the DBMA exposure comparison (hh_dbma_exposure.py) gain it as a fifth candidate before or after the standardised intervals run?

### 7. Wish list (APA, from memory — check on retrieval)
1. Venkatram, A., & Horst, T. W. (2006). Approximating dispersion from a finite line source. *Atmospheric Environment, 40*(13), 2401–2408. [in repo; grep next turn]
2. Calder, K. L. (1973). On estimating air pollution concentrations from a highway in an oblique wind. *Atmospheric Environment, 7*(9), 863–868.
3. Luhar, A. K., & Patil, R. S. (1989). A general finite line source model for vehicular pollution prediction. *Atmospheric Environment, 23*(3), 555–562.
4. Esplin, G. J. (1995). Approximate explicit solution to the general line source problem. *Atmospheric Environment, 29*(12), 1459–1463.
5. Hall, P., Horowitz, J. L., & Jing, B.-Y. (1995). On blocking rules for the bootstrap with dependent data. *Biometrika, 82*(3), 561–574. [still owed from DB]
