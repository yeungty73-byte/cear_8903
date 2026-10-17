
## METHOD_NOTES add DS (2026-10-17, CEAR v1.0.27) — fig:femrecon as a visual judgement; sigma switch pre-registered; house reference mechanism identified; weight v0.2.1 run

### 1. The house mechanism for axiom families (from the C5 grep)
Definitions: `\hypertarget{chk:C5}{}\cbadge{C5}\quad\chk{...}` (checks), `\hypertarget{rem:R5}{...}\mremref{R5}` (remedies), `\hypertarget{stmt:S9}{}\slabel{S9}` (statements); references: `\chkref{C5}`, `\arefmark{A2}`, `\stmtref{S9}`, `\mchkref{C5}` (math mode), `\secref{label}{title}`. So the D family should be `\hypertarget{ax:D1}{}\dbadge{D1}` at the Oath lines and `\dref{D1}` elsewhere, with `\dbadge`/`\dref` defined beside `\cbadge`/`\chkref`. The v7.100bz macros (\Dax/\Dref) work but are off-pattern; patch_v7100cb (next turn, once the `\cbadge`/`\chkref` definitions are pasted) renames them and reuses the definitions' typography. 2 compile errors remain after bz+ca — their log lines are requested in the run block.

### 2. fig:femrecon (Fig. 6) — what the figure must let a reader judge
Hypothesis pair the figure carries, written here before the redraw:
- H_cal (calibration validity, assumption A-cal of §8.4.1): a PurpleAir receptor's post26 − ctrl25 window-mean excess over Tybee lies within the interval of the same quantity at the L&A T640 FEM monitor. Bar: receptor interval overlaps the FEM interval (day-block bootstrap 95 %). Pass → the corrected basis is admissible for that receptor; fail → the receptor's δ_s is read on the raw basis only.
- H_sign (regional-term robustness, \stmtref{S4}): sign(δ_s) is the same under ξ = 0 and ξ = a_ty and both intervals exclude zero. Bar: both exclude zero with one sign → supported; one covers zero → unresolved (as in \tabref{tab:adm}); opposite signs → refuted.
Visual that answers both without reading numbers: one row per receptor (T640 at top as the reference); the FEM interval drawn as a vertical band across the whole panel so each receptor's marker is seen inside or outside it (H_cal); the two ξ estimates drawn as a connected pair (slope mark) whose colour is the verdict (bbnavy supported, grey unresolved, bbcrimson refuted) and whose fill is solid when both exclude zero (H_sign); the zero line; and `\judgement{...}` under the figure stating the two bars and the rows that pass, in the same macro every other figure uses. Panel (b) of the current figure is absorbed into the slope mark; nothing is displayed that no bar reads.
Pivotal rerun shown on the same figure: the hollow marker for the adjusted (log U, class) basis once it exists, so "which rerun decides" is a visible pair, not a caption sentence.

### 3. Pre-registered: `--sigma vs2013` for hh_linesource_weight (DJ)
Briggs vs VS2013 differ by ×1.5–1.9 at our distances, so both run and the dose test is read on both; the pre-registered reading is unchanged (DO §4) and the two verdict tables are printed beside each other. Inputs: hourly u*, L from hh_aermet_lite.py (to be stored as met/ksav_ustar_L_hourly_v1.csv), σ_v from v0.2.1, U at plume height by the paper's iteration (Eqs. 21–22).

### 4. Weight v0.2.1 run (linesource_weight_stdout_v3.txt)
σ_θ joined for 9,737 of 20,472 hours (n_valid ≥ 30); 5,748 unique wind cells; meander share 6.3–9.3 % (was 5.9–8.4 % with the floor); pair means within 1 % of v0.2 → by DR §4 the v0.2 conclusions stand; no rerun of the dose test on these weights.

### 5. Housekeeping
`met/tex_banlist_v1.csv` is an audit output (token, cls, line, sentence), not the ban list itself; the ban list lives in hh_tex_banlist_audit.py — `survive` goes there next turn. One `surviv` remains outside comments after patch_v7100ca; its line is requested.

### 6. Directive audit
1 reading: DJ from text; 2 method: sigma switch pre-registered with inputs named; 3 assumptions: Briggs-vs-VS2013 as a stated choice to be tested; 4 native: σ_z comparison table computed here; 5/8: fig:femrecon redesign specified with hypotheses and bars; 7: survive cleared (one straggler); 9: both sigmas side by side; 10: §2–3; 11: pushed.
