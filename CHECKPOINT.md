# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 18:5x CDT (19:5x ET), chat v1.0.16, v25. Read this first in a new chat; it is the state, not the history.

## v25: the west receptors through the v24 health rule (hh_west_health.py v0.1); GDOT GeoPI footprint; purpleair_pull v0.2
West health (met/west_sensor_health_monthly_v1.csv, from the four raw pulls 2025-06..2026-10 and AQS 1002 hourly 88101). Raw cf_1 over the
T640 all-day monthly mean sits in the documented band at every receptor: og 0.78-1.53, wv 1.03-1.58, ty 0.66-1.28, hh 1.11-1.40; the 2025-10
dip (ty 0.66, og 0.78) is common to all four and belongs to the reference month, not the sensors. The channels are another matter. Hudson
Hill's B channel reads 0.62-0.64 of A before its gap and 0.47-0.52 after it (A 17.9 vs B 9.2 ug/m3 in 2026-07 against a T640 month of 9.7): a
two-to-one channel disagreement that the EPA screen passes in 79-100% of hours because |A-B| <= 5 ug/m3 is accepted regardless of the ratio
at these concentrations. The averaged cf_1 lands in the healthy band by the accident of averaging a high channel with a low one. Hudson Hill is
the CALIB_SITE on which hh_hourly_join.py fits the local correction; that fit is suspect and the Barkjohn US-wide basis is the basis of record
until a healthy calibration site is chosen (og is the candidate: B/A 0.89-1.12, coverage >= 0.76 every month). Woodville's B/A drifts from
0.93-1.01 (2025) to 0.81-0.86 (2026-04 onward), a channel divergence that straddles tau; its post26 rows are to be re-run on A alone and B
alone as a sensitivity before any wv number is read as a change. Tybee 0.84-0.95, stable. Coverage: hh 0.28 (2025-08), absent
2025-09..2026-06, 0.44 (2026-07); og 0.76 (2025-10); wv 0.89 (2026-08); all else >= 0.97. r_la is NaN where the T640 month has fewer than
500 hours: the 2026-09 AQS partition holds one hour (AQS lag), which is also why the 2026-09 ratio must not be read.
AQS CSVs: the fifteen hourly partitions TL attached have the same spans as met/aqs_hourly/*.csv.gz (wind ends 2026-08-01, SO2/PM 2026-09-01);
the same pull, already in the repo. Byte check owed locally: gzip -dc each partition | sha1sum against a18e2ef9c6 (42401_2024), 7c373fa99f
(61103_2024), 3a2e2a3791 (88101_2024).
Gap handling audited (hh_hourly_join v3, purpleair_pull, hh_airquality_pull): the join reindexes to a continuous hourly grid, requires 48 valid
hours per window and 18 per day, writes coverage by month, and bootstraps by day -- sound, but missingness is treated as ignorable and no test
asks whether a sensor drops out preferentially in one wind regime; the join still carries PORT GCT (32.1300, -81.1450) marked APPROXIMATE in
the code, which every fromport_* flag depends on; purpleair_pull v0.1 wrote partial pulls under full-span names (fixed in v0.2, 0d00734);
the Google pull is gap-tolerant by its weekly schedule against a 30-day window, not by code.
Openings footprint. GDOT GeoPI PI 0006328 ('SR 26 SPUR FROM SR 21/SR 25 TO SR 21 SPUR', Chatham, New Construction, Scott Bridge Company)
reads 99.62% complete, Project Status 'Under Construction', Work Completion Date blank, retrieved 2026-10-11: GDOT's dashboard dates the
administrative completion, not the traffic opening, so tau = 2026-07-15 stands pending a filed release. The page lists the four project
documents (CR 2015, L&D 2017 + affidavit, revised CR 2020) and the PIOH package -- ledger item 5 with URLs, TL to download. Web search from
this Space is routed to an academic index and returned nothing on either opening; the news footprints and the second road's name stay owed.
Design honesty for v7.78: per season x per event x per community, the panel has three populated connector-side cells (og, wv, ty-referenced)
and one lay-berth-side cell (og), one post-connector season, Hudson Hill date-blind for the lay date and channel-faulted for both, Woodville
channel-drifting across tau; the rest fills through 2027.

## v24: the east_* tables read (TL run 5fb505f); Bahati fails the health check; Victory is gap-bound
Health (hh_east_health.py v0.1; met/east_sensor_health_monthly_v1, east_sensor_health_summary_v1). Ratio of each sensor's raw monthly mean to
the L&A T640 all-day monthly mean (port_sector_trend_monthly_v1, L&A rows): Bahati runs 1.32 / 1.19 / 1.06 / 1.22 (medians 2020-2023), which is
the documented raw-PurpleAir band over an FEM, then 0.55 (2024), 0.29 (2025), 0.21 (2026). The fall is a ramp, 0.96 in 2024-03 to 0.36 in
2024-08, and the ratio stays below 0.5 for the last 18 months of the record from 2025-03. Victory over the same reference reads 0.84 / 0.68
(2021-22) and 1.49 / 1.31 (2025-26); the 2022 value is low for a raw unit but is not the failure band. Bahati/Victory on their 29 shared months
is 1.46 before Victory's gap and 0.17 after it; the two units sit 600 m apart. The A-B screen passed every hour (screen_share 1.0), so both
channels fell together, which that screen cannot detect by construction. Reading: Bahati is a hardware failure from mid-2024 (flow or laser
decay), not a cleaner neighbourhood; east Savannah did not fall to 1.4 ug/m3 while the T640 stayed at 8-9.
Consequences for east_model_v1 / east_grid_summary_v1 / east_envelope_v1. Bahati: delta_loc(lay) = -0.05 +- 0.16, rank 39/64, and the
2025/2026 envelope rows (10 of 12 'inside') are the output of a muted instrument; they are unidentified, not null. Its 2020-09..2024-03 record
remains the only multi-winter east-side port-sector series and keeps its value as a pre-period. Victory: dark 2022-08..2025-08 (36 months);
11 of 12 envelope months have one prior year; the placebo grid is degenerate (grid_sd 25-48, most_neg_fake 2021-08-01) because placebo dates
inside the gap fit on nothing. delta_loc(lay) = -0.78 +- 0.42, rank 7/64, p_fake 0.09, is reported as unidentified against the gap. Its winter
2025-26 port excess (raw Dec -5.1, Jan -6.1) has Dec 2021 -3.9 / Jan 2022 +0.9 as its only comparators; at L&A the cool-season port excess is
negative in every January on record (2021 -0.97, 2022 -2.34, 2023 -2.01, 2025 -2.17, 2026 -2.48), so a negative winter 'port' contrast is the
climatology of northerly flow, not an autumn-2025 event. Post-connector at Victory: 2026-07 +0.82, -08 -1.96, -09 -0.55 (raw), nothing to read.
Net: the east cluster supplies one healthy receptor with no pre-period for the lay date and one deep receptor that died before it. The
multi-winter envelope test of v21/v23 is not available from this cluster; it is withdrawn like the two-source test before it, for a reason
the data gave rather than the geometry.
Owed from TL: pa_46383 2020-01..2024-06 and 2024-06..2026-10 CSVs (per-channel cf_1 A/B, humidity, temperature) so the failure mode is
named from the channels rather than inferred from the mean; if humidity/temperature are intact and both PM channels fell, it is flow.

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
Chapter skeleton 1-8 as in v21. Priorities: 1 Google forward collection (done); 2 east-side PurpleAir -> closed in v24 (cluster cannot carry
the test); 3 GPA By-the-Numbers vessel calls / TEU beside the SO2 p99 collapse; 4 prose pass Section 0 and 7.5 + layout pass; 5 Kait's
streets -> ACS denominators; AQS 1002 wind re-pull in November. Connector pushes text; TL pushes binaries; rebase when rejected. Google is a
check, never the arbiter.

## Next
1. v7.78: 'Receptor health' remark (west table: Hudson Hill channel fault, Woodville drift, CALIB_SITE change; east table: Bahati failure,
   Victory gap), the openings table, the design-honesty paragraph, one row each in tab:localstatus4; fig:sensorhealth (r_la and B/A by month,
   six sensors, the 0.5 and 0.8 lines) in hh_figures_v2 v0.2 -- title in notation.
2. hh_hourly_join v4: CALIB_SITE = ogeecheeton; PORT GCT coordinate verified and the APPROXIMATE comment removed; channel-A-only and B-only
   sensitivity columns for wv and hh; a missingness-by-wind-sector table per receptor.
3. TL: download the four GeoPI PDFs (ledger item 5) to open_data/gdot/; attach pa_46383 CSVs; name the second road; run the gzip sha1 check.
4. Priority 3 (GPA By-the-Numbers vessel calls / TEU beside the SO2 p99 collapse) is the next analysis item.
5. Full repo review of met/ CSVs and PDFs -> REPO_AUDIT_2026-10-11.md.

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
New (v24): a low-cost sensor's monthly mean is ratioed to the nearest regulatory monitor over its whole record before any of its anomalies
is read; a sustained ratio outside the instrument's documented band is a hardware question, and the months it covers are labelled
unidentified, not null.
New (v25): the two channels of a dual-laser sensor are compared as a ratio, not only by the EPA difference screen, before the sensor is used
as a calibration site or its average is read; a pull script records expected against returned hours, and a partial pull is named as one.
