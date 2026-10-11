# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 20:5x CDT (21:5x ET), chat v1.0.13. Read this first in a new chat; it is the state, not the history.

## STOP-PRESS v3 -> RESOLVED in v4 (same evening). Read both paragraphs.
v3 said: on one basis (non-smoke, 15 Jul-31 Aug, common FEM hours, daily X - Tybee) the WINDOW-MEAN excess shows no change at the FEM
(-0.33 [-1.26, +0.60]), og(loc) (-0.06) or hh(loc) (0.00), while the RAW excess_* columns fall ~1.0 -- so the headline looked like a
correction artefact. That comparison was of the wrong estimand. delta_s in eq:site is the PORT-SECTOR x post interaction inside a model
with met-cell (13x3x3) and hod x month fixed effects, smoke, and the Tybee anomaly (hh_model.py, confirmed to use RAW pm25_*). Re-fitting
that exact model (met/hh_model_basis_sensitivity_v1.csv) on both bases and with the L&A T640 added as a fourth receptor:
   og  raw  none/tybee : -1.26 +-0.49 / -0.80 +-0.30   (reproduces tab:model -1.26 / -0.80)
   og  loc  none/tybee : -1.13 +-0.47 / -0.65 +-0.28   -> survives the correction basis
   wv  raw / loc       : -0.99 / -0.53 ; -0.74 / -0.29 -> weaker, CI crosses 0 with Tybee
   hh  raw / loc       : -0.17 / +0.13 ; -0.34 / +0.01 -> null (146 days)
   FEM 1002 none/tybee : -1.85 +-0.88 / -1.19 +-0.55 (raw) ; -1.34 +-0.56 (loc Tybee)  -> the regulatory instrument shows the SAME
   port-sector post-opening decrement as og, CI excludes 0 -- on only 70 port x post hours (bearing 1002 -> P is narrow), so fragile.
Reading: the decrement is sector-specific, not a window-mean shift -- exactly what hh_met_equivalence's |m_s| <= 0.12 bound and the
v3 window-mean nulls together imply, and what a port-sector source story predicts. v3's "measurement basis" candidate is DEMOTED, not
deleted: the loc/raw ratio divergence (Tybee 1.47 -> 1.32; hh 1.66 -> 2.21) is real and must be stated, and it costs og ~0.13-0.15 of delta.
=> TeX: (1) eq:site gets the FEM as a fourth receptor row with its 70-h caveat; (2) tab:model gains a basis column (raw | loc);
(3) S4 "cause of the drop": sector-specific decrement seen on FEM and sensors alike; window-mean null; correction divergence stated.
v7.75 may proceed with these three edits added (v7.76). Rule stays: one basis per contrast; name the estimand.

## TeX lineage (authoritative)
- v7.67 clean base · v7.70 WITHDRAWN · "v7.71" superseded · v7.72 · v7.73 · v7.74 -- all held by TL locally; repo TeX still ~v7.47.
- v7.75 STAGED: tex_staged/v775_met_equivalence_snippets.tex. v7.76 = v7.75 + FEM row, basis column, S4 rewrite (to stage next).

## Commits 10-10 (all on main)
d8bd114 … 9924552 (17, see v2) · b34a97e met equivalence · f16ff25 hoarders + Google design · 0e75760 · f7d79b9 census v0.3 + FEM check ·
e08e003 (TL) ACS + AQS hourly · 95c04a8 crosswalk + aqs_pull v0.2 + site_to_bg · b9e44d4 FEM-receptor reconcile + CHECKPOINT v3 · [this] basis sensitivity + v4.

## Results ledger since v2
- Met equivalence: post26 inside 2008-2025 envelope; ctrl25 the outlier; |m_s| <= 0.12. (b34a97e)
- AQS inventory: regulatory PM2.5 = ONE site (1002 L&A, T640 FEM + FRM); 0017 Market St (1999-2012) and 0091 Mercer (1999-2019) closed; no NO2 ever;
  1002 has SO2 + on-site wind. (95c04a8)
- ACS 2023: 246 BGs, pop 298,143, 38.8% NH Black. L&A and Hudson Hill share BG 130510116002 (1,181; 79% NH Black); Woodville BG 130510116001 (827; 82%);
  West Savannah (448; 97%; poverty 0.48; $25k); Kayton/Frazier (1,723; 97%; poverty 0.85; $13k); Yamacraw (2,042; poverty 0.74). (e08e003, site_to_bg)
- Window-mean FEM/receptor excess: null (b9e44d4). Sector-conditional delta_s on FEM: -1.19 to -1.85 (this commit). Both are true; they answer different questions.

## Owed by TL
1. git pull; commit met/aqs_monitors_chatham_v1.csv, met/site_to_bg_v1.csv; run aqs `sample` (SO2 + wind) and `daily` (88101 1999-2026), `reduce`, commit.
2. hh_grab_met_inputs.py reduce / igra2 -> commit met/ksav_1min_hourly_v1.csv, met/kchs_soundings_v1.csv.
3. hh_preliminary_analysis.tex v7.74 + build sets + fig/ + hh_figures_v2.py; hh_tada_extract_summary.py tables.

## Open analyses, ranked
1. v7.76 edit set (FEM row, basis column, S4) on v7.74 -- needs the TeX attached.
2. hh_model.py v3: basis argument, FEM as receptor, port-sector half-width sensitivity (HALF 30 -> 45 to widen the 70 h), day-cluster bootstrap.
3. Fuentes-Raftery melding with the FEM leg; daily 88101 1999-2019 pre-history at 0017/0091; on-site wind at 1002.

## Rules that bit us
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast, and NAME THE ESTIMAND: a window-mean excess and a sector x post interaction are different quantities. Keys are per cmd window.
