## METHOD_NOTES GF -- 2026-10-20 (CEAR v1.0.32, turn 8) -- why the ship terms are UNRESOLVED and the weather terms SUPPORTED_NEG; what the model is missing

Reading the table. The two SUPPORTED_NEG terms are wind speed and precipitation: log PM falls with ventilation and with washout. Those are
the meteorology controls behaving as the physics requires; they are not findings about ships, and their sign is the first check that the
pipeline is wired correctly (a positive wind coefficient would have been a bug). The three ship terms are UNRESOLVED with posteriors centred
near zero on 213 days. The model is not wrong so much as blunt, in five identifiable ways, each with a remedy that uses data already in met/.

M1 Exposure is frame-wide, not receptor-relevant. vh_hotel pools berths at Garden City (3-5 km upwind of 1002 under NW-N winds) with the
   Tybee Roads anchorage (25 km east, downwind of nothing we measure). Remedy: per-vessel-hour position in the clip (mean lat/lon per
   (hour, MMSI)) and a three-zone label (terminal reach, downtown river, anchorage); hotelling at the terminal is the term. Cost: a second
   clip pass (v0.3, --zones), unattended overnight.
M2 Exposure is unconditioned on wind direction. The 'port' sector share enters additively; it should multiply. Remedy: hourly join
   (met/ksav_2023.csv is hourly, the AIS table is hourly): exposure_h = vh_hotel_terminal(h) x 1[wd(h) in berth sector] x g(ws(h)), then
   the daily sum; or the fully hourly model against the T640 hourly PM (met/aqs_hourly) -- 8,000 hours instead of 348 days.
M3 Outcome is dominated by regional background. Daily PM2.5 at 1002 (median ~9 ug/m3) is mostly secondary and regional; the ship increment
   at a 3-5 km receptor is of order 0.1-0.5 ug/m3 (Lee 2020 Table 12 scale, Xiao 2023 Table 4: Savannah Q1 in-port SO2 3.4 t). Remedy:
   model the local increment, 1002 minus an upwind or regional reference (0017 Market St FRM, or the Tybee PurpleAir, or the hh_site_to_bg
   construction), and drop smoke days (smoke_days_v1.csv). R2 0.21 with met-only terms is the symptom.
M4 Resolution. A daily mean averages 24 hours of which perhaps 6-8 are downwind of the berths; the signal is diluted threefold before the
   fit. Remedy as M2.
M5 Classes. 'cargo' pools container ships (auxiliary 6,100 kW, Xiao Table 2) with general cargo (1,195-1,776 kW); 'other' (marina, class B)
   is excluded but 'tugtow' (15-17 hotelling vessel-hours every hour of the year) is not in the model though tugs idle at the terminal.
   Remedy: VesselType sub-codes and TransceiverClass in the clip; tugtow as its own term.

What this is not. It is not evidence of no ship effect: a null on a diluted, unconditioned, background-dominated outcome is the expected
result of M1-M4 even if the terminal contributes 0.3 ug/m3 downwind. The verdict for the manuscript is 'UNRESOLVED at daily, frame-wide
resolution; the test is the hourly, downwind-conditioned, terminal-only exposure', and the dow1/dow6 contrast on PM with flat hotelling
exposure (GC) remains the clean statement.

Operational requirements, in order of value per hour of work:
R1 the clip v0.3 with positions and zones (one overnight run);  R2 the hourly join of AIS x KSAV x T640 (code exists in hh_hourly_join.py
for the sensor side; the AIS side is a merge on hour);  R3 background reference series and smoke-day mask (both files exist);  R4 the
duration choice for the daily file settled ('24-HR BLK AVG', spread against '1 HOUR' printed);  R5 from GPA: berth occupancy or vessel
schedule for any month of 2023, to validate the AIS hotel-at-terminal assignment against the port's own record.

W2-W3 (patch_refverify_v011): the 23 NOT_FOUND were QUERY_FAILED -- Crossref refused the default Python agent; v0.1.1 sends a polite
User-Agent and prints the error; a failed query is never reported as 'not found'.

Still open and unchanged: fig 10 year aggregation; SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes; maneuver
mode; second harmonic; 2025 column map; class-split V6 at STOP 2; pdf2txt output path for the graph on the new PDFs.
