
## METHOD_NOTES add DQ (2026-10-16, CEAR v1.0.27) — adjusted weighted-D2 read under DO §4; weight v0.2 run; D-line colour; git discipline after the Overleaf overwrite

### 1. Weight v0.2 run (linesource_weight_stdout_v2.txt): no σ_θ column in hh_hourly_v2.csv → σ_v floor 0.5 m s⁻¹ (assumption on record). Meander share of total weight 6–8 % at every pair; w_total within 1 % of w_exact; HV/exact 0.93–1.00 (lower than v0.1.1 because the RLINE blend above 75° lowers HV where the exact integral is small). The ratio pattern across pairs is unchanged (wv–I-516 2.9e-3, others 0.6–5e-4).

### 2. Adjusted run (traffic_dose_stdout_v2.txt), read under DO §4
| cell | T1′ | T2′ (within-U terciles) | T2 unadjusted | verdict′ | verdict (v0.1) |
|---|---|---|---|---|---|
| wv–Louisville | −0.051 [−0.092, −0.004] | 0.071 [−0.182, 0.317] | 0.342 [0.129, 0.573] | NONE | NONE |
| hh–Louisville | 0.031 [−0.061, 0.123] | 0.390 [−0.141, 0.824] | 0.255 [−0.023, 0.532] | NONE | NONE |
| wv–Brampton | 0.058 [−0.022, 0.134] | −0.078 | 0.047 | NONE | TIMING-ONLY |
| wv–I-516 | 0.110 [0.001, 0.224] | −0.087 | 0.013 | TIMING-ONLY | TIMING-ONLY |
| og–Brampton / og–I-516 | 0.081 / 0.100, > 0 | −0.102 / −0.057 | | TIMING-ONLY | TIMING-ONLY |
| hh–I-516 | 0.070 [−0.055, 0.202] | −0.380 [−0.634, −0.121] | −0.244 | NONE | NONE |
Reading. (a) Both port-free cells NONE → refutation stands (third test: cone, dose, adjusted dose). (b) The only contrast that excluded zero (wv–Louisville, +0.34) collapses to +0.07 once hours are compared at like wind speed: the confound signature predicted in DO §3, now observed. (c) wv–Brampton's timing-only was wind speed; wv–I-516's survives at the edge (lower bound 0.001). (d) hh–I-516's negative contrast (traffic slope *lower* in high-dilution-weight hours) is the opposite of a plume and consistent with hh's 984-h record being dominated by something other than I-516. (e) The three RuntimeWarnings come from U-tercile cells with no high-w or low-w hours; they are dropped by the inverse-variance pool and do not affect the verdicts.

### 3. TeX (patch_v7100bv): panel Status rewritten once with raw and adjusted side by side; Oath 1 split into Oath 1 and Oath 1′ to clear the 16.3 pt overfull hbox at L961 (the long inline formula could not break).

### 4. D-line colour (directive 8; Tim's request)
Candidates from bureaucratic-compliance-palettes-2.md scored natively on three rules: WCAG contrast on white ≥ 4.5 at 7.5 pt; hue distance from every palette hue in use (A navy 2B3F7A, C rust 9C3B1E, R sage 4A6B3A, M orchid 93286B, teal, amber) as large as possible; lightness not within 0.05 of the nearest hue's. Winner: Palette 16/17 Tipi Tales purple **7A5A8C** (`ttpurple` in Tim's LaTeX block): contrast 5.72 on white, hue 278°, 44° from its nearest neighbour (orchid, 324°), lightness 0.45. Runners-up and why not: P19 sky 2E8FB0 (23° from teal, contrast 3.7 — rules and fills only); P14 plum 5E3A5A (16° from orchid); P5 steel 2A5FB0 (9° from navy). Caveat recorded: ttpurple and orchid have near-equal luminance (contrast 1.06), so D and M marks are separated by hue and marker shape, never by lightness alone; fills use the usual lightness steps. Declaration: `\definecolor{dline}{HTML}{7A5A8C}` next to the existing palette block.

### 5. Calder (1973)
Not in literature/, books/, text_lit/, or the Meteorological physics folder; it reaches us only as cited by Venkatram & Horst (2006, Eq. 7) and Schulte & Venkatram (2018, Eq. 4.6). The bibitem stands but the TeX should mark it "as cited in"; wish-list item 2 of DJ remains open (Atmos. Environ. 7(9), 863–868).

### 6. Git discipline (the Overleaf overwrite of 10/16 22:5x)
Cause: a TeX downloaded from Overleaf, edited there before patch_v7100bt had been uploaded, replaced the local file; the panel vanished and two patches reported their anchors missing. Rule: Overleaf is a compiler, not a source of truth; main is. Before any manual TeX edit: `git pull --rebase origin main`, then edit the local file, then upload *that* file to Overleaf, compile, and push through hh_stage.py. The cheat-sheet is in the chat reply and in SETUP_WINDOWS.md next turn.
