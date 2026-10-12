# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 21:4x CDT (22:4x ET), chat v1.0.17, v28. Read this first in a new chat; it is the state, not the history.

## v28: chat v1.0.17 opens; v7.79 and fig_met_equivalence are written but NOT yet run by TL; SO2 episode-by-sector script written
Repo head at open: 705113c (connector). TL's last commit is f0aa2a4 (join v4 run). The 705113c commit MESSAGE announced 'CHECKPOINT v28'
but this file still read v27 at open -- the checkpoint write did not land in that push. This section is the v28 of record.
Commit 54f0395 (this chat) wrote placeholder strings into this file and into hh_so2_episode_sector.py by a connector-call error; the
following commit overwrites both with the real content. Nothing of TL's was touched.
Pending on TL's machine, in order (nothing analytic can be read until these run):
  (a) git pull --ff-only; python build_v779.py  -> expects 'v7.78 307,049 -> v7.79 308,802 chars sha1 6914fb157391'; if it asserts, paste the anchor line.
  (b) python hh_fig_met_equivalence.py  -> fig_met_equivalence.pdf/.png (the file the TeX has referenced since v7.73 without a file).
  (c) Overleaf compile x2; git add hh_preliminary_analysis.tex hh_preliminary_analysis_v778_backup.tex cear_8903_prelim.pdf prelim_log.txt
      fig_met_equivalence.pdf fig_met_equivalence.png; paste Overfull / Missing / undefined / Float too large lines.
  (d) python hh_so2_episode_sector.py > so2_sector_stdout.txt; git add met/so2_episode_*_v1.csv; paste the stdout.
