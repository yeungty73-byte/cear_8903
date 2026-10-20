## READING_NOTES GA -- 2026-10-20 (CEAR v1.0.32, turn 3) -- MarineCadastre AIS product notes and the 2018-2024 / 2025+ data dictionaries

Scope disclosure. Two primary pages retrieved and transcribed into a three-page corpus (text_lit/repo/marinecadastre_dictionary_2026-10-20.txt);
hh_reading_graph v0.5.5 function bodies ran natively on it (graph_ais86c_stdout.txt). Corpus pages, not document pages. FY and GA share the
same corpus-building method; neither opened a dbx_met textbook.

Sources (APA).
National Oceanic and Atmospheric Administration, Bureau of Ocean Energy Management, & U.S. Coast Guard. (n.d.). *Vessel traffic data* [AIS product page]. MarineCadastre.gov. https://marinecadastre.gov/ais/
National Oceanic and Atmospheric Administration, Office for Coastal Management. (2026, July 31). *Automatic Identification System broadcast points data dictionaries* [PDF]. https://coast.noaa.gov/data/marinecadastre/ais/data-dictionary.pdf

Graph (ais86c, seeded on one minute; navigation status; speed over ground; transceiver class; null). 33 nodes, 32 PMI edges. Lift: null 4.2,
navigation status 4.2, speed over ground 3.7, status 3.5, valid domain 3.3 (given). Top edges: filtered--minute (2.40), class--transceiver
(2.40), vessel type--type (2.11). The v0.5.5 exemption fired once: 'valid domain' was kept while 'valid; domain; allowed; null allowed' dropped.

Quotations at graph distance.
Q1 [1] "Records for 2015 through 2023 are filtered to one minute" -- the national daily files are not the raw 2-10 s stream. One underway
   vessel-hour is therefore at most 60 rows and one anchored vessel-hour about 20; the row-count bias of U1 is a factor of about 3, not
   18-90 as FY stated from the NAVCEN raw rates. The direction of the fault is unchanged; its magnitude in FY is corrected in METHOD_NOTES GA.
Q2 [2] "TransceiverClass ... A or B, beginning in 2018" -- a second selector beside VesselType; Class B units are on small craft and report
   less often; kept out of the cargo and tanker classes by VesselType already, available for a harbor-craft class later.
Q3 [3] 2025+ "field names are lowercase ... sog ... null is allowed ... status valid domain 1 to 14, null is allowed" -- the 2025 files would
   have failed v0.2 on the column names (the same KeyError TL saw on the .zip for a different reason); Z7 maps them; U3 already treats
   null speed as unknown.

What the reading changed: Z7 in patch_ais_v021.py; the U1 magnitude correction; the transit-count GeoTIFFs (met/ais_transit_*_frame_v1.tif,
already mirrored) are confirmed as counts of cell crossings, a spatial covariate and not a time-in-mode measure.

Still owed: the EPA guidance PDF Section 3 (maneuvering band, auxiliary loads); the NAIS vessel-type and status lookup tables the 2025
dictionary points to (needed before status codes 2-4, 6-8 are interpreted).
