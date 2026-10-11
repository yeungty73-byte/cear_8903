# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 12:5x CDT (13:5x ET), chat v1.0.15, v21. Read this first in a new chat; it is the state, not the history.

## v21: from prelim to (faux) thesis -- the plan, the priorities, the division of labour, the Google scope
State. main holds v7.77 built by TL (61c0bd0, rebased onto 118dbbc and this commit); PDF and prelim_log.txt committed; figures v0.1.2.

Chapter skeleton the prelim is growing into (section numbers of v7.77 in brackets):
  1 Purpose and the joint-gain argument [0]; 2 Universe, predicates, state, data provenance [1, 4]; 3 Identification and the placebo discipline
  as a methods chapter -- the Rules below become numbered propositions with the table that forced each one [3, 7.4]; 4 Space-time structure
  and the regional factor [5]; 5 The site model and its two-year design, trend panel, two-source test [7, 7.5, the FEM panel]; 6 The carrier
  side: route choice, assignment, cycle, the Drakewell dose [0 carrier panel, 9 tadawin + dose remark]; 7 What the evidence lets us say,
  which absorbs the screenings as precursors [8]; 8 Requests, clocks, and what each would decide [9]. The figures already carry judgements;
  the chapter captions inherit them.

Priorities, in order of what changes the inference per hour spent:
  1. Google forward collection, scheduled now (hh_airquality_pull.py v0.2, weekly Task Scheduler job 'GAQ pull'): history reaches back 30
     days, so each month not pulled is gone; cost ~35 requests/week against a 10,000/month free tier.
  2. East-side PurpleAir receptors: Bahati 46383 and Victory 113462 pulled back to 2024-06 and added to hh_source_split.py v0.2 as receptors
     downwind of Ocean Terminal under the prevailing westerlies -- the geometry the lay-berth test lacks (all four current receptors sit west
     of the wharf). Reaches back to 2024, so it can re-test 2025-09-11; Google cannot.
  3. GPA By-the-Numbers monthly vessel calls and TEU as the vessel-side dose beside the SO2 p99 collapse at 1002 (the one series dated to
     autumn 2025 that still has no explanation).
  4. Whole-document prose pass, Section 0 and 7.5 first, under the sentence rule; the layout pass (localstatus2 8 pt; empty links 327, 740,
     741, 1116; underfull 975) rides with it.
  5. Kait's perimeter streets -> polygon edges -> ACS denominators via the Census key (hh_census_acs.py); AQS 1002 wind re-pull in November.

Division of labour. The connector pushes text: scripts, TeX, edit sets, CSV tables, CHECKPOINT. PDFs, PNGs and anything binary go through
TL's git. When TL's push is rejected, 'git pull --rebase --autostash && git push' is the fix; attachments reach the sandbox each turn, but the
sandbox itself does not persist between turns, so anything to be kept is pushed or re-attached.

Google's scope, decided. The Air Quality API is a 500 m fusion model that may ingest our own PurpleAir units; on 2026-09-10..10-10 it gave
identical PM2.5 at P, og and hh in 374 of 712 hours. A model that cannot separate neighbouring cells, and that may contain the sensors under
test, cannot be the final arbiter of a sensor-versus-T640 question. Final say stays with the regulatory T640 and the placebo discipline;
Google is the independent regional check (A3) and the NO2/CO series at the cells, collected forward. It is not 'superior'; it is different.

## v20: v7.76 compiled; v7.77 fixes the localstatus overflow; figures v0.1.2
v7.76 log: 0 errors; float overflows at tab:localstatus3 (51 pt, fixed by tab:localstatus4 in v7.77) and tab:localstatus2 (8 pt, open);
empty links at 327/740/741/1116 and an underfull hbox at 975 predate the build. hh_figures_v2.py v0.1.2: panel titles in notation; no
'fictitious' in any figure (the TeX prose keeps the term for placebo opening dates).

## v18-v19 in one paragraph
Drakewell daily files read in the sandbox: ctrl25 was a high-dose summer on Louisville (233 -> 355 -> 293 heavy/weekday) and a low one on
Brampton (289 -> 218 -> 268); winter 2025-26 vs 2024-25 at 0.78 on Brampton and US 17, 0.91-1.00 elsewhere, 1.12 on I-516; 0138/9216 camera
classifier events from 2025Q4 excluded; Brampton back to 2024 by Jul-Oct 2026; co-timing with the air-side autumn-2025 onset, not
attribution. Environment rebuilt (Anaconda 2026.07-1 base, geo env from environment.yml); SETUP_WINDOWS.md in repo.

## v15-v17 in one paragraph
Lay-berth hypothesis tested (hh_source_split.py) and not supported: no OT-bearing increase at the T640 (-0.52 +- 0.29); OT positives at
wv/og are NE-wedge climatology; GCT onset at the 2025-12-01 fictitious date at og/la/wv; nothing at the connector date at og/wv; Hudson
date-blind 2025-09..2026-06. The 2026 T640 months sit inside their 2017-2026 envelope (v13 instrument iii withdrawn). Dated to autumn 2025:
the SO2 p99 collapse at 1002 and a one-winter og contrast. S4 withdrawn; S3 open.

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
New (v21): a source with a rolling window is scheduled before it is analysed; a fused model that may contain the instrument under test is a
check, never the arbiter.
