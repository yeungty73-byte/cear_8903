# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 10:2x CDT (11:2x ET), chat v1.0.15, v17. Read this first in a new chat; it is the state, not the history.

## v17: figures script pushed; retraction on the TADA pages
hh_figures_v2.py v0.1 draws fig_placebo_grid, fig_port_trend and fig_source_split from the met/ tables named in its header (document palette,
PDF + PNG; selftest renders all three from synthetic tables). TL runs it on the real tables and commits the six files; v7.76 adds the three
figure environments with judgement captions written from the real plots.
RETRACTION. v14, v15 and v16 said the tada_raw/*/pages Drakewell reports prepared 2026-10-08 were new and unread. They are the 10-07/08
collector captures already ingested on 10-08 (hh_tada_capture_ingest.py v0.2; 6,480 class rows; tab:tadasample in v7.48b; tada_raw_audit_v2.md),
and the Drakewell bulk extract of 10-09 superseded them for the window tables. No TADA pass is owed on them. The Drakewell daily per-direction
files (22 stations, 2024-01-01..2026-10-05, plus sites_GPS_Coord) are now also attached in chat and readable in the sandbox, which lifts the
connector/sandbox limit for that one source.

## v16: TeX v7.75 written (build_v775.py + build_v775_edits.json on v7.74)
v7.74 284,719 B -> v7.75 292,173 B (sha1 e72578a8dd20). Nine asserted anchors. Changes and nothing else: title v7.75 and stamp 63d6ae5; changelog
line; remark 'Two-year design' after the gamma-specification remark (hh_model_ym_v1, hh_placebo_grid_summary_v1); FEM derivation panel lines 7-9
(Trend-not-step with the 2017-2026 cool-season envelope; Autumn 2025 and the Ocean Terminal lay-berth hypothesis tested by hh_source_split.py and
not supported; conclusion line in wedge/arrow form); tab:localstatus3 three rows and 'fake' -> 'fictitious' in its caption; tab:adm S4 cell
extended; bibitem gpalayberth2025. TL commits the TeX (attachment or build), compiles on Overleaf, commits the PDF, pastes the log lines.

## Reading of 99dd2ff (v15): the lay-berth hypothesis is not supported
Tables: met/hh_source_split_v1.csv, hh_source_split_grid_v1.csv, hh_source_split_grid_summary_v1.csv, hh_source_sector_monthly_v1.csv,
hh_source_geometry_v1.csv (+ _otalt twins, materially the same). gamma = ym, xi = Tybee, CR1 day clusters, KSAV aligned wind, sector main
effects in.

| receptor | GCT x post(2025-09-11) | OT x post(2025-09-11) | signed rank GCT / OT (of n fakes) | GCT x post(2026-07-15) with Sept 2025 in |
| og | -0.38 +- 0.24 | +0.14 +- 0.26 | 2 / 18 (20) | -0.15 +- 0.33 |
| wv | -0.26 +- 0.26 | +0.35 +- 0.27 | 4 / 8 (20) | +0.06 +- 0.33 |
| la (T640) | -0.64 +- 0.35 | -0.52 +- 0.29 | 8 / 7 (20) | -1.22 +- 0.60 (69 h) |
| hh | -0.68 +- 0.46 | +0.43 +- 0.56 | 5 / 3 (12) | date-blind |

- The predicted compensating increase on the Ocean Terminal bearing is absent where it would be seen best (L&A, -0.52 +- 0.29; 65% of fakes
  also negative-excluding). The OT-positive readings at wv and og sit on grids positive at nearly every fictitious date: NE-wedge climatology.
- GCT x post1 is negative at all four receptors; only og ranks near the top (2 of 20, p 0.05); the most negative fictitious date is 2025-12-01
  at og, la and wv alike. Onset late autumn 2025, not 11 September.
- Under 'both', nothing remains at the connector date at og or wv; the T640 keeps -1.22 +- 0.60 on 69 hours on a trending grid.
- 'conn' rows match the hh_model_ym ym rows within 0.01 (v14 rule right in principle, immaterial on real data; the rule stays).
- Hudson Hill has no observations 2025-09..2026-06: date-blind. The identical Hudson rows in hh_source_split_local_draft.py were this gap, not
  a defect (retraction); the draft's OT point (32.08, -81.08) is still 2.3 km east of the wharf and its tables remain non-record.

## The T640 envelope withdraws v13's instrument (iii)
met/port_sector_trend_monthly_v1.csv, L&A rows: Dec-Feb port excess is normally negative (2017-18 -2.54/-2.03; 2021-22 -2.91/-2.34/-2.64;
2023 -2.01/-4.11). Jan-Feb 2026 (-2.48/-2.02), Apr 2026 (-4.33; Apr 2021 -4.34, Mar 2020 -5.01) and Jul 2026 (-3.53; Jun-Jul 2020 -4.40/-2.55)
are inside the envelope. Instrument (iii) withdrawn.

## Finding of record (narrowed)
Dated to autumn 2025: the SO2 plume-tail (p99) collapse at AQS 1002 from Oct 2025, and a one-cool-season sensor contrast at og. Not dated to
it: the T640 port-sector series; any Ocean Terminal relocation signal. The connector date carries no sensor interaction under the two-year
design with main effects; the T640's -1.22 +- 0.60 on 69 hours is reported with its trending grid. S4 withdrawn; S3 open. The SO2 collapse is
an open question (vessel-side change; analyser behaviour at or below a 2 ppb MDL) with no PM counterpart.

## Next
1. TL: python hh_figures_v2.py all; commit the six fig_* files; attach the PNGs. Then v7.76 = three figure environments + captions.
2. With the Drakewell daily files in the sandbox: a terminal-side heavy-vehicle dose series by month 2024-2026 (F8-F13 weekday, per station,
   per direction) read against the autumn-2025 air change -- did the counted dose move when the air did? Script + met table in one commit.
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
New (v17): before a file is called new, its hash or its prepared-date is checked against the audit record already in the repo.
