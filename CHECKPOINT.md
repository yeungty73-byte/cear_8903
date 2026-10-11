# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 10:3x CDT (11:3x ET), chat v1.0.15, v18. Read this first in a new chat; it is the state, not the history.

## v18: heavy-vehicle dose read from the Drakewell daily files (hh_tada_dose.py v0.1)
The 22 Drakewell daily per-direction files were attached in chat and read in the sandbox (19 stations with class data; 10,937 station-weekdays
at Coverage >= 90%; 2024-01-01..2026-10-05). heavy = FHWA 8-13 summed over directions. Tables: met/tada_heavy_monthly_v1.csv,
tada_heavy_yoy_v1.csv, tada_class_share_v1.csv, tada_heavy_window_v1.csv (the last is in this commit; TL regenerates all four).
1. ctrl25 was a high-dose summer on Louisville Rd. 051-0649 heavy per weekday: 233 (15 Jul-31 Aug 2024) -> 355 (2025, x1.52) -> 293 (2026,
   x0.83 vs 2025 and x1.26 vs 2024). Brampton Rd 051-0107 ran the other way: 289 -> 218 (x0.75) -> 268 (x1.23; x0.92 vs 2024). The
   post26-minus-ctrl25 contrasts in the TeX therefore sit on a Louisville dose that fell 17% and a Brampton dose that rose 23%.
2. Winter 2025-26 against winter 2024-25 (Nov-Feb, heavy per weekday): Brampton 0.78 [180 vs 230], US 17 Liberty 179-0018 0.78, Bryan
   029-0103 0.91, Abercorn 0334 0.92, 029-0189 0.95, Louisville 0.96, Jimmy DeLoach 0700 0.97, 1113 1.00, I-516 0129 1.12. There is no
   network-wide heavy-vehicle step in autumn 2025. The deficit is concentrated at Brampton Rd, which lies inside all three receptors' Garden
   City wedges (bearings 342-7 deg, 2.6-6 km), and at US 17; I-516 rose in every window.
3. Classifier events, not traffic: 051-0138 and 051-9216 lose their within-truck F8 share (0.13 -> 0.02) from 2025Q4/2026Q1 while F5/F6 rise;
   051-0649 acquires an F4 share (0.00 -> 0.18) from 2026Q1 (F4 is outside 8-13, so Louisville's heavy series is unaffected). 0138 and 9216
   heavy series are not read across December 2025; 9216's Oct 2026 ratio of 0.42 is the device ramp already on record (speed 51 -> 12-26 mph
   from 2026-09-24).
4. Brampton Rd heavy returns to 2024 levels by Jul-Oct 2026 (x1.13-1.30 vs 2025; x0.88-1.08 vs 2024): the residential-adjacent residual did
   not fall after the opening relative to 2024, which agrees with tab:tadawin's no-step reading.
Reading against the air side: the late-autumn 2025 onset of the Garden City-wedge decline at og/la/wv (v15) has a dose correlate at one
terminal-side arterial (Brampton, -22%) and none network-wide; the SO2 collapse at 1002 has no road-dose counterpart. This is co-timing, not
attribution, and enters the TeX as a remark in the carrier panel with its table rows.
Rule (v18): a dose series is read beside an air series only at stations whose within-truck class shares are stable across the months compared.

## v17: figures script; retraction on the TADA pages
hh_figures_v2.py v0.1 (81404bc). TL's run rendered all three; fig_port_trend v0.1 has overlapping panel titles and a right-axis label that
collides with panel (b) -- v0.1.1 shortens titles and moves labels before the figures enter v7.76. The tada_raw/*/pages Drakewell reports of
2026-10-08 are the 10-07/08 collector captures already ingested (tada_raw_audit_v2.md); no TADA pass is owed on them.

## v16: TeX v7.75 written (build_v775.py + build_v775_edits.json on v7.74)
v7.74 284,719 B -> v7.75 292,173 B (sha1 e72578a8dd20). Remark 'Two-year design'; FEM derivation panel lines 7-9 (trend-not-step with the
2017-2026 envelope; autumn 2025 and the lay-berth hypothesis tested and not supported; conclusion); tab:localstatus3 +3 rows; S4 cell;
bibitem gpalayberth2025. TL commits the TeX, compiles on Overleaf, commits the PDF.

## Reading of 99dd2ff (v15): the lay-berth hypothesis is not supported
| receptor | GCT x post(2025-09-11) | OT x post(2025-09-11) | signed rank GCT / OT (of n fakes) | GCT x post(2026-07-15) with Sept 2025 in |
| og | -0.38 +- 0.24 | +0.14 +- 0.26 | 2 / 18 (20) | -0.15 +- 0.33 |
| wv | -0.26 +- 0.26 | +0.35 +- 0.27 | 4 / 8 (20) | +0.06 +- 0.33 |
| la (T640) | -0.64 +- 0.35 | -0.52 +- 0.29 | 8 / 7 (20) | -1.22 +- 0.60 (69 h) |
| hh | -0.68 +- 0.46 | +0.43 +- 0.56 | 5 / 3 (12) | date-blind |
No OT-bearing increase at L&A; OT positives at wv/og are NE-wedge climatology; GCT onset at the 2025-12-01 fictitious date at og/la/wv; nothing
at the connector date at og/wv under 'both'; Hudson date-blind 2025-09..2026-06. The T640 Dec-Feb/Apr/Jul 2026 months sit inside their
2017-2026 envelope (v13 instrument iii withdrawn). Dated to autumn 2025: the SO2 p99 collapse at 1002 and a one-winter og contrast. S4
withdrawn; S3 open.

## Next
1. TL: python hh_tada_dose.py "<drakewell_dir>\0000*.csv"; commit the four met/ tables and the six fig_* files (after v0.1.1 of the figures
   script lands).
2. v7.76: three figure environments with judgement captions (placebo grid: Hudson's grid stops at 2025-08; T640 grid negative throughout;
   folded panel: 2026 inside the grey band), plus the dose remark in the carrier panel (points 1-4 above, rows from tada_heavy_window_v1).
3. Kait's perimeter streets for the four communities when they arrive; GPA By-the-Numbers monthly vessel calls and TEU as the vessel dose.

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
Before a file is called new, its hash or its prepared-date is checked against the audit record already in the repo.
A dose series is read beside an air series only at stations whose within-truck class shares are stable across the months compared.
