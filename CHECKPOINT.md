# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 23:0x CDT (00:0x ET 10-11), chat v1.0.13, v6. Read this first in a new chat; it is the state, not the history.

## Finding of record (v6): the sector x post interaction does not date the change to tau
hh_placebo_tau.py re-runs hh_model.py's fit_site() on data BEFORE 2026-07-15 with fake opening dates. Fake tau 2025-11-01: T640 1002 -1.15 +- 0.43,
og -0.70 +- 0.30 (both CIs exclude 0), the size and sign of the true-tau estimates (-1.19 +- 0.55; -0.80 +- 0.30). Fake 2025-09-01: og -0.72 +- 0.37.
Fake 2025-07-15 / 2026-01-15 / 2026-04-01: near zero or positive. Mechanism: with a 13-month pre-period a late-2025 fake tau is identified inside the
calendar-month effects from Jun-Jul 2026 vs Jun-Jul 2025 -- the port-sector excess was already lower in early summer 2026. Together with the
met-equivalence result (ctrl25 the outlier year) the measured quantity is a 2026-vs-2025 port-sector difference, not an effect at the opening.
TeX consequence (v7.73 as attached tonight, 279,902 chars): S4 interim support withdrawn; S3 stays open; the FEM row corroborates the 2026-vs-2025
difference and nothing more; fig_femrecon shows the fake-tau estimates as open markers; placebo line in the FEM panel and tab:localstatus3.
What would date the change: GPA gate counts / NPMRDS truck speeds by month (S4 proper); hh_model with year-month gamma on a two-year pre-period
(needs PurpleAir 2024 -- purpleair_pull.py reaches back); the Mercer/L&A FRM record as a 2017-19 control for the summer port-sector contrast.

## TeX lineage
v7.72 (TL's file) -> v7.73 = v7.72 + build_v773_edits.json (9 line-block edits; byte-reproducible; final tonight = 279,902 chars). Author-facing text
is in % comments (caption convention; figure build note); \figfile fallback prints only "<name>.pdf missing". Figures expected: fig_map, fig_rose,
fig_field, fig_dlm, fig_ladder, fig_gaq_resolution, fig_mdm_510649_bf, fig_sigma_theta, fig_met_equivalence, fig_femrecon, fig_westside_frm.
hh_figures_v2.py v2.1 (attached; never pushed before tonight) builds the last five; femrecon regenerated with the placebo markers.

## Commits 10-10 (all on main)
... 1ff074f · 12e0379 (TL) · 17fbc47 build_v773.py + CHECKPOINT v5 · 456ba94 PAPER_PLAN_v2 · [this] hh_placebo_tau.py + table + CHECKPOINT v6.
TL commits: hh_preliminary_analysis.tex v7.73, build_v773_edits.json, hh_figures_v2.py, fig/ (femrecon, westside_frm, met_equivalence).

## TL to do
1. git pull; copy attached TeX, JSON, hh_figures_v2.py, figs; compile twice; commit; paste any warnings.
2. hh_grab_met_inputs.py reduce / igra2; hh_tada_extract_summary.py; commit outputs.
3. purpleair_pull.py back to 2024-06 for a two-year pre-period (tests the placebo mechanism directly).

## Open analyses, ranked
1. Two-year pre-period with year-month gamma (removes the Jun-Jul identification); placebo grid over every month 2024-07..2026-04.
2. On-site 1002 wind as the sector source; SO2 panel. 3. FRM 2017-19 summer port-sector contrast at Mercer vs L&A as a control.
4. Fuentes-Raftery melding; west-side figure into S10 (PAPER_PLAN_v2). 5. GPA/NPMRDS when they arrive.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per contrast;
name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are % comments.
