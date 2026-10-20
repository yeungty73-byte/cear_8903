## READING_NOTES GB -- 2026-10-20 (CEAR v1.0.32, turn 4) -- the data as text: what week 1 of vessel-hours says against NAVCEN and MarineCadastre

Scope disclosure. No new document this turn; the reading is the week-1 vessel-hour table (met/ais_vh_hourly_2023_v2.csv, 7 files, 16,232
vessel-hours) against two sources already in the corpus (NAVCEN Class A intervals; the MarineCadastre dictionary excerpt the other session
added as text_lit/repo/marinecadastre_dictionary_2026-10-20.txt). The radius outputs radius_ais86c and radius_ipr86a landed in the repo
through TL's pushdoc; their Markdown files are under text_lit/graph and are the quotation source for GC onward (the sandbox cannot reach
them this turn; nothing is quoted from them here).

What the table confirms (arithmetic witnesses in ais_week1_gate_stdout.txt).
W1 hotelling cargo vessels report at 18.8 msgs per vessel-hour = one report every 3.19 min, the NAVCEN at-anchor interval; the mode
   assignment therefore agrees with the transponder's own behaviour, independently of the SOG threshold.
W2 transit cargo vessels report at ~47 msgs per vessel-hour, not 360-1800: MarineCadastre keeps one record per vessel per minute, so the
   raw 2-10 s rate is capped at 60 and part-hour presence lowers it further. U1's direction stands (counts are not time) but its magnitude
   in METHOD_NOTES FY (18-90x) is corrected to about 2.5x for these files.
W3 the hour-0 share of vessel-hours is 0.0421 [0.0391, 0.0453]; the v0.1 'hour-0 dip' was an artefact of counting messages at the
   file boundary (the first minute of a file has no prior record to cap against), not of vessel presence.
W4 the frame's hotelling fleet is dominated by class 'other' (55-67 vessel-hours per hour), then tugtow (14-17), then cargo (2-9),
   tanker (0-1), passenger (2-4). 'other' is VesselType blank or 0 and includes pleasure craft and fishing boats moored in the Wilmington
   and Thunderbolt marinas inside the frame; it is not a port-emission class and stays out of the PM link unless the Iphar berth
   inference (GA Q2) reassigns part of it.

Reading queue delta. Unchanged from GA plus: the MarineCadastre data dictionary in full (the record-per-minute rule, the Status coding,
and the TransceiverClass field) before any claim about hotelling at berth versus anchorage is written.
