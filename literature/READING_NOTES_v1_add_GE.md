## READING_NOTES GE -- 2026-10-20 (CEAR v1.0.32, turn 7) -- the PDFs TL placed in literature/: what they fix in our method, with page witnesses

How these were read. Full text of three papers and the MarineCadastre dictionary, searched at phrase grain through the file index with the
seeds of ais86c (hotelling; berth; anchorage; speed threshold; navigational status; stop detection); quotations at paragraph grain follow.
The repo copies need hh_pdf2txt.py before hh_reading_graph/radius run on them locally (cmd block, tags iph86b, chg86a, lee86a, mcd86a).
Nothing below is from memory; each item has its page.

Iphar, Le Berre, Sahuquet, Napoli & Foulquier (2024), Data in Brief 55, 110617.
Q1 p.16 s.4.2.1: raw port calls are "all AIS messages sent with a recorded position within a buffer of ca. 600 m around the surveyed quays and
   wharves", a call opening when SOG falls below 0.5 kn and closing when it crosses 0.5 kn again. Our hotel threshold (1 kn, EPA 2022) sits
   above theirs; Cheng et al. use 0.3 kn. Z3 sensitivity set is therefore {0.3, 0.5, 1.0}, bracketed by the literature, not chosen.
Q2 p.18-20 s.4.2.3 and Fig. 10: four cases in which a call happened but its duration is uncertain (arrival missing, departure missing, both,
   gap inside); a confidence coefficient from time_bef, time_aft and the within-call gap, with six hours as the limit above which a gap is
   "too long". This is the rule for our day-boundary dwell (GA B2): conf < 1 when a hotel interval touches the day edge or has a > 6 h gap.
Q3 p.21 s.4.5: type inference requires >= 90 per cent of known calls at the shared berth from one type AND that type at least half of all
   known calls at the berth. GA Q2 had the 0.9 only; the second condition is added to B1.
Q4 p.21 s.4.4: berths were clustered "manually ... using the QGIS piece of software"; the authors did not trust an algorithmic clustering for
   overlapping polygons. For our single terminal the k-means plan (GA B1) is a first pass and the Garden City polygon from SAGIS is the check.

Cheng, Li, Yan, Cui, Zhang & Liu (2024), Scientific Data 11, 542 (U.S. maritime freight carbon from MarineCadastre AIS 2018-2022).
Q5 p.4 Step 1: stop points are SOG < 0.3 kn; a stay segment is an actual stop when its duration exceeds a threshold; consecutive stays with
   a short gap are merged; p.12: minimum stay 1 h, minimum sailing 1 h. Their stop/move labelling is the same object as our hotel/transit,
   built from the same MarineCadastre files (p.3, Table 2 lists our 17 columns).
Q6 p.6-7 Eqs. 1-2: moving emissions from engine power 9300 kW (general cargo) and 9400 kW (tankers) with SFC 213.1 g/kWh; stop emissions
   from auxiliary power 1776 kW (cargo) and 1985 kW (tankers) times stay time. The auxiliary powers are the scaling E1 uses.
Q7 p.12: their 2018 total (14.41 Mt CO2) against the U.S. inventory (13.9 Mt) differs by 3.67 per cent; p.3: anomalies removed by a median
   filter on speed and distance between consecutive records -- a candidate treatment for our 'unknown' mode (U3) rows.

Lee, Park, Choo & Pham (2020), Sustainability 12, 8231 (Incheon non-GHG inventory, VTS data).
Q8 p.9 Table 5: four phases -- anchorage (propulsion off, auxiliary on, 0 kn), cruise (12 kn), maneuver (about 3.5 kn, both engines),
   hotel (0 kn, auxiliary on). Our v0.2 has no maneuver mode; status 0 with SOG in (0, 1] is counted as hotel today.
Q9 p.10 Table 6 (EPA 2009): auxiliary load factor at hotel 0.10 bulk, 0.19 container, 0.22 general cargo, 0.26 tanker, 0.64 cruise; p.11
   Table 8: auxiliary engine EFs (g/kWh) PM2.5 0.45, SOx 4.24 at 1 per cent sulphur, NOx 13.9. With Q6 these give E1.
Q10 p.13 Table 12: the hotel phase is 41 per cent of in-port PM2.5 and SOx, cruise 51 per cent, maneuver 2 per cent, anchorage 6 per cent.
   For a receptor downwind of berths rather than of the channel, hotelling is the phase that counts; this is the subject-domain reason the
   SO2 vessel line (tab:vesselso2) is predicted on hotelling and not on transit.

MarineCadastre (2026-07-31), AIS Broadcast Points Data Dictionaries, 2 pp.
Q11 p.1: 2018-2024 columns MMSI, BaseDateTime, LAT, LON, SOG, COG, Heading, VesselName, IMO, CallSign, VesselType, Status, Length, Width,
   Draft, Cargo, TransceiverClass (A or B, from 2018). p.2: 2025+ columns are lower-case snake_case (mmsi, base_date_time, latitude,
   longitude, sog, status, transceiver), status domain 1-14 with a lookup table. Rule for hh_ais_bulk_v02 v0.2.2: a column-name map so the
   2025 clip does not repeat the BaseDateTime KeyError; TransceiverClass kept per vessel because class B units (pleasure craft, most of
   'other') report at a lower rate than class A.
Q12 Correction to GB W2: the dictionary states no one-record-per-minute rule. That claim came from memory of the MarineCadastre FAQ and is
   UNVERIFIED; what is verified is the measured rate (hotel 18.8, transit ~47 msgs per vessel-hour), consistent with a per-minute cap but
   also with receiver coverage. The U1 direction (counts are not time) stands on the measured rates.

The EPA 2022 guidance PDF and the Ocean Engineering method paper remain the two retrievals that would close Q8 (maneuver band) and Q2.
