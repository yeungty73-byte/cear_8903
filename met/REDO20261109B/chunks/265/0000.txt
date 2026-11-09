
## READING_NOTES add DM -- 2026-10-17 (CEAR v1.0.28)

**1. Karner, Eisinger & Niemeier 2010 through hh_reading_graph (lit86a, seeded from the paper's own phrases).**
- 11 pages, 56 nodes, 665 PMI edges; seeded lift: near-road 3.27, uf2 particle 2.60, background 2.56, distance 2.54; local neighbours distance road, edge road, background concentration(s), normalized, decay.
- Only 1 phrase grep-eligible: df_pages <= 0.25 on an 11-page paper admits only phrases on <= 2 pages, so every core phrase fails.  =>  R7 (METHOD_NOTES DW s.4): papers below 30 pages run with --window 80 and --maxdf 0.75.
- Consequence for Q-DK1: the paper's centre of gravity is edge-normalised concentration against distance with background as the floor  =>  the figure grammar of our weekly-cycle result is distance on x, increment on y, background removed (fig:weekend follows it).

**2. Visual grammar of a decision (web).**
- Comparison regions (Biometrical Journal 2019): for two-parameter problems the evidence for a hypothesis is shown as whether the confidence region lies inside the region the hypothesis defines.  =>  fig:femrecon (b) draws S4 as quadrant membership of an interval cross; fig:dose_cone draws the D2 rule as zones of the (T1, T2) plane.
- Eyeballing fallacy (pheatplot note, 2025): overlap of marginal intervals is not a test of a difference.  =>  the v0.1 H_cal bar (receptor interval meets FEM interval) is withdrawn; panel (a) is descriptive.
- Forest plots with prediction intervals (random-effects meta-analysis note, 2012): estimate, interval and the range expected for a new unit are distinct marks.  =>  the PM2.5 panel of fig:weekend carries the detectability band (+-MDI) as a mark distinct from the interval.
