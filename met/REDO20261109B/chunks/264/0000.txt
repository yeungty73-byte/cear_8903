
## READING_NOTES add DL -- 2026-10-17 (CEAR v1.0.28)

**1. hh_reading_graph.py v0.5.4, examined from source (the house tool, not a paper).**
- Graph: positive-PMI phrase co-occurrence within sentences; seeded (personalised) PageRank; ranking by lift := PR_seeded / PR_global, minlift 1.2; grep_ok := df_pages <= 0.25 AND n_sent >= 3.
- Units split on '=== p.N ==='  =>  the v0.1 key-phrase cache (form feeds) entered the graph as one page  =>  df_pages = 1 for every phrase  =>  nothing grep-eligible. Repaired by patch_kp_v02.
- Candidates: --auto terms file OR --terms list; seeds must occur in the text.  =>  pipeline: hh_corpus_keyphrase (document vocabulary, G2 against the corpus) -> --terms; SEEDPAT (project questions) intersected with that vocabulary -> --seed; lift ranks the seed neighbourhood in the experts' own phrasing; quotes are then pulled by PMI-edge distance from the seed.

**2. Weekly cycle as an exogenous traffic instrument (web).**
- Beijing, GAM with annual, monthly and weekly cycles plus non-linear meteorology: Saturday about -4 % PM2.5 and -3 % NO2 against weekdays; Sunday PM2.5 about +5 %, NO2 unchanged.
- Andalusia 2003-2008, 43 stations: weekend reductions mostly in NO, NO2, PM10 at urban stations; low or null at industrial and rural stations.
- UK lockdown: traffic's contribution to PM2.5 modest.
- Maryland I-95 near-road site, April 2020: passenger cars -60 %, combination-unit trucks only -8.6 %, single-unit -21 %.

**Consequences (implemented in hh_weekend_contrast.py v0.1).**
- (W1) A weekday-weekend contrast in the receptor-minus-Tybee excess identifies a freight-tracking component iff the heavy-class weekend drop is real at the counted stations  =>  r_H is measured from Drakewell, never assumed (trucks are the least elastic class).
- (W2) PM2.5 weekly effects are small and sign-unstable  =>  NO2 runs beside PM2.5; a PM2.5 NOT-DETECTED is interpreted against the NO2 row.
- (W3) Meteorology confounds the weekly cycle only through calendar alignment  =>  adjustment by month fixed effects + log wind speed, raw shown beside.
