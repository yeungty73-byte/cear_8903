## READING_NOTES GT -- 2026-10-21 (CEAR v1.0.33, turn 23) -- Hricko (2008) EHP 116(2):A78-A81 through hh_reading_graph (hri86a) and hh_reading_radius; the meteorology and redlining questions answered from the record

hri86a (native): pp. 3-4 paragraph-split; seeds access road, truck trips, land use (lift 21.9 each, single-sentence phrases), 500 feet (9.2); hubs
school (3.0), railyard and 'schools and homes' (2.1); top edge railyard--schools and homes (2.40), then neighborhood--through--terminal (1.59, the
Rosemont sentence); radius 2.620, 3 paragraphs cover 8 of 9 phrases.
Q1 p.A79: EPA (Federal Register, 22 Aug 2007) -- communities adjacent to ports and heavily trafficked goods-movement corridors are the most
   significantly impacted. The corridor, not the gate, is the EPA's own unit, which is the frame GO Q1 reached from Karner.
Q2 p.A79-A80: CARB 2005 -- no new schools or homes within a mile of a railyard or 500 feet (152 m) of a busy highway; SB 352 the same 500 feet for
   schools; a truck expressway nonetheless proposed within 100 feet of homes; the EIS calls the proximity evidence 'premature'. 500 feet is the
   regulatory daytime band and sits inside Karner's 115-570 m; our 300 m route buffer in hh_holc_routes is between the two and is now justified by both.
Q3 p.A80: Rosemont, Charleston -- 'an access road and off-ramp will go right through our Rosemont community as trucks leave the port terminal for the
   nearby interstate highway'; terminal expansion tripling container volume, thousands more truck trips a day through a low-income Black
   neighbourhood. This is Kait's claim in another port city, documented in 2008, and the shape of the siting-on test: terminal -> connector -> interstate
   through the graded neighbourhood.
Q4 p.A81: Savannah is named in 2008 as a harbour-deepening project for ships carrying twice the containers -- the growth premise behind W5's two
   peaks and the TEU series.
Meteorology, status from the record (GF, GG, GI, GN, GS). The wind and rain coefficients came out SUPPORTED_NEG on log PM (ventilation and washout),
which is the physics the screening assumed; the 'weakly' is the daily-mean dilution of GF (a 3-5 km receptor, 24-hour mean, perhaps 6-8 downwind
hours), not weak physics. What changed: LF (likelihood-free first, forms read from the data), Model C with log wind (b = -0.345 [-0.499, -0.206]
lag 0; -0.079 lag 1), the source-share reading of that slope withdrawn (GN, D14); the hourly, downwind-conditioned, terminal-only design (GF R1-R5)
is the real test and has not run; S3 (calm-hour stratum) and the night-stability interaction come from Hu (GS). Literature in hand: Schulte and
Venkatram 2018, the 2006 finite-line-source and 2013 near-surface plume papers, AERMOD and RLINE guides, Hu 2009, Karner 2010; the storm mask uses
met\hh_so2_storm_test_v1.csv and the StormEvents files in open_data\storm. Data still wanted: the 2023 hourly PM and SO2 at 1002 (AQS sample pulls),
KSAV sigma-theta already in met. So: direction resolved, magnitude explained, the identifying hourly design not yet run.
Redlining, status from the record (EC-EK, ER-EX, GG). Done: the Lane 2022 block file (HOLC.all 2022) extracted for Savannah, 60 of 60 workbook cells
reproduced; five-stratum Identity K: Black-White NO2 gap 1.556 ppb = 0.434 between + 1.122 within (72 per cent within), PM2.5 0.858 = 0.233 + 0.625;
ungraded blocks supply the largest within term; grade D reversed inside the A-D core (-0.54); E2 reweighting and E3 exposure-error stable CUA-wide;
in the TeX as tab:lanescope, dr:redline, fig:lanesplit. The TEMPO HOLC contrast was TOO-THIN (one cell per grade). Not done: hh_holc_routes.py (the
siting-on test on routes and EJScreen percentiles) has only its selftest; it waits on the 1937 GeoJSON (26 polygons pulled: A 3, B 8, C 4, D 8, E 3),
the designated-route subset, the four perimeters, and the EJScreen block-group table from Kait's mirror (pedp-ejscreen.azurewebsites.net; the EPA
2021 snapshot download page; Richmond's Mapping Inequality). Kait's historical claim (grades before the port; roads cut through) is Oath 1 of the
new box; Hudson Hill's 1939 annexation and port-built housing (Mutual Fertilizer, Union Bag, shipyard housing) are in the FQ-FS palette notes and
belong in the box's Note once a dated source for each is in literature.
