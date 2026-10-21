## METHOD_NOTES GS -- 2026-10-21 (CEAR v1.0.33, turn 22) -- F10f into fig:so2cp, the calm-hour stratum, the two decay constants for the SIGNPOST panel, D20 status

TeX. patch_so2cp_f10f v0.1 composes the fig:so2cp caption sentence from the three CSVs of the turn-21 run (hour-in-day 0.67 and 0.64; year 0.16
log and 0.10 identity; month 0.26 and 0.24; SUPPORTED years 2019, 2021, 2023, 2024 against 2017) with a guard and --replace; fixture passed on a
CRLF stub with the real numbers. With the fig:westside caption (turn 21) and the p.33 Staircase 4 line, F10 now stands in three places of the TeX.
Rule S3 (calm-hour stratum, from Hu Q2). Hours with u < 1 m per s at KSAV are not assigned a sector; they form their own stratum in every sector
contrast (fig:rose, the port-sector increment, Model C), reported beside the sector results; the share of calm hours per receptor-season is printed.
Check: the sector verdicts must not move when calm hours are removed; if they do, the sector result was carried by calm hours and is withdrawn.
Rule S4 (two decay constants, from Hu Q4 and Karner GO). The SIGNPOST panel for the traffic -> residence link carries C(x) = B + (P - B) exp(-b x)
with b_day = 0.0098 per m (e-fold 102 m) and b_night = 0.0018 per m (e-fold 556 m), both literature priors, not estimates from our receptors; the
receptor-to-corridor distances d(r) from Kait's perimeters enter this form, and the stable-night indicator S selects b. This replaces the P1/P3
prose of GO with one formula and two constants.
D20 status after the turn-21 compile: the tcolorbox overfull at line 1316 is gone; what remains is 'Overfull vbox (3.0047pt too high) while
output active' with no line -- a page-break vbox, not a box; to be located by \showboxdepth or by compiling with \tracingpages after the next
caption change; justified as cosmetic until located. Microtype footnote notice unchanged, justified.
Hygiene: tex_hygiene_t21 to be read next turn (file pushed by you). Queued: Z6 paragraph splitter for pdf2txt output; v0.3 of hh_scale_var_decomp
(adjacent-block rho; censored MDL for 0021); C2 stands.
