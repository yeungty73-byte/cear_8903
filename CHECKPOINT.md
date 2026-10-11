# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 17:0x CDT (18:0x ET), chat v1.0.15, v22. Read this first in a new chat; it is the state, not the history.

## v22: first Google forward pull read (met/gaq_resolution_7pt_v1.csv)
hh_airquality_pull.py v0.2.1 ran clean: 7 points x 720 h, 2026-09-11T18Z..2026-10-11T17Z, 35 requests (dda3e2c; the weekly Task Scheduler job
'GAQ pull' is set for Sundays 07:00 with the key in HKCU). Resolution across the 7 points per hour:
- PM: the Ocean Terminal cell IS the Hudson Hill / L&A cell for the fusion model. PM10 identical OT-LA and OT-hh in 97.5% of hours, PM2.5 in
  74%, O3 in 64-70%; SO2 is 0.19-0.20 ppb at every west-side point and 0.28 at Tybee, with no wharf or terminal term. Google adds nothing to
  the lay-berth test and cannot adjudicate a sensor-vs-T640 question; v21's verdict stands.
- NO2 and CO are the only fields with cell-level structure (7 distinct values in 56% and 94% of hours). The NO2 field carries a +3.7 ppb
  feature at the L&A cell against hh, P and OT 1 km away, with no NO2 monitor in the county: a road-link term of the model (I-516 / W Bay).
  Woodville's cell runs +1.8 ug/m3 PM2.5 and +4.0 PM10 above L&A with 77% non-identical hours -- the one PM cell with a term of its own.
- Owed: compare the Cloud Console 'Air Quality Usage' count for 2026-10-11 with 35 (the cost model's one empirical check).

## v21: from prelim to (faux) thesis -- the plan, the priorities, the division of labour, the Google scope
Chapter skeleton: 1 Purpose and joint gain [0]; 2 Universe, predicates, state, provenance [1, 4]; 3 Identification and the placebo discipline as
a methods chapter (the Rules become numbered propositions with the table that forced each) [3, 7.4]; 4 Space-time structure and the regional
factor [5]; 5 Site model, two-year design, trend panel, two-source test [7, 7.5, FEM panel]; 6 Carrier side and the Drakewell dose [0 carrier
panel, 9]; 7 What the evidence lets us say, absorbing the screenings as precursors [8]; 8 Requests, clocks, what each decides [9].
Priorities: 1 Google forward collection (done, scheduled); 2 east-side PurpleAir receptors Bahati 46383 and Victory 113462 pulled to 2024-06
and added to hh_source_split.py v0.2 as receptors downwind of Ocean Terminal under the prevailing westerlies; 3 GPA By-the-Numbers vessel
calls / TEU as the vessel-side dose beside the SO2 p99 collapse; 4 prose pass Section 0 and 7.5 with the layout pass (localstatus2 8 pt;
empty links 327/740/741/1116; underfull 975); 5 Kait's streets -> polygon edges -> ACS denominators; AQS 1002 wind re-pull in November.
Division of labour: the connector pushes text (scripts, TeX, edit sets, CSV tables, CHECKPOINT); PDFs, PNGs and binaries go through TL's git;
'git pull --rebase --autostash && git push' when TL's push is rejected; the sandbox does not persist between turns. Google: a fusion model that
may contain the instrument under test is a check, never the arbiter; final say stays with the T640 and the placebo discipline.

## Next: east-side PurpleAir (priority 2)
purpleair_pull.py writes C:\Users\TimothyLeung\purpleair\pa_<id>_<start>_<end>.csv (time_stamp, pm2.5_cf_1_a/b, pm2.5_atm_a/b, humidity_a,
temperature_a, time_utc, sensor_index) and purpleair\sensors_chatham.csv (sensor_index, name, latitude, longitude, date_created, last_seen).
TL: dry run, then --go --ids 46383,113462 --start 2024-06-01 --end 2026-10-11; attach the two pa_*.csv, sensors_chatham.csv and
hh_hourly_join.py (so v0.2 applies the same A/B screen and raw basis as the join). hh_source_split.py v0.2 then adds the two sensors as
receptors with their own GCT and OT wedges from sensors_chatham coordinates, same fit core, same grid.

## v20 and earlier in one paragraph
v7.77 built and compiled (TL d2ffa57): three figures with judgement captions (titles in notation, v0.1.2), heavy-vehicle dose remark,
tab:localstatus4; the Drakewell dose read (ctrl25 high-dose summer on Louisville, low on Brampton; winter 2025-26 at 0.78 on Brampton and US 17;
0138/9216 classifier events; Brampton back to 2024 by Jul-Oct 2026; co-timing not attribution); lay-berth hypothesis tested and not supported;
T640 2026 months inside their 2017-2026 envelope; dated to autumn 2025: the SO2 p99 collapse at 1002 and a one-winter og contrast; S4
withdrawn, S3 open; environment rebuilt (Anaconda 2026.07-1 base at C:\ProgramData\anaconda3, geo env; SETUP_WINDOWS.md).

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
New (v22): a modelled surface is admitted at a point only after its cell is shown to differ from the neighbouring cells it is compared with.
