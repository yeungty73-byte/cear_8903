## METHOD_NOTES add ET -- 2026-10-18 15:20 CDT (16:20 EDT) (CEAR v1.0.30, second session)  [private]
### Directive 15 -- the seven lines of the 14:54 build (TL paste)
1. microtype warning, preamble line 206: still needs the log text (hh_build.py prints only the summary line); open.
2-5. LaTeX warnings at input lines 1317, 1325, 1327, 1330, page 26, nearest label tab:metricaudit: all four lines are in the v7.100ct block
and each holds \\S\\ref{sec:grade}; no label sec:grade exists (the grading panel is dr:grade, cited as \\hyperref[dr:grade]{the grading
rule} since v7.100co). Cause: undefined reference. Fix: patch_v7100cu.py (selftest passes). The compile after it should show 3 lines.
6-7. page-level overfull on p. 53 and a warning on p. 57 with no input line: table* floats; need the log text, open.
### TL run results (paste 14:54 CDT; file of record aggaudit_metrics_stdout_v1.txt, commit e0223d2)
Full TADA file: 18 stations, 567 site-months, 72 excluded (< 15 weekdays). SO2 identical to the native run. M2 heavy counts: negative at 17
of 18 stations (8 contradicted), 051-0264 the one positive contrast (0.634, unresolved, 11 months). M3: 38 of 153 pairs INTERACTION-PRESENT.
M4: 23 of 51 site-years admissible. M6: rising at 051-0129, 051-0509, 051-0649, 051-0700, 051-1113; falling at 029-0103, 029-0189, 051-0138
and, new, 051-9216 (-0.0155 per year), 051-9828 (-0.0041), 179-0018 (-0.0060), all Pr 0.000; TOO-THIN 051-0109, 051-0264, 103-0159. M7
TOO-THIN (one month shared by all 18) -> v0.1.1 restricts M7 to stations with >= 24 admissible months (rule fixed here, run next).
tab:metricaudit row 3 is written on the 12-station native run; its '22 of 66 pairs' and 'all 12' become '38 of 153' and '17 of 18' on the
file of record -- patch_v7100cv next turn, after the v0.1.1 run, so the table and the stdout agree in one edit.
### Lane v0.2.3 decompose (TL run, 2000 draws): X2 passes at 1e-16; core NO2 0.2132 = 0.1065 + 0.1067
CUA terms (gap, between, within) supported and stable under E3 for NO2 and PM2.5; the A-D core terms unresolved for NO2 (D1 ratios 1.17-1.28,
block-group unit) and for PM2.5 the core gap and within are supported at E2 but not stable under E3 -> graded unresolved. Reading: the
five-stratum statement (72 per cent within, mostly in N) holds under reweighting and the assumed exposure error; the core-only statements
do not, and the TeX must phrase them as unresolved. dr:redline's Status to be checked for that wording next turn (hh_caption_dump output
tex_staged/captions_worst10_v1.md is in the repo for the caption pass).
### M5b implemented (patch_metrics_v011.py): share_ge_mdl > 3 x site median for >= 3 consecutive months -> BASELINE-SHIFT-M5b.
Expected on 1002: 2024-10 to 2025-02 (share 0.53-0.87 against a median near 0.09). Rule fixed before the run; the run is TL's.
