# CHECKPOINT_v30.md -- CEAR chat scaffold, v30 (2026-10-12 10:0x CDT / 11:0x ET, chat v1.0.17)
Read CHECKPOINT.md (v28 and earlier) and CHECKPOINT_v29.md first.

## State of main at 427b4f7
TeX on main = analytic v7.80 (320,280). Delivered as chat files and NOT yet on main: v7.82 (327,165; 7bad2437e253; six SIGNPOST derivation
panels) -> superseded by v7.83 (325,879; 17db0bff1cc1) = v7.82 under the prose rule below. Scripts on main: hh_so2_episode_sector,
hh_so2_offset, hh_so2_nwr (Henry 2009 NWR), hh_so2_point_sources (NEI bearing table), hh_figures_v2 v0.3, hh_style, hh_fig_met_equivalence v0.2.
TL's tree: figures v0.3 rendered on real tables; v7.82 compiled on Overleaf; met/so2_offset_monthly_v1, so2_bearing10_v1 written; so2_episode_*
re-run this morning; hh_so2_nwr running (RuntimeWarnings from empty grid cells, harmless, guarded in v0.1.1).
Literature in hand (TL fetched): Henry et al. 2009 ES&T (NWR; our method with its own uncertainty formulas and a Table 2 of NEI sources by
azimuth); Meng et al. 2025 IEEE T-ITS (Bayesian mixed C-logit truck route choice on Dallas GPS; VI; VTTS $70-150/h); Baerenbold et al. 2023
Environmetrics (dependent Dirichlet-process source apportionment with a wind kernel); Rutgers CAIT 2017 (truck route choice sets from GPS).

## The prose rule, as TL stated it (binds every new sentence from v7.83)
1. No version numbers, chat numbers, commit hashes or build history in body text; those live in % comments, CHECKPOINT and git. Four earlier
   body mentions reworded in v7.83.
2. The word `fictitious' does not appear; the design is the placebo opening date, `placebo' throughout (22 sites changed).
3. One relation per sentence. A compound of the form `subject, verb noun, verb noun, ..., verb noun' is a run-on in disguise; the chain is
   split and each clause has its own subject and finite verb.
4. Numbers belong in tables and figures, and each table and figure carries a statistical test or interval that yields a judgement; the prose
   carries the method (formula, information) and the judgement, and cites the table. A paragraph that recites values is rewritten.
5. Every new remark, table and figure carries a [return to ...] link to the section that first uses it; every section reference is a secref
   link; subsections carry labels (sec:s81 .. sec:s86).
6. The syntactic-proof syntax is one syntax: derivation panel, dgoal, SIGNPOST-labelled dl lines each with a source in the margin, a Status
   line with turnstiles, dqed.
7. A connector push is composed as a complete content string before the call and read back after it; a placeholder body is a defect
   (instances: 54f0395, 55a7634, 0b4790b, each overwritten within the turn).

## v7.83 changes relative to v7.82
Section 8 lines carry relations and table references only; the numbers they used to recite are in tab:so2place (new: wind-class shares with
bootstrap intervals, the 0021 row, the analyser floor row, the 10-deg exceedance block) and tab:attrib. The SO2 remark is method -> judgement.
The four moved remarks, the two instrument remarks, tab:so2place, tab:attrib and the fig:metequiv caption carry tabback links; pointer sentences
at the remarks' origins cite secref{sec:s8x} and no versions.

## Next
1. TL: copy v783 (hash 325879 17db0bff1cc1), Overleaf, commit TeX + PDF + log + met/so2_* + stdout files; paste so2_nwr_stdout.txt.
2. NEI download into open_data/nei; hh_so2_point_sources.py; name the NNE source only with a dated document (rule v26).
3. Captions pass on Figs 1-14 under rule 4 (object -> diagnostic -> status), then the same sweep over Sections 0-7 prose.
4. hh_model.py --channel a|b; repo audit of met/ in a fresh chat.
