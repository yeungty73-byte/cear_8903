# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 01:1x CDT (02:1x ET), chat v1.0.14, v8. Read this first in a new chat; it is the state, not the history.

## Finding of record (v6, unchanged): the sector x post interaction does not date the change to tau
hh_placebo_tau.py: fake tau 2025-11-01 reproduces the true-tau estimates on the T640 (-1.15 +- 0.43) and og (-0.70 +- 0.30) from
pre-opening data alone. The measured quantity is a 2026-vs-2025 port-sector difference, not an effect at the opening. TeX v7.73
says so: S4 interim support withdrawn, S3 open, FEM row corroborates the year difference only.

## v1.0.14 results (TL ran v0.1 of both scripts; tables committed ad28e55, 003c702; read 01:00 CDT)
Wind labelling (met/wind_ksav_vs_1002_v1, port_label_agreement_v1): KSAV vs on-site 1002 direction, 7,587 common non-calm hours:
  median |diff| 12 deg, 86% within 30, 96% within 60, signed mean +1.9 deg; agreement rises with speed (92% within 30 above 5 m/s).
  1002 speed = 0.42 x KSAV (sheltered / low mast / vector mean), so 1002 calls 18% of hours calm vs KSAV 13%.
  Port_s label: KSAV 12.2% of hours at og, 1002 11.3%; 60% of KSAV port hours confirmed; kappa og 0.57, hh 0.51, wv 0.65, la 0.57
  (ctrl25 0.63-0.66, hh 0.50). Post26 kappas 0.11-0.18 are NOT evidence: 396 common hours, 3-5 agreed port hours (1002 wind ends 08-01).
  Reading: KSAV is a defensible labeller at the sector edge, not comfortably; ~40% of KSAV port hours sit just outside the 1002 wedge or in 1002 calm.
Local-wind refit (met/hh_model_localwind_v1): KSAV column reproduces tab:model (og none -1.26 +- 0.49, Tybee -0.80 +- 0.30; la -1.19 +- 0.55, 70 h).
  1002 column has 12-16 port x post hours (wind ends 2026-08-01) -> SE 1.1-2.8, nothing excludes zero either way: UNIDENTIFIED, not a contradiction.
  Also unfair as built: KSAV fits used Aug-Oct hours the 1002 fits never saw -> v0.2 common-hour basis. Placebo weakens under local wind
  (og -0.42 +- 0.35, la -0.83 +- 0.48, CIs touch zero).
SO2 (met/so2_windows_v1, so2_did_v1): ctrl25 at 1002 behaves source-oriented -- port hours 2.32 ppb vs 0.77 non-port, 9.4% > 2 ppb, p99 11.5.
  2026 pre and post are flat: median 1.1, p99 2.3-2.6, port 1.4, no plumes; 0021 downtown shows the same loss of spikes (p99 8.4 -> 1.2) and a
  slightly negative pre26 mean. Two analysers flattening in the same year with a ~1.1 ppb floor at 1002 = method / calibration / zero change until
  shown otherwise. DATA-QUALITY FLAG: nothing from SO2 enters the TeX until so2_qualifier_audit_v1 (v0.2) is read. Usable: pre26 r(SO2, T640) = 0.62
  in port hours (117 h) -- the co-emission signature.
FRM control (met/frm_summer_port_increment_v1, frm_paired_gradient_v1): share >= 0.5 port days were too rare (0-2 per summer); slope column is the
  reading. L&A summer slope on port share: 2018 -2.2 +- 2.8, 2019 +2.0, 2020 +3.0, 2021 +1.0, 2022 +5.3 +- 2.0, 2023 +17 +- 9, 2024 -4.6 +- 3.0,
  2025 +5.2 +- 1.9, 2026 -9.9 +- 5.2 ug/m3 per unit share -- both signs across eight placebo summers; 2025 has the strongest well-determined positive
  slope and the highest mean port share (0.18): third independent table naming ctrl25 the anomalous comparator. Mercer slopes mostly negative.
  Mercer - L&A, 469 d overlap, r 0.90: -1.54 overall; -2.57 on Mercer-port days vs -1.42 otherwise, port-conditional -1.15 [-1.55, -0.79] P(<0)=1.00,
  slope -1.39 +- 0.27. Caveat stated: Mercer's bearing to the terminal is 35 deg (NE flow = clean estuary air for both sites); v0.2 adds the
  L&A-bearing (342) column to separate sector climatology from a terminal non-effect. On every FRM basis, the near-gate site was the cooler one.

## v0.2 (this commit) -- TL runs both again; v1 tables stay in met/ as the record of the first pass
hh_local_wind_sector.py v0.2: common-hour refit (ksav_full / ksav / 1002 / agree) -> met/hh_model_localwind_v2.csv; SO2 from the AQS table alone
  with the 2024 window -> so2_windows_v2, so2_did_v2; SO2 qualifier/method audit by site x year -> so2_qualifier_audit_v1.
hh_frm_control_2017_19.py v0.2: top-tercile port days; 2026 ranked by slope in 2018-2025; paired table with first- and second-site bearings
  -> frm_summer_port_increment_v2, frm_paired_gradient_v2.

## TL to do, in order
1. git pull; python hh_local_wind_sector.py; python hh_frm_control_2017_19.py; paste both stdouts; commit the v2 tables + so2_qualifier_audit_v1.
2. When the AQS lag clears (early November): set AQS_EMAIL/AQS_KEY; python hh_aqs_pull.py sample --years 2026 --params 61103 61104 42401 88101;
   python hh_aqs_pull.py reduce; re-run hh_local_wind_sector.py -> the 1002 refit becomes identified.
3. Commit the Block 1 products still local (kchs_soundings_v1, kchs_mixing_height_v1, ksav_1min_hourly_v1, TeX v7.73, build_v773_edits.json,
   hh_figures_v2.py, fig/) -- still absent from the repo as of this read.
4. purpleair_pull.py back to 2024-06 (two-year pre-period) -- ranked item 1.

## Open analyses, ranked
1. Two-year pre-period with year-month gamma; placebo grid 2024-07..2026-04 (needs PurpleAir 2024).
2. 1002-wind refit once 61103/61104 cover the post window (Nov re-pull). 3. SO2 panel after the qualifier audit.
4. Fuentes-Raftery melding; west-side figure into S10. 5. GPA gate counts / NPMRDS. 6. ACS areal join once Kait's street list fixes the perimeters.
TeX: v7.74 = v7.73 + wind-labelling panel (kappa, speed ratio) + FRM-control panel (slope envelope, Mercer - L&A paired) + the SO2 flag as a
  footnote, every number from a met/ row above; built when the v0.2 stdout is in and TL attaches the v7.73 TeX.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row.
One basis per contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before
commit. Author-facing notes are % comments. Wind source is part of the estimand: say which anemometer labelled the hour.
An unidentified estimate is reported as unidentified, never as a null. A regulatory series that changes character across a year
boundary is a data-quality question first.
