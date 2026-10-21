## READING_NOTES GP -- 2026-10-21 (CEAR v1.0.33, turn 19) -- the turn-18 run read back: fig:westside is the F10 figure; existing lit86a graphs on Hu et al. 2009 and Karner 2010 (existing outputs, not fresh runs)

D10 failure recorded first: the inventory already held text_lit\repo\literature\2010 Near-roadway air quality ... .txt (65 KB, full text), a lit86a graph
run and a trap86b run on Karner, and terms/bigrams files; the turn-18 excerpt (kar86a) duplicated work the index would have shown. The pdf2txt command in
the turn-18 cmd block was also wrong: hh_pdf2txt.py is a batch indexer with no positional arguments; it re-indexed everything and 'kept' the Karner text.
The excerpt stays as a page-marked reading aid; kar86b (full text) is the run of record, in the cmd block below with --maxdf 1.0.
Fig listing (fig10_candidates_stdout.txt): 22 figure environments; the only annual/yearly caption is fig:westside at line 1958 ("Annual mean PM2.5 at
the west-side regulatory monitors, 1999--2026 (AQS 0017, 0091, 1002 FRM, 1002 T640), one mark per series-year"); ordinal 10 is fig:so2cp (monthly p99 of
hourly SO2), which aggregates hour -> month, not -> year. The contradiction therefore lives in fig:westside; fig:so2cp needs the monthly-aggregation
version of the same rule (F10 at month grain: between-month share printed; the p99 of an hourly series is a within-month statistic, admissible as such).
Hu et al. 2009 lit86a graph, read from the existing nodes file: seeds were wind, distance, upwind, downwind -- the book's global hubs -- so lift collapsed
(wind 4.3 is the only seed above 3) and every node has grep_ok = False under --maxdf 0.25 on a 9-page paper (df_pages 0.44-1.0 for all hubs). That run
was uninformative by construction and is to be redone with --maxdf 1.0 and seeds pre-sunrise; wide area; background levels; ultrafine; winter season,
which the nodes table shows as the paper's own neighbourhood (pre-sunrise 80 sentences, 8 pages; wide area 10 sentences; winter season 15 sentences).
AIS 2023 transit under F10 (scale_decomp_ais_transit_stdout.txt): n 312, skew 0.08 on the identity scale, log skew -1.64 -> identity scale chosen;
variance shares month-in-year 0.468, week-in-month 0.173, day-in-week 0.360; year share 0.000 because one year only (trivially; F10b needs >= 2 years).
The month share near one half is the S2 two-peak structure of GL in another form: for daily vessel-hours the season carries half the variance, so any
vessel term in a PM model that omits the second harmonic is confounded by construction -- the GL rule confirmed from the decomposition side.
