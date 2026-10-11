# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 17:1x CDT (18:1x ET), chat v1.0.15, v23. Read this first in a new chat; it is the state, not the history.

## v23: Google reconciled with the September tables; east-side geometry corrected; hh_east_envelope.py written
Correction. The 2026-10-11 Google pull was the SECOND pull, not the first: the September run (2026-09-10..10-10, 5 points) left six tables in
met/ (gaq_grid_identity_v1, gaq_cluster_resolution_v1, gaq_diurnal_v1, gaq_excess_check_v1, gaq_multipollutant_excess_v1, gaq_vs_sensor_v1) and
the road-names query left route_roadnames_v1_findings_v1. Where they overlap the two pulls agree (PM2.5 identical at P and og in 374/712 h in
September, 50% in October; CO resolved every hour in both). gaq_vs_sensor_v1 adds the stronger statement: Google PM2.5 correlates 0.28-0.59
with the raw sensors and 0.85-0.97 with Tybee, with a bias of +2.3 to +4.8 ug/m3 over raw PurpleAir -- a regional surface, which is v21's
verdict from your own table. Rule (v17) applied late: the audit record is read before a result is called new.
Geometry correction. From Bahati (46383) the terminal lies at 329 deg and the wharf at 342 deg; from Victory (113462) 332 and 349; Frossard
326/329; South Effingham 110/116. No sensor in the box separates Ocean Terminal from Garden City from the east or south; the 'downwind
two-source test' of v21 is withdrawn. What the east cluster has is depth: Bahati since 2020-01, Victory since 2021-07.
hh_east_envelope.py v0.1: one combined port wedge (GCT +-30 union OT +-30) per sensor; EPA A-B hour screen; raw = mean(cf_1 A,B), loc = Barkjohn
US-wide correction; KSAV wind shifted -1 h; met cell = sector x speed x day/night; gamma = ym, xi = none; true dates 2025-09-11 and 2026-07-15;
first-of-month placebo grid 2021-01..2026-04 on pre-connector data; monthly port-sector excess 2020-2026; calendar-month envelope (latest year
vs all earlier years per sensor). Selftest recovers -1.00 for -1.0 at Bahati and -0.05 for 0 at Victory, rank 1 of 23. Outputs met/east_*_v1.
PurpleAir points spent today: 178,416 (2024-06..2026-10) + 211,512 (2020-01..2024-06); files in C:\Users\TimothyLeung\purpleair.

## v22: first scheduled Google pull read (met/gaq_resolution_7pt_v1.csv)
7 points x 720 h, 2026-09-11T18Z..10-11T17Z, 35 requests; weekly job 'GAQ pull' Sundays 07:00. The Ocean Terminal cell is the hh/L&A cell for PM
(PM10 identical 97.5% of hours, PM2.5 74%); SO2 0.19-0.20 ppb everywhere; NO2/CO are the only fields with cell structure; a +3.7 ppb NO2
feature at the L&A cell is a road-link term. Owed: Cloud Console count for 2026-10-11 should read 35.

## v21: plan, priorities, division of labour, Google scope
Chapter skeleton 1-8 as in v21. Priorities: 1 Google forward collection (done); 2 east-side PurpleAir -> now the multi-winter envelope test;
3 GPA By-the-Numbers vessel calls / TEU beside the SO2 p99 collapse; 4 prose pass Section 0 and 7.5 + layout pass; 5 Kait's streets -> ACS
denominators; AQS 1002 wind re-pull in November. Connector pushes text; TL pushes binaries; rebase when rejected. Google is a check, never the
arbiter.

## Next
1. TL: python hh_east_envelope.py "C:\Users\TimothyLeung\purpleair" met\ksav_hourly.csv; commit the six east_* tables; paste east_stdout.txt.
2. Read: COVERAGE (hours, screen share), ENVELOPE (inside_prior_range, z for months 10-12, 1-2), GRID SUMMARY ranks -> CHECKPOINT v24 -> v7.78
   (east-cluster remark + envelope figure).
3. Full repo review of met/ CSVs and PDFs (requested 2026-10-11 17:13) -> REPO_AUDIT_2026-10-11.md: every met/ table with producer script,
   TeX citation, and status (cited / superseded / orphan).

## v20 and earlier in one paragraph
v7.77 built and compiled (TL d2ffa57); figures v0.1.2; heavy-vehicle dose read (ctrl25 high-dose on Louisville, low on Brampton; winter 2025-26
at 0.78 on Brampton and US 17; 0138/9216 classifier events; Brampton back to 2024 by Jul-Oct 2026); lay-berth hypothesis not supported; T640
2026 months inside their 2017-2026 envelope; dated to autumn 2025: SO2 p99 collapse at 1002 and a one-winter og contrast; S4 withdrawn, S3 open;
environment rebuilt (Anaconda 2026.07-1 at C:\ProgramData\anaconda3, geo env; SETUP_WINDOWS.md).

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
Before a file is called new, its hash or its prepared-date is checked against the audit record already in the repo.
A dose series is read beside an air series only at stations whose within-truck class shares are stable across the months compared.
A figure title is notation, not a sentence; the sentence belongs in the caption.
A source with a rolling window is scheduled before it is analysed; a fused model that may contain the instrument under test is a check,
never the arbiter.
A modelled surface is admitted at a point only after its cell is shown to differ from the neighbouring cells it is compared with.
New (v23): a receptor geometry is computed before a test is promised on it.
