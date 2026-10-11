# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 22:3x CDT (23:3x ET), chat v1.0.13, v5. Read this first in a new chat; it is the state, not the history.

## TeX lineage (authoritative; v2-v4 were wrong about v7.73/v7.74)
- v7.67 clean base · v7.70 WITHDRAWN · "v7.71" superseded · v7.72 = v7.67 + build_v772 (TL's actual file, 256,804 B, stamp a255669).
- The v7.73 and v7.74 edit sets delivered as attachments in chat v1.0.12 were never applied and are gone with that sandbox; their content is
  re-derived from pushed met/ tables and folded into v7.73.
- v7.73 = v7.72 + build_v773.py / build_v773_edits.json (9 line-block edits derived by diff, byte-reproducible), 276,873 chars, stamp 1ff074f.
  Adds: \judgement caption convention; figure envs fig_gaq_resolution (fig:gaqres), fig_mdm_510649_bf (fig:mdmbf), fig_sigma_theta (fig:sigmatheta),
  fig_met_equivalence (fig:metequiv); three derivation panels in S9 after the MDM panel (one-minute wind + AERMET-lite; met equivalence + sector-mix
  bound; FEM vs receptors + west-side pre-history + regulatory standing); tab:femrecon (narrowed to lrrr); tab:model FEM rows + Basis remark; S4 evidence
  cell; tab:localstatus3 (eight rows, split from tab:localstatus2 after "Float too large by 305pt"); bibitems yamartino1984, epa2000met, cfr58, aqs_api,
  acs2023; \figfile fallback \detokenize'd (TL's compile error at the fig_met_equivalence line was the fallback box choking on an underscore).
  QA: braces 0, environments balanced, all cite keys resolve both ways, no duplicate labels, all \tabref/\eqnref resolve, no odd-$ lines; prose sweep of
  the new text for carry/owe/close/witness/pillar done.
- TeX is committed by TL (API push cannot carry a 277 KB file I did not type). Figures expected: fig_map, fig_rose, fig_field, fig_dlm, fig_ladder,
  fig_gaq_resolution, fig_mdm_510649_bf, fig_sigma_theta, fig_met_equivalence (attached 10-10; without it \figfile prints a box, no error).
- Next TeX: v7.74 = on-site wind (1002) sector re-run + SO2 panel, after hh_model.py v3.

## Commits 10-10 (all on main)
d8bd114 … 9924552 (17) · b34a97e · f16ff25 · 0e75760 · f7d79b9 · e08e003 (TL) · 95c04a8 · b9e44d4 · 208e124 · 1ff074f · 12e0379 (TL) AQS gz partitions +
monitors + site_to_bg · [this] build_v773.py + CHECKPOINT v5 · [TL] hh_preliminary_analysis.tex v7.73 + build_v773_edits.json + fig/.

## Results ledger (one line each; every number has a met/ row)
- delta_s: raw og -1.26/-0.80 (none/ty), corrected -1.13/-0.65; FEM 1002 -1.85/-1.19 on 70 port x post h; window-mean excess over Tybee null at
  FEM/og/hh. Different estimands, both true; the change is sector-specific. (hh_model_basis_sensitivity_v1, aqs_fem_vs_receptors_v1)
- Met: post26 inside the 2008-2025 envelope; ctrl25 the outlier; |m_s| <= 0.12. (hh_met_equivalence_*_v1)
- Turbulence: sigma_theta R^2 0.63 on hourly inputs; >= 37% below the hour; AERMET-lite z/L adds 0.004. (ksav_sigma_theta_v1, ksav_aermet_lite_check_v1)
- AQS: one regulatory PM2.5 site now (1002); 0017 (1999-2012) and 0091 (1999-2019) closed; Mercer ~1.2 below L&A like-for-like; no NO2 ever;
  SO2 + on-site wind at 1002, 2024-26, on disk. (aqs_westside_*_v1, aqs_monitors_chatham_v1, met/aqs_hourly/h_42401_*, h_6110{3,4}_*)
- ACS 2023: 246 BGs, 38.8% NH Black; L&A/Hudson Hill BG 130510116002 (79%); West Savannah poverty 0.48; Kayton/Frazier 0.85. (acs_bg_chatham_v1, site_to_bg_v1)
- airq/ (AQS daily 2011-25 + an older monitors inventory), purpleair/, ga511/, sat_*/, books/ are live hoarder outputs; this chat's AQS work extends
  airq/ (1999-2010, 2026, hourly, dedup, storage) and duplicated its monitors file.

## TL to do
1. git pull; copy the attached hh_preliminary_analysis.tex (v7.73), build_v773_edits.json and fig_met_equivalence.pdf into the tree; compile twice;
   commit TeX + JSON + fig/; paste any remaining overfull or float warnings.
2. hh_grab_met_inputs.py reduce / igra2 -> commit met/ksav_1min_hourly_v1.csv, met/kchs_soundings_v1.csv.
3. hh_tada_extract_summary.py -> commit the two met/tada_extract_*.csv.

## Open analyses, ranked
1. hh_model.py v3: basis argument, FEM receptor, HALF 30->45 sensitivity, on-site 1002 wind as the sector source (KSAV-vs-1002 agreement first).
2. SO2 (42401) at 1002 vs 0021 by sector and window. 3. Fuentes-Raftery melding with the FEM leg. 4. West-side pre-history figure. 5. Routes v2 waves; GAQ re-pull 11-03.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per contrast;
name the estimand. Pull before commit (`git config pull.rebase true`); never hand-copy a pushed file into the tree. gzip long form for data > 1 MB.
Read the repo folders before declaring a source new. Prose: no filler verbs (carry, owe, close), no slogans in captions, tables fit the column.
