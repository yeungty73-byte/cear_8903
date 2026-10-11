# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 09:4x CDT (10:4x ET), chat v1.0.15, v16. Read this first in a new chat; it is the state, not the history.

## v16: TeX v7.75 written (build_v775.py + build_v775_edits.json on v7.74)
v7.74 284,719 B -> v7.75 292,173 B (sha1 e72578a8dd20). Nine asserted anchors. Changes and nothing else: title v7.75 and stamp 63d6ae5; changelog
line; remark 'Two-year design' after the gamma-specification remark (hh_model_ym_v1, hh_placebo_grid_summary_v1); FEM derivation panel lines 7-9
(Trend-not-step with the 2017-2026 cool-season envelope; Autumn 2025 and the Ocean Terminal lay-berth hypothesis tested by hh_source_split.py and
not supported; conclusion line in wedge/arrow form); tab:localstatus3 three rows and 'fake' -> 'fictitious' in its caption; tab:adm S4 cell
extended; bibitem gpalayberth2025. TL commits the TeX (attachment or build), compiles on Overleaf, commits the PDF, pastes the log lines.
Owed in v7.76: fig_placebo_grid, fig_port_trend, fig_source_split once hh_figures_v2.py is in the repo; the whole-document prose pass over the
older Section 0 and 7.5 text, as its own commit.

## Reading of 99dd2ff (v15): the lay-berth hypothesis is not supported
Tables: met/hh_source_split_v1.csv, hh_source_split_grid_v1.csv, hh_source_split_grid_summary_v1.csv, hh_source_sector_monthly_v1.csv,
hh_source_geometry_v1.csv (+ _otalt twins, materially the same). gamma = ym, xi = Tybee, CR1 day clusters, KSAV aligned wind, sector main
effects in.

| receptor | GCT x post(2025-09-11) | OT x post(2025-09-11) | signed rank GCT / OT (of n fakes) | GCT x post(2026-07-15) with Sept 2025 in |
| og | -0.38 +- 0.24 | +0.14 +- 0.26 | 2 / 18 (20) | -0.15 +- 0.33 |
| wv | -0.26 +- 0.26 | +0.35 +- 0.27 | 4 / 8 (20) | +0.06 +- 0.33 |
| la (T640) | -0.64 +- 0.35 | -0.52 +- 0.29 | 8 / 7 (20) | -1.22 +- 0.60 (69 h) |
| hh | -0.68 +- 0.46 | +0.43 +- 0.56 | 5 / 3 (12) | date-blind |

- The predicted compensating increase on the Ocean Terminal bearing is absent where it would be seen best. At L&A (2.4 km from the wharf at
  85 deg) OT x post1 is -0.52 +- 0.29 and 65% of fictitious dates in its OT grid also exclude zero negatively: the east sector at the
  regulatory site drifts cleaner on a trending basis, the same shape as its GCT grid. The OT-positive readings at wv and og sit on grids
  that are positive for nearly every fictitious date (wv grid mean +0.39; og most positive at 2026-04): climatology of a NE wedge, not a step.
- GCT x post1 is negative at all four receptors, but only og ranks near the top (2 of 20, p 0.05), and the most negative fictitious date is
  2025-12-01 at og, la and wv alike. Whatever the sensors see begins in late autumn 2025, not on 11 September.
- Under 'both', nothing remains at the connector date at og or wv. At the T640, -1.22 +- 0.60 on 69 hours remains, on a grid v13's rule
  already classes as the end of a trend rather than a step.
- 'conn' rows (og -0.36, la -1.53) match the hh_model_ym ym rows within 0.01: the sector-main-effect correction (v14 rule) was right in
  principle and immaterial on the real data. The rule stays.
- Hudson Hill has no observations 2025-09..2026-06, so post1 and post2 select the same hours; 'lay' = 'conn' and 'both' splits them. Hudson is
  date-blind in this design. Retraction: the identical Hudson rows in hh_source_split_local_draft.py were this data gap, not a defect. The
  draft's Ocean Terminal point (32.08, -81.08) is still 2.3 km east of the wharf and its tables remain non-record.
- Selftest on TL's machine: hh_model_ym.load attached the real T640 to synthetic wind; og/wv/hh reproduced -0.81/-0.83/-0.75 for -0.8.
  v0.1.1 writes pm25_la = NaN in the synthetic file. join_local_diff.txt is empty: hh_hourly_join.py differs from d69dd76 by CRLF only.

## The T640 envelope withdraws v13's instrument (iii)
met/port_sector_trend_monthly_v1.csv, L&A rows. A negative Dec-Feb port-sector excess is the normal cool-season state at L&A:
2017-18 -2.54/-2.03; 2020-21 -0.97/-1.97; 2021-22 -2.91/-2.34/-2.64; 2023 -2.01/-4.11; 2024 Feb -2.71; 2025 -2.17/-1.08.
Jan 2026 (-2.48) and Feb 2026 (-2.02) are inside that range. Apr 2026 (-4.33) has Apr 2021 (-4.34) and Mar 2020 (-5.01) beside it; Jul 2026
(-3.53) has Jun-Jul 2020 (-4.40, -2.55). Nothing in the 2026 T640 monthly series is outside its 2017-2026 envelope. Instrument (iii) of
v13's three-instrument change is withdrawn.

## Finding of record (narrowed)
Dated to autumn 2025: the SO2 plume-tail (p99) collapse at AQS 1002 from Oct 2025 (met/so2_monthly_v1.csv), and a one-cool-season sensor
contrast at og whose pre-period is a single winter. Not dated to it: the T640 port-sector series (inside its envelope); any Ocean Terminal
relocation signal (absent at la, climatological at wv/og). The connector date carries no sensor interaction once the two-year design and the
main effects are in; the T640's -1.22 +- 0.60 on 69 hours is reported with its trending grid. S4 stays withdrawn; S3 open. The SO2 collapse
is an open question with two live explanations (vessel-side change; analyser behaviour at or below a 2 ppb MDL) and no PM counterpart.

## Next
1. TADA pass: tada_raw/000000519216/pages/ (Drakewell C2 Multi-Day Class and Volume reports, 051-9216 SR404 Spur WB to I-16, 1-5 Oct 2026,
   prepared 2026-10-08) -- five days, one lane, F1-F15 class bins; daily totals 10,508-13,474; F9 41-255/day. Not in the repo yet.
2. hh_figures_v2.py into the repo: fig_femrecon (aligned), fig_placebo_grid, fig_port_trend, fig_source_split -> v7.76.
3. Kait's perimeter streets for the four communities when they arrive; GPA By-the-Numbers monthly vessel calls and TEU as the dose series.

## Still owed
AQS 1002 wind re-pull in November. PDF compiles on Overleaf (local MiKTeX lacks tocloft.sty). Whole-document prose pass (Section 0, 7.5 first).

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand. An unidentified estimate is reported as unidentified, never as a null. A regulatory series
that changes character across a year boundary is a data-quality question first. State each hourly source's label convention before joining.
A placebo grid is read in both directions; a rank-1 true date on a trending grid is the end of a trend, not a step; and a change that
precedes the treatment date on several instruments is dated to its own onset, then explained, before any treatment effect is claimed.
New text is written in complete sentences; notation may serve as predicate, fragments may not.
A sector interaction is never fitted without its sector main effect in the same design; met-cell bins do not substitute for it.
A monthly anomaly is placed in its own multi-year envelope before it is called a change; a receptor with no data between two candidate dates
is date-blind and is labelled so, not read.