hh_so2_episode_sector.py v0.1: hourly 42401 at 1002 partitioned by regime (quiet_pre 2024-01..08, episode 2024-09..2025-02,
quiet_post 2025-03..07, layberth 2025-08..09, floor 2025-10..) x wind source (1002 on-site; KSAV shifted back one hour per the TIMING
finding) x class {GCT 342.3 +-30, OT 85.3 +-30, calm, other} and x 30-deg sector; episode-minus-quiet_pre difference in share >= MDL with
a 2000-rep day-block bootstrap (seed 8905); episode diurnal and weekday/weekend split by class; site 0021 by regime as the regional
comparator. HMS smoke dates are excluded only where events/hms_smoke_flags.csv lists them -- that file covers 2025-26 dates, so the
episode months carry none and the table records n_smoke_excluded_h. Selftest injects an OT-sector-only episode and recovers it on both
wind sources with the other classes flat. The connector cannot read the .csv.gz partitions (binary), so TL runs it.
Reading rule for the output (also in the script header): the episode is placed on a bearing only if that class's share rises above its
own quiet level by more than the interval AND the other classes do not; a rise in every class including calm is regional or in-situ.
Three outcomes and what each does to the TeX: OT-only rise -> the episode is a wharf-side event during the Ocean Terminal renovation
(marine construction / a berth user), consistent with the vessel-dose remark and dated 2024-09; GCT-only rise -> a terminal-side source,
and the heavy-vehicle dose months 2024-09..2025-02 are re-read beside it; all-class rise with 0021 flat -> in-situ or very local (the
monitor's own surroundings), and so2_qualifier_audit_v1 is re-read for that span; all-class rise with 0021 rising -> regional.

## Next (v28)
1. TL block (a)-(d) above. 2. Read so2_episode_* -> one 'Placing the episode' remark under 8.3 in v7.80 (TOC_v8_PLAN), with its met rows.
3. hh_model.py --channel a|b for wv and hh (met/hh_model_channel_v1.csv). 4. v7.80 restructure per TOC_v8_PLAN (headers 8.1-8.6; moves only).
5. Repo audit of met/ -> REPO_AUDIT_2026-10-11.md (fresh chat). 6. Owed from outside unchanged: Kait's streets; GPA R002587/R002588;
AQS 1002 wind after 2026-08-01 (re-pull November); JDP/SR307/Grange days.

## Rules added in v28
A connector commit message that announces a checkpoint is not the checkpoint; the file is re-read after the push and the version line is
what counts. A connector push is read back before it is reported. The prose rule is extended (TOC_v8_PLAN.md s.'The prose rule,
extended'): no fragments; the listed filler words do not appear; a relation between defined objects is written as a formal line inside the
SIGNPOST frame; a figure title is notation and its caption ends in a judgement line; every number has a met/ row and every date an
events/ row with a URL. Git-block convention: every TeX block adds the compiled cear_8903_prelim.pdf and prelim_log.txt, and the log lines
are pasted back.

## v27: join v4 run and read (TL f0aa2a4); missingness is not ignorable at two receptors
TeX v7.78 is on main (TL 80563b7, built byte-for-byte: 299,890 -> 307,049, sha1 136e315b6aff; PDF committed). patch_join_v4.py (6eb3b53)
applied cleanly; model, placebo and FEM re-run; nine files changed.
Model table. The fc output compares the 13-month hh_model_v2.csv (n 11,196, og tybee -0.72 +- 0.30) with the 24-month one (n 19,567,
og tybee -0.664 +- 0.270); the n change is the pre-period doubling already in the repo join, not v4. On the Barkjohn basis of record v4
changes nothing: og tybee -0.664 +- 0.270 equals hh_model_ym's calendar-month row (-0.66 +- 0.27). The 'loo' column is the only one that
moves (local correction now fit on Ogeecheeton): og -0.56 +- 0.17, wv -0.09 +- 0.16, hh -0.32 +- 0.28. Pooled mu: none -0.69 [-1.60, 0.24],
tybee -0.51 [-1.25, 0.20], loo -0.32 [-1.02, 0.37]; P(mu<0) 0.95/0.95/0.90. These are the two-year numbers and supersede the 13-month ones
wherever tab:model is cited.
Missingness by sector (met/hh_missing_by_sector_v1.csv; share of hours with no valid PM, port-sector vs other-sector, per window):
Ogeecheeton 0.000/0.000 in every window -- complete. Woodville ctrl25 0.057 (port) vs 0.283 (other): the comparison window's non-port cell is
missing 28% of its hours while the port cell is nearly whole, so the ctrl25 baseline for Woodville is selected; pre26 0.000/0.002; post26
0.027/0.059. Hudson Hill ctrl25 0.788/0.660, pre26 1.000/1.000 (date-blind), post26 0.307/0.167: a port-sector excess of missing hours in
both usable windows. Reading: every Hudson Hill contrast and Woodville's ctrl25-based contrast carry a selection term and are labelled
'missingness non-ignorable', not read; Woodville on the pre26 baseline is the one Woodville contrast without it; Ogeecheeton is unaffected.
The DiD rows in hh_prepost_v2 and the tab:model rows for hh keep their numbers and gain the label.
Single-channel series pm25a_/pm25b_ are now in hh_hourly_v2.csv for the wv and hh refits (not yet run).

## Next (v27, superseded by v28 above)
1. v7.79: one sentence in the Reading paragraph and one tab:localstatus4 row for the missingness table; the tab:model caption names the
   24-month basis; 'loo' column restated on Ogeecheeton. Small edit set, build_v779.
2. hh_model.py --channel a|b for wv and hh on pm25a_/pm25b_ (same fit core); met/hh_model_channel_v1.csv; if the wv post26 interaction
   differs by channel beyond its SE, Woodville is labelled like Hudson Hill.
3. SO2 episode placement: hourly SO2 at 1002 by KSAV sector and by 1002 on-site sector for 2024-09..2025-02 vs the quiet months, OT and GCT
   bearings separated, HMS smoke days excluded; met/so2_episode_sector_v1.csv.
4. Full repo review of met/ CSVs -> REPO_AUDIT_2026-10-11.md. Fresh chat, this file first.
5. Owed from outside: Kait's street list; GPA R002587/R002588; AQS 1002 wind after 2026-08-01 (re-pull November); JDP/SR307/Grange days.

## v26: GPA hoard CSV'd; channel table read; vessel-dose test run; openings sourced; TeX v7.78 edit set written
Commits this chat: aadbf94 (east health), 0d00734 (purpleair_pull v0.2; openings schema), 3097d7a (west health; GeoPI; v25), d527052
(hh_inventory3), 620d520/bc72ec8/115cd82 (openings sourced), d831f81 (hh_east_channel), TL 8899a76 and cc720f1, 6375ce5 (open_data/gpa),
03e35c1 (hh_vessel_dose), 6159a54 (v7.78 edit set), TL 80563b7 (v7.78), 6eb3b53 (patch_join_v4), TL f0aa2a4 (join v4 run).
Channel reading: Bahati flow fault from 2024-05 (both channels, RH 42-65% and T in season), A degrading further; Victory laser-B pinned
2022-07..11 and 2025-07..08, screen removed those hours, drop Victory 2025-08; healthy from 2025-09.
Vessel dose: SO2 at 1002 is five regimes (quiet; EPISODE 2024-09..2025-02 share 0.32-0.89, p99 44.9; quiet; lay-berth months 0.16-0.19;
FLOOR from 2025-10 <= 0.04); OT calls 504/451/251/101/158 by FY move the other way; corr(share, OT) -0.37, GCT -0.44, TEU -0.19, n 30; the
v7.75 'secular decline' phrase withdrawn in v7.78.
Openings: Brampton let 2022-01 (GPA sponsor); announced 07-16, revised by GPA 08-24 to 07-15 = tau; OT truck ramp 'WILL route' on 2026-09-29
(WSAV), not open, no tau_3; JDP extension 2022-08-25 slug-dated; SR 307 overpass / 16@95 / Grange 'open to traffic' in the TIP, days owed.

## v25: west receptors through the v24 health rule; GDOT GeoPI footprint; purpleair_pull v0.2
West health: raw/T640 in band at og 0.78-1.53, wv 1.03-1.58, ty 0.66-1.28, hh 1.11-1.40. Hudson Hill B/A 0.62-0.64 pre-gap, 0.47-0.52
post-gap, passing the EPA screen 79-100%; Woodville B/A 0.93-1.01 -> 0.81-0.86 from 2026-04. AQS CSVs attached = repo partitions. Gap handling
audited; purpleair_pull v0.1 partial-pull bug fixed in v0.2. GeoPI PI 0006328 99.62% 'Under Construction'; document links dead.

## v24: east_* tables read; Bahati fails the health check; Victory gap-bound
Bahati/T640 1.32/1.19/1.06/1.22 (2020-23) -> 0.55/0.29/0.21; below 0.5 from 2025-03. Victory dark 2022-08..2025-08; grid degenerate;
interactions unidentified; its winter negative port excess is L&A's January climatology. Multi-winter envelope test withdrawn.

## v23 / v22 / v21 in one paragraph
Google reconciled (regional surface; check, never arbiter; weekly pull). East geometry: no east sensor separates OT from GCT. hh_east_envelope
v0.1 -> met/east_*. Priorities 1-3 done or closed; 4 prose pass Section 0 and 7.5 + layout; 5 Kait's streets -> ACS denominators; AQS 1002
wind re-pull November. Connector pushes text; TL pushes binaries; rebase when rejected.

## v20 and earlier in one paragraph
v7.77 built and compiled (TL d2ffa57); figures v0.1.2; heavy-vehicle dose read; lay-berth hypothesis not supported; T640 2026 months inside
their envelope; S4 withdrawn, S3 open; environment rebuilt (SETUP_WINDOWS.md).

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
New (v27): a sector contrast is read only after the share of missing hours is tabulated by sector and window; a cell whose missing share
differs from its comparison cell by more than a few points carries a selection term and the contrast is labelled, not read.
A before/after diff is attributed to a change only when the two files differ in that change alone; a diff that spans two changes is split.
New (v28): a connector commit message that announces a checkpoint is not the checkpoint; the file is re-read after the push, and a push is
read back before it is reported. The extended prose rule and the git-block convention in TOC_v8_PLAN.md bind from v7.80.
