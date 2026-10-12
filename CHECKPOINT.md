# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 20:4x CDT (21:4x ET), chat v1.0.16, v26. Read this first in a new chat; it is the state, not the history.

## v26: GPA hoard CSV'd; channel table read; vessel-dose test run; openings sourced; TeX v7.78 edit set written
State of main at 03e35c1 + this commit. Commits this chat: aadbf94 (east health), 0d00734 (purpleair_pull v0.2 gap accounting; openings
schema), 3097d7a (west health; GeoPI; v25), d527052 (hh_inventory3), 620d520/bc72ec8/115cd82 (openings sourced: GPA release 07-07 'July 16'
revised 08-24 to 'July 15'; Board letting Jan 2022, GPA sponsor; CORE MPO TIP statuses; FreightWaves 07-10 with ~15,000 truck moves/day),
d831f81 (hh_east_channel), TL 8899a76 (east pa files) and cc720f1 (channel table), 6375ce5 (open_data/gpa four CSVs + REFERENCES_GPA.md),
03e35c1 (hh_vessel_dose + two tables).
Channel reading (met/east_channel_health_monthly_v1). Bahati: A and B fall together 2024-05 (A 9-11 -> 2.7, B -> 3.9), RH 42-65% and
temperature in season throughout -> flow fault; A degrades further (B/A 1.5-1.9 in 2024-25, erratic 0.16-9.0 in 2026; A < 1 ug/m3 in 44-88%
of hours from 2025-03); one-month A spike 2026-01. Victory: B pinned 4,000-5,000 in 2022-07..11 and 2025-07..08 with A normal (laser B); the
EPA screen removed those hours; drop the Victory 2025-08 row (n 561, +4.85); B/A 1.15-1.28 from 2025-09, healthy.
Vessel dose (met/vessel_dose_regimes_v1). SO2 at 1002 by month is five regimes: quiet to 2024-08 (share >= MDL 0.11); EPISODE 2024-09..2025-02
(0.32-0.89, p99 to 44.9 ppb); quiet 2025-03..07 (0.03); lay-berth months 2025-08..09 (0.16-0.19); FLOOR from 2025-10 (<= 0.04, p99 <= 3.1).
Ocean Terminal calls by FY 504/451/251/101/158 spread over the FY move the other way (episode in the minimum year, floor in the uptick year);
GCT calls 133-139/month and TEU 460-510k/month flat; corr(share, OT) -0.37, (share, GCT) -0.44, (share, TEU) -0.19, n 30. The v7.75
'secular decline in port-side emissions' is withdrawn in v7.78; the SO2 record is an episode and a step down at 2025-03; the Aug-Sep 2025
bump begins a month before the lay berth's first call. Placing the episode needs the hourly SO2 by sector (so2_did_v2, so2_windows_v2).
Openings (events/openings_v1.csv). Brampton: let 2022-01 (GPA sponsor); announced 2026-07-16 (GPA 07-07; AJOT; DC Velocity), revised by GPA
2026-08-24 to 07-15 = tau, one-day sensitivity; GeoPI 99.62% 'Under Construction'; TIP 'completed and open'. Ocean Terminal truck ramp: WSAV
2026-09-29 (Laurel Smith) 'WILL route trucks' -- future tense; berth complete; yard phase 1 mid-fall 2027; NOT OPEN; no tau_3 before the cut
(Gemini's '2026-09-29 operational' was a misreading). JDP extension 2022-08-25 slug-dated (WTOC), body unread; SR 307 overpass, 16@95,
Grange Rd: TIP 'open to traffic', days owed. Concept report (ledger item 5): GeoPI links dead; open-records request if needed.
TeX v7.78 (build_v778.py on v7.77 299,890 -> 307,049 B, sha1 136e315b6aff; stamp 03e35c1): three remarks after 'Heavy-vehicle dose by month'
(Receptor health; Vessel calls beside the SO2 record; Openings of record), three tab:localstatus4 rows, changelog. Prose rule kept.

## Next
1. TL: git pull; copy hh_preliminary_analysis.tex hh_preliminary_analysis_v777_backup.tex; python build_v778.py; Overleaf compile x2; commit
   the PDF; paste Overfull / Missing / undefined lines. (The built TeX was also delivered in chat as a file.)
2. hh_hourly_join v4: CALIB_SITE = ogeecheeton; PORT GCT coordinate verified and the APPROXIMATE comment removed; channel-A-only and B-only
   columns for wv and hh; missingness-by-wind-sector table per receptor; re-run model/placebo/FEM and diff every met/ table.
3. SO2 episode placement: hourly SO2 at 1002 by KSAV sector and by 1002 on-site sector for 2024-09..2025-02 vs the quiet months, with the
   OT bearing (from 1002: wharf ~ENE) and the GCT bearing separated; HMS smoke days excluded; met/so2_episode_sector_v1.csv.
4. Full repo review of met/ CSVs -> REPO_AUDIT_2026-10-11.md (every table: producer script, TeX citation, status). Still owed since 17:13.
5. Owed from outside: Kait's street list; GPA R002587/R002588; AQS 1002 wind after 2026-08-01 (re-pull November); JDP/SR307/Grange days;
   Dropbox cear_8903 folder contents (drakewell, literature, OpenCourseWare_MIT, sensorreadingweb back/front, dataRequestEML) are now known
   by name from TL's message; drakewell is already reduced in met/tada_*; the others are not analytic inputs.

## v25: west receptors through the v24 health rule; GDOT GeoPI footprint; purpleair_pull v0.2
West health: raw/T640 in band at og 0.78-1.53, wv 1.03-1.58, ty 0.66-1.28, hh 1.11-1.40 (2025-10 dip common). Hudson Hill B/A 0.62-0.64 pre-gap,
0.47-0.52 post-gap, passing the EPA screen 79-100% (|A-B| <= 5 accepted regardless of ratio); CALIB_SITE of hh_hourly_join is suspect ->
Barkjohn basis of record, og the candidate. Woodville B/A 0.93-1.01 (2025) -> 0.81-0.86 (2026-04 on), across tau. Coverage: hh 0.28 (2025-08),
absent 2025-09..2026-06, 0.44 (2026-07); og 0.76 (2025-10); wv 0.89 (2026-08). r_la NaN where the T640 month has < 500 h (2026-09 = 1 h).
AQS CSVs TL attached = the repo's met/aqs_hourly partitions (wind to 2026-08-01, SO2/PM to 2026-09-01). Gap handling audited: join sound
(reindex, 48 h/window, 18 h/day, coverage by month, day bootstrap) but missingness treated as ignorable and PORT GCT still 'APPROXIMATE' in
the code; purpleair_pull v0.1 wrote partial pulls under full-span names (fixed v0.2); Google pull gap-tolerant by weekly schedule only.
GeoPI PI 0006328: 99.62% complete, 'Under Construction', completion date blank; document list CR 2015, L&D 2017 (+affidavit), REVCR 2020,
PIOH; download handler refuses the connector.

## v24: east_* tables read; Bahati fails the health check; Victory gap-bound
Bahati/T640 1.32/1.19/1.06/1.22 (2020-23) -> 0.55/0.29/0.21 (2024-26); ramp 0.96 (2024-03) -> 0.36 (2024-08); below 0.5 for 18 months from
2025-03. Victory/T640 0.84/0.68 (2021-22), 1.49/1.31 (2025-26). Bahati/Victory 1.46 pre-gap, 0.17 post-gap. Bahati delta_loc(lay) -0.05 +-
0.16 and 2025-26 envelope rows unidentified (hardware). Victory dark 2022-08..2025-08; grid degenerate; delta_loc(lay) -0.78 +- 0.42
unidentified; its winter 2025-26 negative port excess matches L&A's negative January port excess every year on record. Multi-winter envelope
test withdrawn.

## v23: Google reconciled; east geometry corrected; hh_east_envelope.py
Google 2026-10-11 pull was the second; September tables agree; Google PM2.5 correlates 0.28-0.59 with raw sensors, 0.85-0.97 with Tybee.
From Bahati the terminal is at 329 deg and the wharf at 342; from Victory 332/349: no east sensor separates OT from GCT; two-source test
withdrawn. hh_east_envelope v0.1 outputs met/east_*_v1. PurpleAir points spent 2026-10-11: 178,416 + 211,512.

## v22 / v21 in one paragraph
Google: 7 points x 720 h weekly ('GAQ pull', Sundays 07:00); OT cell = hh/L&A cell for PM; NO2/CO the only fields with cell structure;
Google is a check, never the arbiter. Priorities: 1 Google forward (done); 2 east-side PurpleAir (closed v24); 3 GPA vessel calls / TEU
beside SO2 (done v26: not the dose); 4 prose pass Section 0 and 7.5 + layout pass; 5 Kait's streets -> ACS denominators; AQS 1002 wind
re-pull in November. Connector pushes text; TL pushes binaries; rebase when rejected.

## v20 and earlier in one paragraph
v7.77 built and compiled (TL d2ffa57); figures v0.1.2; heavy-vehicle dose read (ctrl25 high-dose on Louisville, low on Brampton; winter 2025-26
at 0.78 on Brampton and US 17; 0138/9216 classifier events; Brampton back to 2024 by Jul-Oct 2026); lay-berth hypothesis not supported; T640
2026 months inside their 2017-2026 envelope; S4 withdrawn, S3 open; environment rebuilt (Anaconda 2026.07-1, geo env; SETUP_WINDOWS.md).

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
New (v26): a date offered by a secondary source enters the record only with the URL of the document that states it, and the document is
read for tense; a dose series is placed beside an air series by defining regimes on the air first and reading the dose inside them.
