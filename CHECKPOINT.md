# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 00:5x CDT (01:5x ET), chat v1.0.14, v7. Read this first in a new chat; it is the state, not the history.

## Finding of record (v6, unchanged): the sector x post interaction does not date the change to tau
hh_placebo_tau.py: fake tau 2025-11-01 reproduces the true-tau estimates on the T640 (-1.15 +- 0.43) and og (-0.70 +- 0.30) from
pre-opening data alone. The measured quantity is a 2026-vs-2025 port-sector difference, not an effect at the opening. TeX v7.73
(279,902 chars) says so: S4 interim support withdrawn, S3 open, FEM row corroborates the year difference only.

## Last commit on main before this chat: d2c383c (hh_mixing_height.py). Repo state read 2026-10-11 by the GitHub connector:
- met/ has NO kchs_soundings_v1.csv, kchs_mixing_height_v1.csv, ksav_1min_hourly_v1.csv; only ksav_1min_qa_v1.csv. TL's local
  products from v1.0.13 Block 1 were not committed. hh_preliminary_analysis.tex v7.73 and build_v773_edits.json: not in the repo.
- met/aqs_daily_chatham_v1.csv (17.5 MB wide) is still tracked; superseded by met/aqs_daily/*.csv.gz. git rm --cached it.
- met/aqs_hourly/ holds 15 partitions (42401, 44201, 61103, 61104, 88101 x 2024-2026); met/aqs_daily/ the 88101 1999-2026 file.
- The connector downloads .csv.gz as binary but does not hand the bytes to the sandbox; the sandbox has no network. Analyses on
  repo data therefore run on TL's machine from pushed scripts; results come back as pasted stdout + committed met/ rows.

## v1.0.14 scripts (this commit): the two ranked open analyses that need no new data
hh_local_wind_sector.py v0.1 -- ranked item 2. (1) KSAV vs on-site 1002 wind agreement, hour by hour and by speed class/window;
  the Port_s(t) label under each wind source per receptor (confusion, kappa). (2) hh_model.fit_site() unchanged with the wind
  swapped to 1002: og/hh/wv raw and loc, T640 as 'la', xi none/tybee, plus the 2025-11-01 placebo on the same basis.
  (3) SO2 42401 at 1002 and 0021 by window, port vs non-port under 1002 wind, daily DiD, r(SO2, T640) in port hours.
  -> met/wind_ksav_vs_1002_v1.csv, port_label_agreement_v1.csv, hh_model_localwind_v1.csv, so2_windows_v1.csv, so2_did_v1.csv
hh_frm_control_2017_19.py v0.1 -- ranked item 3. Market St / Mercer / L&A daily 88101 1999-2026 with KSAV daily port share per
  site: summer port-day minus other-day increment per site-year (every pre-2026 summer is a placebo summer; the 2026 L&A row is
  ranked in its 2018-2025 envelope); Mercer - L&A and Market St - Mercer paired differences against the first site's port share.
  -> met/frm_summer_port_increment_v1.csv, frm_paired_gradient_v1.csv, frm_summer_means_v1.csv
Both import hh_model (fit_site, bearing, angdiff, SITES, P, HALF) and hh_store.read_gz_glob; both pass a synthetic selftest here.
Reading rule when the stdout arrives: if kappa(KSAV, 1002) for Port_s is below ~0.6 in post26, every sector-conditional number
in the TeX inherits a labelling error and the 1002-wind column of hh_model_localwind_v1 becomes the number of record for og/la.

## TL to do, in order
1. git pull. git rm --cached met\aqs_daily_chatham_v1.csv; commit.
2. python hh_local_wind_sector.py  ->  paste stdout; commit the five met/ tables.
3. python hh_frm_control_2017_19.py  ->  paste stdout; commit the three met/ tables.
4. Commit the Block 1 products still local: met/kchs_soundings_v1.csv, met/kchs_mixing_height_v1.csv, met/ksav_1min_hourly_v1.csv,
   hh_preliminary_analysis.tex v7.73, build_v773_edits.json, hh_figures_v2.py, fig/.
5. purpleair_pull.py back to 2024-06 (two-year pre-period) -- ranked item 1 still waits on this.

## Open analyses, ranked
1. Two-year pre-period with year-month gamma; placebo grid 2024-07..2026-04 (needs PurpleAir 2024).
2. [scripted this chat] on-site wind as the sector source; SO2 panel.  3. [scripted this chat] FRM 2017-19 control.
4. Fuentes-Raftery melding; west-side figure into S10. 5. GPA gate counts / NPMRDS when they arrive. 6. ACS areal join once
Kait's street list fixes the four perimeters (hh_site_to_bg.py already gives the point join).

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row.
One basis per contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before
commit. Author-facing notes are % comments. Wind source is part of the estimand: say which anemometer labelled the hour.
