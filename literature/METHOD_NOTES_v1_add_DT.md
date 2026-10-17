
## METHOD_NOTES add DT (2026-10-17, CEAR v1.0.27) — fig:femrecon redrawn as a judgement; the two compile errors; a duplication I must disclose

### 1. Disclosure (directive 4, "review all directories before you code")
The attached TeX shows that tools/hh_dispersion.py (v0.1–v0.2, chats v1.0.14–16) already implements the RLINE line-source kernel on the Venkatram 2013 spreads, with the AERMOD v23132 refit (a = 0.7, b_s = 1.5, b_u = 1.0, c = 1.4, d_s = 1.5, d_u = 2.5; EPA RLINE TSD 2023, Owen et al. 2025), a Golder class→L bridge, meander weighting, AERSURFACE roughness by sector, and the nine SAGIS polygons as receptors; tab:refit already compares original and refit coefficients; the bridge panel already states Calder's limit is reproduced within 1 %. My hh_linesource_weight.py (v0.1–v0.2.1) rebuilt part of that from the 2006 paper without reading tools/. What is not duplicated: the exact finite-line integral as an independent check of the HV and Calder–Esplin forms, the explicit per-segment geometry on the OSM route lines, and the dose test (hh_traffic_dose_test.py). Reconciliation, pre-registered: next turn fetches tools/hh_dispersion.py, runs both kernels on the same hour and receptor set, and reports the ratio; the TeX then carries one kernel (the existing one, extended by the exact-integral check), and the `--sigma vs2013` switch of DS §3 is withdrawn as redundant with the refit already in tab:refit. The DI(i) finding (Briggs vs VS2013 ×1.5–1.9) stands as a fact about Briggs, which the existing kernel never used.

### 2. The two errors (prelim_log l.920)
"Argument of \@ydblarg has an extra }" in the tab:coincidetest caption: \Dref (hyperlink) is fragile inside \caption. patch_v7100cb makes \Dax/\Dref \DeclareRobustCommand, the shape \eqnref already has; v7.64 fixed the same class of error for \href.

### 3. fig:femrecon v0.1 (hh_fig_femrecon.py; verdicts in met/hh_femrecon_verdicts_v1.csv)
| receptor | H_cal (interval meets FEM band [−0.97, 0.68]) | H_sign (same sign, both off zero under ξ = 0 and a_ty) |
|---|---|---|
| T640 | pass | supported (−1.85 → −1.19) |
| og | pass | supported (−1.13 → −0.65) |
| wv | pass, at the edge (−1.33 [−1.82, −0.87]) | unresolved (ξ = a_ty covers zero) |
| hh | pass | unresolved |
The eye applies the bars: a marker inside the band, a solid pair. The caption's \judgement states H, bar, observed, Object, Diagnostic, Status, in the house order (fig:dlm, fig:neutralslice). Status unchanged: corrected basis admissible at all four; δ_s robust to ξ at og and the T640; S4 stays withdrawn because the placebo grid withholds the date. The "pivotal rerun" partner marker (adjusted basis) is a slot in the script, filled when that basis exists for δ_s.

### 4. Why findstr
The connector returns up to about 1 MB of a file, so the 480 KB TeX is fetchable, but holding it in my working context displaces everything else in a long chat; targeted findstr lines (or an attached copy, which I can search by query as I did this turn) are the economical route. With the TeX and log attached I located the error and the caption myself.
