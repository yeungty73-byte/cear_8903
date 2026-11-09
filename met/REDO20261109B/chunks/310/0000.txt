## READING_NOTES FY -- 2026-10-20 (CEAR v1.0.32, turn 1) -- AIS reporting physics, EPA time-in-mode, AQS daily-summary multiplicity

Scope disclosure. Three primary sources were retrieved this turn and combined into one four-page corpus
(text_lit/repo/ais_aqs_sources_2026-10-20.txt); hh_reading_graph.py v0.5.4 ran natively on it (tag ais86a), then v0.5.5
after patch_graph_v055.py (graph_ais86b_stdout.txt). The corpus is a transcription of the retrieved pages, not the full documents; page
numbers are corpus pages. No book in text_lit/dbx_met was opened this turn.

Sources (APA).
U.S. Coast Guard Navigation Center. (n.d.). *Class A AIS position report (Messages 1, 2, and 3)*. https://www.navcen.uscg.gov/ais-class-a-reports
U.S. Environmental Protection Agency. (2022, April). *Port emissions inventory guidance: Methodologies for estimating port-related and goods movement mobile source emissions* (EPA-420-B-22-011). https://www.epa.gov/state-and-local-transportation/port-emissions-inventory-guidance
U.S. Environmental Protection Agency. (n.d.). *Air Quality System (AQS) API, version 2: Daily summary data*. https://aqs.epa.gov/aqsweb/documents/data_api.html

Graph (ais86b, seeded on at anchor; underway; navigational status; hotelling; transit mode; pollutant standard; sample duration).
37 nodes, 79 PMI edges, 25 grep-eligible. Lift order: transit mode 10.1, hotelling 4.3, navigational status 2.6, underway 2.1, mode 1.7,
moored 1.5 (given), vessel 1.3, anchor 1.3. Top edge: moored--navigational status (PMI 2.16), then daily summary--daily, position
report--mmsi. The grep set the graph offers: "mode; vessel; ocean-going; moored; anchor; engine".

Quotations at graph distance (corpus page in brackets).
Q1 [1] "every 2 to 10 seconds while underway, and every 3 minutes while at anchor" -- the message-density ratio between modes is
   between 18 and 90; a row count is a transit-weighted measure, never a time measure.
Q2 [1] "1 = at anchor ... 5 = moored ... 15 = undefined = default" and "1 023 = not available" for speed over ground -- the status field
   separates the two hotelling sub-modes the EPA guidance distinguishes (berth against anchorage); a missing speed is a code, not a zero.
Q3 [3] "defining ocean-going vessel transit mode as speeds greater than 1 knot (instead of 3 knots)" -- the threshold our v0.1 used
   (0.5 kn) sits below the guidance; v0.2 adopts 1 kn and prints the mode split so the sensitivity can be run.
Q4 [3] activity is "time in mode" by operating mode (transit, maneuvering, hotelling at berth, hotelling at anchorage) -- the exposure
   variable the inventory literature uses is vessel-hours per mode, which is what hh_ais_bulk_v02 now produces.
Q5 [4] "may include more than one entry per monitor. There may be multiple entries for different (1) sample durations, (2) pollutant
   standards" -- the 696 rows of 2023 at 1002 (poc 3) are two pollutant standards per day; the v0.1.1 join doubled the sample.

What the reading changed (implemented this turn, see METHOD_NOTES FY): U1-U3 in hh_ais_bulk_v02.py; J1-J4 in hh_ais_pm_2023_v02.py;
v0.5.5 of the graph (a seed is never dropped as boilerplate; witness: 'navigational status' was dropped in ais86a and kept in ais86b).

Reading queue delta. Still owed and not opened this turn: the EPA guidance PDF itself (Section 3, Table 3.11 and the hotelling
load tables) for the maneuvering-mode speed band and the auxiliary-engine load factors; a vessel-emission dispersion source on the
plume rise of hotelling stacks (the SO2 vessel line in tab:vesselso2 needs the stack term before any hotelling coefficient is
interpreted as dose).
