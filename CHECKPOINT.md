# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 09:0x CDT (10:0x ET), chat v1.0.15, v14. Read this first in a new chat; it is the state, not the history.

## What v1.0.15 opened on
main = 6067a74 (CHECKPOINT v13). v13 withdrew v12's secular-decline reading, dated a change in port-sector air to autumn 2025 on three
instruments, and named the Ocean Terminal lay berth (first vessel 2025-09-11 19:00 ET) as the hypothesis of record. This chat wrote the test
it asked for. The sandbox wiped twice between writing and pushing; the pushed file is a byte-identical rewrite, re-compiled and re-selftested.

## hh_source_split.py v0.1 (this commit; tables are TL's run)
Two sources, two dates, one fit core (gamma = ym, xi = Tybee, CR1 day clusters, KSAV aligned wind).
- Sources: GCT (32.1300, -81.1450) and Ocean Terminal at the UN/LOCODE OCT terminal point (32.0925, -81.1053); --ot-alt refits with
  (32.0893, -81.1042). Geometry (met/hh_source_geometry_v1.csv): hudson is 1.5 km from OT at bearing 83, la 2.4 km at 85, woodville 3.5 km at 83,
  ogeecheeton 4.5 km at 31. The GCT and OT wedges are disjoint at hh/la/wv (separation 86-110 deg) and overlap by 19 deg at og; an overlapping
  hour goes to the nearer bearing, so the labels are disjoint by construction.
- Specifications: 'lay' (GCT x post1, OT x post1; post1 = 2025-09-11 19:00 ET), 'conn' (GCT x post2, OT x post2; post2 = 2026-07-15; the
  hh_model_ym estimand plus its OT twin) and 'both' (all four). Placebo grid of first-of-month dates 2024-09..2026-04 under 'lay' on
  pre-connector data, both sectors kept; signed ranks (OT: fakes >= true; GCT: fakes <= true). Monthly GCT- and OT-sector excess per receptor.
- Design correction found by the selftest: the 30-degree met-cell bins straddle the 60-degree source wedges, so they absorb the wedge main
  effect only in part, and the omitted part biases the interaction toward zero (injected -0.8 came back as -0.3 to -0.5). The script enters
  GCT_s and OT_s main effects explicitly; with them the selftest recovers -0.81/-0.75 for -0.8 and +1.04 for +1.0, and the connector-date
  interactions stay inside +-0.5 of zero when nothing is injected there. hh_model.py and hh_model_ym.py do NOT carry an explicit Port_s main
  effect. The 'conn' rows of met/hh_source_split_v1.csv are therefore the first tab:model-type estimates with the main effect in; read them
  against met/hh_model_ym_v1.csv (ym rows) before anything else. If they differ materially, tab:model moves toward the 'conn' row and the
  rule below is added to hh_model.py.
- Grid caveat: a fictitious date one or two months either side of a true step inherits most of it; rank 2-3 is what a real step looks like.
Reading rule (header of the script): supported only if under 'lay' OT x post1 > 0 and GCT x post1 < 0 at hh/la/wv, the true date ranks at
the top of its grid in the predicted direction for both sectors, and nothing remains at post2 under 'both'. Any one failing is reported as such.

## Outputs expected from TL's run
met/hh_source_geometry_v1.csv, met/hh_source_split_v1.csv, met/hh_source_split_grid_v1.csv, met/hh_source_split_grid_summary_v1.csv,
met/hh_source_sector_monthly_v1.csv (+ _otalt twins if --ot-alt is run). Runtime on the sandbox synthetic (3 receptors, 20k h) was ~50 s;
the real join with four receptors and 20 grid dates should be a few minutes.

## Noticed, not read
Project files now hold tada_raw/000000519216/pages/: Drakewell C2 Multi-Day Class and Volume reports for 051-9216 (SR404 Spur WB to I-16,
camera), 1-5 October 2026, prepared 2026-10-08 (first fruit of Rodney's receptiveness). Not in the repo, not in tada_raw_audit_v2.md. It is a
five-day, one-lane, 15-bin class table (F1-F15 + invalid); daily totals 10,508-13,474; F2+F3 dominate, F9 (5-axle) 41-255/day. Owner: the
TADA pass, after the source split is read. Kait's perimeter streets for the four communities still to come.

## State of the TeX
hh_preliminary_analysis.tex is v7.74 (284,719 B); PDF compiles on Overleaf (local MiKTeX lacks tocloft.sty). v7.75 waits on the source-split
read: tab:model two-year column; placebo-grid table; the trend panel; the autumn-2025 change and the lay-berth hypothesis in S10 with its
date and its test; SO2 p99 series; the sensor delta described as a thirteen-month artefact. Every number has a met/ row. Complete sentences.

## Still owed
hh_figures_v2.py into the repo (fig_femrecon, fig_placebo_grid, fig_port_trend, and now fig_source_split: the two wedges on the map and the
two monthly excess series). AQS 1002 wind re-pull in November. GPA By-the-Numbers monthly vessel calls and TEU as the dose series.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand. An unidentified estimate is reported as unidentified, never as a null. A regulatory series
that changes character across a year boundary is a data-quality question first. State each hourly source's label convention before joining.
A placebo grid is read in both directions; a rank-1 true date on a trending grid is the end of a trend, not a step; and a change that
precedes the treatment date on several instruments is dated to its own onset, then explained, before any treatment effect is claimed.
New text is written in complete sentences; notation may serve as predicate, fragments may not.
New (v14): a sector interaction is never fitted without its sector main effect in the same design; met-cell bins do not substitute for it.
