
## READING_NOTES add DM -- 2026-10-17 (CEAR v1.0.28)

**1. Karner, Eisinger & Niemeier 2010 through hh_reading_graph (lit86a, seeded from the paper's own vocabulary).**
- Lift ranking: near-road 3.27, uf2 particle 2.60, background 2.56, distance 2.54; next tier distance-road, uf1, near-road concentrations, edge-of-road concentration, normalized, decay (lift ~1.0).
- Only 1 phrase grep-eligible: the paper has 11 pages, so any phrase on >= 3 pages exceeds maxdf 0.25.  =>  R7 (METHOD_NOTES DW s.5) for short documents.
- Pre-registered quote pull (next run, R7 settings): sentences joining {background, distance, decay} with {PM2.5, NOx, black carbon, UF2} -> the distance-to-background per pollutant class (Q-DK1).

**2. How the two-parameter rules are drawn in the literature (web).**
- Comparison regions for two-parameter problems: a post hoc hypothesis is judged by whether the confidence region lies inside the region the hypothesis defines.  =>  fig:femrecon (b) and fig:dosecone redrawn as planes whose decision rules are shaded regions.
- Eyeballing fallacy: overlap of two marginal intervals does not test their difference.  =>  v0.1 H_cal (receptor interval meets FEM interval) withdrawn; panel (a) descriptive.
- Forest plots with prediction intervals: the reference band belongs behind the estimates, drawn as a field, not a line.  =>  FEM interval as a cream band in fig:femrecon (a).
