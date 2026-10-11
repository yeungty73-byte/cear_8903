# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 12:3x CDT (13:3x ET), chat v1.0.15, v20. Read this first in a new chat; it is the state, not the history.

## v20: v7.76 compiled on Overleaf; v7.77 fixes the localstatus overflow; figures v0.1.2
TL built and compiled v7.76 (38 pages). Log: 0 errors; 'Float too large for page by 51.4 pt' at tab:localstatus3 (its four 10-11 rows pushed
the [tp] table past a page) and by 8.1 pt at tab:localstatus2; 'Suppressing empty link' at lines 327, 740, 741, 1116 and an underfull hbox at
975, all of which predate this build. v7.77 (build_v777 on v7.76, 298,695 -> 299,890 B, sha1 3e7f40918ae2) moves the four rows to a new
tab:localstatus4 'Local computations of 2026-10-11'; title v7.77, stamp e23a20a. hh_figures_v2.py v0.1.2 writes every panel title in notation
(a_wedge - a_rest; d(tau'), tau' < 2026-07-15; q_0.99; Pr(SO2 >= MDL)) and the word 'fictitious' no longer appears in a figure -- TL's second-row
titles in fig_source_split ran together at v0.1.1. The TeX prose keeps 'fictitious opening date' as the document's term since v7.74.

## v19: figures and dose tables committed; environment rebuilt
TL's run of hh_figures_v2.py and hh_tada_dose.py committed the six fig_* files and the five tada_* tables (4aaa292); window and coordinate
tables reproduced the sandbox byte for byte. Anaconda rebuilt (2026.07-1, Python 3.14 base) with the geo env from environment.yml (pandas
3.0.6, geopandas 1.2.0); all four selftests pass; SETUP_WINDOWS.md, environment.yml, requirements.txt in the repo (d31daf5).

## v18: heavy-vehicle dose read from the Drakewell daily files (hh_tada_dose.py)
ctrl25 was a high-dose summer on Louisville Rd (233 -> 355 -> 293 heavy/weekday, 2024/25/26) and a low one on Brampton Rd (289 -> 218 -> 268).
Winter 2025-26 vs 2024-25: Brampton 0.78, US 17 Liberty 0.78, 029-0103 0.91, Abercorn 0.92, 029-0189 0.95, Louisville 0.96, JDP 0.97,
Grange 1.00, I-516 1.12 -- no network-wide step in autumn 2025; Brampton sits inside all four receptors' Garden City wedges. 051-0138 and
051-9216 (camera sites) lose their within-truck F8 share 0.13 -> 0.02 from 2025Q4/2026Q1: classifier events, not read. Brampton returns to
2024 levels by Jul-Oct 2026. Co-timing with the air-side autumn-2025 onset is recorded as co-timing, not attribution.

## v15-v17 in one paragraph
The Ocean Terminal lay-berth hypothesis is tested (hh_source_split.py) and not supported: no OT-bearing increase at the T640 (-0.52 +- 0.29),
OT positives at wv/og are NE-wedge climatology, the GCT onset is at the 2025-12-01 fictitious date at og/la/wv, nothing remains at the
connector date at og/wv, Hudson is date-blind 2025-09..2026-06. The 2026 T640 months sit inside their 2017-2026 envelope, so v13's instrument
(iii) is withdrawn; what is dated to autumn 2025 is the SO2 p99 collapse at 1002 and a one-winter og contrast. S4 withdrawn; S3 open. The
tada_raw/*/pages of 2026-10-08 were already ingested (retraction of v14-v16's 'noticed, not read').

## Next
1. TL: regenerate figures (v0.1.2), build v7.77, commit TeX + figures, Overleaf compile, commit PDF, paste log.
2. Layout pass: tab:localstatus2 8 pt overflow; empty links at 327, 740, 741, 1116; underfull hbox at 975.
3. Whole-document prose pass over the older text (Section 0 and 7.5 first), as its own commit, under the sentence rule.
4. Kait's perimeter streets for the four communities (polygon edges, EJ denominators); GPA By-the-Numbers monthly vessel calls and TEU as
   the vessel-side dose; AQS 1002 wind re-pull in November.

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
New (v20): a figure title is notation, not a sentence; the sentence belongs in the caption.
