
## METHOD_NOTES add DM (2026-10-16, CEAR v1.0.27) — line-source weight implemented; rule for the weighted D2 rerun; assumption register v4 entries

### 1. New tool: hh_linesource_weight.py v0.1
Exact (numerical) finite-line Gaussian integral, HV (Venkatram–Horst Eq. 10–11) and LE (Calder–Esplin Eq. 5) per receptor–segment–hour; Briggs urban σ by Pasquill class; wind FROM direction converted to heading; θ measured from the road normal that points at the receptor; |θ| ≥ 89° excluded; segments ≤ 250 m. Selftest reproduces the paper's four checks (READING_NOTES DE). Output met/hh_linesource_weight_hourly_v1.csv with w_exact, w_hv, w_le, arrived.

### 2. Inputs it needs from Tim's machine
hh_hourly_v2.csv (wind: --wdcol, --wscol; class: --classcol pg_class), met/route_lines_by_station_v2.jsonl, and a receptor coordinate file with columns site, lon, lat (--receptors; check met/receptor_polygon_geometry_v1.csv or met/hh_source_geometry_v1.csv — the script stops with a message if the columns are not there).

### 3. Pre-registered rule (also in the TeX panel)
Refit D2 with X̃ in place of the cone indicator, 3-day calendar blocks, both port-free cells (wv–510649, hh–510649) and og for contrast:
- Pr(β_X̃ > 0) > 0.95 at either port-free cell AND the upwind–downwind contrast excludes zero → foundation: refuted → established as a dose at that cell.
- β_X̃ > 0 without a direction contrast → timing only (as now).
- Neither → refutation stands, with the stronger test on record.
Convective hours (class A–B) are a sensitivity split, not part of the primary rule (paper Fig. 6).

### 4. Model-assumption obligations (assumption register v4 rows to add)
| assumption | check | action if violated |
|---|---|---|
| Gaussian crosswind profile | literature (paper); no local test possible | state as modelling choice |
| steady wind within hour | KSAV vs 1002 hourly σ_θ (tab:windaudit); hours with σ_θ > 22.5° (class A) handled as above | drop hour |
| ground-level source and receptor | sensors at 2–4 m; roads at grade | none needed |
| Briggs urban curves | class from hour's Pasquill estimate; AERMET-lite roughness z₀ | sensitivity: rural curves |
| no removal over 1–6 km | conversion ≤ 0.8 %, deposition ≈ 5 % (8.4.5) | none needed |
| X_r/L inside tested range | segments ≤ 250 m; exact integral | HV reported beside, not used |

### 5. Directive audit for this turn
1 reading: done from text (DE). 2 native analytics: selftest only; the hourly run needs Tim's files (script handed over). 3 syntactic proof: new SIGNPOST panel. 4–5 prose rules: panel is line-per-claim; no banned tokens introduced. 6 figures: none new. 7 contrast: cone indicator vs dose weight will be drawn side by side after the run. 8 pre-registration: §3. 9 pushed natively. Colours: complementary-pair rule applies to the next figure (cone vs weight), noted for its design.
