# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 20:2x CDT (21:2x ET), chat v1.0.13. Read this first in a new chat; it is the state, not the history.

## STOP-PRESS (read before anything else)
The receptor drop delta_s does not survive the FEM or the correction choice. On ONE consistent basis -- non-smoke hours, 15 Jul-31 Aug
(AQS lag), common hours where receptor, Tybee and the L&A T640 are all present, daily means of (X - Tybee), 4000-day bootstrap, seed 8905:
  FEM 1002 - Tybee : post26 - ctrl25 = -0.33 [-1.26, +0.60]  P(<0)=0.76 ; post26 - pre26 = -0.05 [-0.92, +0.85]      -> null
  og(loc)  - Tybee : -0.06 [-0.56, +0.44] P=0.58 ; vs pre26 -0.23 [-0.65, +0.19]                                       -> null
  hh(loc)  - Tybee :  0.00 [-0.79, +0.74] (26/45 days)                                                                 -> null
  wv(loc)  - Tybee : -1.59 [-2.18, -1.03] ; vs pre26 -0.42 [-0.90, +0.07] -- ctrl25 wv excess 2.11 is the anomaly (pre26 0.94, post26 0.52)
Whereas on the RAW basis the file's excess_* columns use: og-ty 0.26 -> -0.73 (the ~-1.0 that tab:model reports as delta_og = -1.24), hh -0.37 -> -2.35,
wv 0.34 -> -1.05. The loc/raw ratio moved 1.47 -> 1.32 at Tybee and 1.54 -> 1.62 (og), 1.66 -> 2.21 (hh) between ctrl25 and post26: the drop
is a property of the raw-minus-raw contrast under diverging site corrections, not of the corrected series, and the regulatory instrument
1 km from hh shows nothing. met/aqs_fem_vs_receptors_v1.csv, met/aqs_fem_receptor_paired_v1.csv, met/receptor_correction_sensitivity_v1.csv.
=> Before any further TeX edit: (1) establish which basis tab:model / eq:site used (hh_model.py), (2) re-run hh_model.py on pm25loc_*,
(3) rewrite S4 "cause of the drop" with this as the leading candidate: measurement basis. The FEM null is the finding; D-rules say so.

## TeX lineage (authoritative)
- v7.67 clean base · v7.70 WITHDRAWN · "v7.71" superseded · v7.72 (FRA, inversion, GAQ rem, MDM panel) · v7.73 (judgement captions, figs) ·
  v7.74 (sigma_theta panel) -- all held by TL locally; repo TeX still ~v7.47.
- v7.75 STAGED: tex_staged/v775_met_equivalence_snippets.tex. HOLD v7.75 until the STOP-PRESS item is resolved; the met-equivalence panel
  stands on its own, but the Reader box and S4 must change first.

## Commits 10-10, in order (all on main)
d8bd114 · 94d66ff · 00c0e8c · f94d87b · fcc03d4 · b69f85f · ef0fdc5 · eb3423f · 7019449 · aefc9e2 · a255669 · 6da446a · 38c813b · 22a793c · 266bbae ·
8b05b3b · 9924552 · b34a97e met equivalence + CHECKPOINT v2 · f16ff25 AQS/Census hoarders + Google design · 0e75760 census v0.2 · f7d79b9 census v0.3 +
FEM check · e08e003 (TL) ACS block groups + AQS hourly · 95c04a8 crosswalk + aqs_pull v0.2 + site_to_bg · [this] FEM-receptor reconcile + CHECKPOINT v3.

## Results ledger since v2
- Met equivalence: post26 inside 2008-2025 envelope; ctrl25 the outlier; |m_s| <= 0.12. (b34a97e)
- AQS inventory: Chatham regulatory PM2.5 = ONE site now (1002 L&A, T640 FEM + FRM); 0017 Market St (1999-2012) and 0091 Mercer (1999-2019) closed;
  no NO2 monitor ever; 1002 has SO2 + on-site wind. (95c04a8; met/aqs_monitors_chatham_v1.csv on TL's disk, commit it)
- ACS 2023: 246 block groups, pop 298,143, 38.8% NH Black county-wide. Site-to-BG: L&A and Hudson Hill share BG 130510116002 (pop 1,181, 79% NH Black);
  Woodville/Market St BG 130510116001 (827, 82%); West Savannah BG 130510006012 (448, 97%, poverty 0.48, income $25k); Kayton/Frazier (1,723, 97%, poverty 0.85,
  income $13k); Yamacraw (2,042, poverty 0.74). (e08e003 + met/site_to_bg_v1.csv on TL's disk, commit it)
- FEM raw DiD +1.86 (smoke in) -> with smoke out and Tybee netted: null. See STOP-PRESS.

## Owed by TL
1. commit met/aqs_monitors_chatham_v1.csv, met/site_to_bg_v1.csv; run `python hh_aqs_pull.py sample` (SO2 + wind) and `daily` (88101 1999-2026), `reduce`, commit.
2. stash/pull sequence from v1.0.12; `python hh_grab_met_inputs.py reduce` / `igra2`; commit the two met CSVs.
3. hh_preliminary_analysis.tex v7.74 + build sets + fig/ + hh_figures_v2.py; `python hh_tada_extract_summary.py` tables.
4. Attach hh_model.py output basis (or confirm: raw) so the STOP-PRESS re-run can be asserted.

## Open analyses, ranked
1. STOP-PRESS resolution: hh_model.py on pm25loc_*; FEM as the fourth receptor in eq:site; S4 rewrite.
2. Fuentes-Raftery melding now has its FEM leg (met/aqs_hourly_chatham_v1.csv) -- build after (1).
3. Daily 88101 1999-2019 at 0017/0091 vs 1002: the west-side pre-history and the network-contraction record for the s58.10 ask.
4. On-site wind at 1002 -> re-run hh_met_equivalence and sector conditionals on local wind.
5. v7.75/v7.76 build on v7.74 once (1) is in a met/ row.

## Rules that bit us
Nothing survives a wipe unless pushed or attached (three wipes today). Scripts and tables in the same commit. No TeX number without a met/ row.
One basis per contrast: never net a raw series against a corrected one, and say which basis every delta is on. Keys are per cmd window.
