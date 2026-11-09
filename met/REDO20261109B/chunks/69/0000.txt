
## METHOD_NOTES add EL -- 2026-10-18 10:59 CDT (11:59 EDT) (CEAR v1.0.29)  [private]

### 1. L1 Bayesian bootstrap, NO2 (TL run, open_data/ Drakewell copy, 27 station files; autopush commit 1a69f45)
- BB1: adjacent-week corr -0.20 pooled, -0.29 wv, -0.24 hh, -0.18 og -> 2-week blocks except og. BB2: >= 34 blocks in pooled and receptor fits.
- Pr(beta_H > 0) = 1.000 pooled and every receptor; beta_H pooled 3.07e14 [1.72e14, 4.71e14] molec cm-2 per SD of dilution-weighted heavy volume.
- Pr(beta_L > 0) 0.08 pooled (0.01-0.22 by receptor); Pr(beta_H > beta_L) >= 0.995 -> FREIGHT-LINKED-BB at all three receptors.
- Seasonal halves 14 and 22 blocks (< 30) -> TOO-THIN, no seasonal verdict (warm half adjacent corr +0.36).
- First L1 verdict that passes its own checks. Graded supported under dr:grade (p >= 0.95).

### 2. Rule before the next run (one-class robustness, the old R11 extended to the BB)
hh_l1_bb_r11.py: joint, heavy-only, light-only on met/l1_design_no2_v1.csv with the same blocks rule.
CLASS-ROBUST-BB iff Pr(beta_H > 0) >= 0.95 in joint and heavy-only; SUPPRESSION-SUSPECT iff the medians differ in sign.
Native selftest: robust fixture -> CLASS-ROBUST-BB (ratio heavy-only to joint 0.63); suppression fixture -> SUPPRESSION-SUSPECT.

### 3. TeX
- patch_v7100cp: dr:grade moved after tab:codes ('Codes used in the tables, each introduced once' = the abbreviations table; v7.100co's
  search for the word 'abbreviation' missed it). L1 panel: BB staircase + amended Status (old Status saved to tex_staged).
- programme_links L1 standing rewritten with the BB result and the pending one-class check; rerun hh_guide_build + patch_v7100ch.
- Log (attached, one version behind, per TL): 0 warnings; 2 messages: overfull vbox 3.0 pt (long-standing, cosmetic) and a NEW 106.2 pt
  overfull vbox while \output is active, on the page that sets figrose and figfield (pp. 9-10). Not traced yet: needs the current log;
  hh_tex_logpages.py maps it to the float. Directive 15 open on this item.

### 4. Data locations (TL correction, recorded)
Drakewell lives in Dropbox cear_8903\drakewell; TL copied it to open_data\ on 2026-10-18. %DW% unset in a new cmd window is passed
literally ('%DW%'), which is what the fallback message reported; the run then read open_data\ (27 files). Persist with setx DW.
Autopush stages only its snapshot, heartbeat and --paths; TeX, PDF and prelim_log go only through hh_stage (one version behind).

### 5. Directive audit
Kept 2, 3, 4, 5, 6, 7, 9, 10, 11, 14, 16, 17, 18 (main at 1a69f45; DZ, EL free), 20, 21, 22, 23, 24. Partly 1 (no new reading). 8 none.
15 open on the 106 pt box.
