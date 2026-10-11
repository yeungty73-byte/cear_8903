# AQS_CENSUS_CROSSWALK_v1.md — where the two keyed APIs meet, what each still holds that we have not pulled (CEAR v1.0.13, 2026-10-10)
Answer to "have we exhaustively matched Census's params with AQS's params?": no. The first pulls took one table from each.
The two APIs do not share a parameter vocabulary — AQS is pollutant x site x hour, ACS is person x place x 5-yr — so the
match is SPATIAL (site coordinate -> block group GEOID) and TEMPORAL (monitor open/close years x ACS vintages). Both joins
are now scripted (hh_site_to_bg.py). Below: what the monitors inventory TL pulled changes, then the unpulled inventory on each side.

## What met/aqs_monitors_chatham_v1.csv just told us (new facts of record)
| site | name | lat, lon | what | years | reading |
|---|---|---|---|---|---|
| 13-051-0017 | Savannah-Market Street, 402 Market St, Garden City 31408 | 32.0930, -81.1440 | PM2.5 FRM POC 1 + QA POC 2 | 1999-01 .. 2012-12 | a west-side FRM INSIDE the Woodville/Hudson Hill cluster, closed 2012 |
| 13-051-0091 | Savannah-Mercer, Mercer Middle School, 201 Rommel Ave, 31408 | 32.1107, -81.1618 | PM2.5 FRM, "population exposure" | 1999-01 .. 2019-06 | the monitor nearest the terminal gates / Brampton Rd, closed 2019 |
| 13-051-1002 | Savannah-L&A, pumping station W Lathrop & Augusta | 32.0908, -81.1302 | PM2.5 T640 FEM 1-h (2017-), FRM POC 1 (2023-, NAAQS primary), 88502 2003-2017, SO2 42401 (1998-, SOURCE ORIENTED), wind 61103/61104 (2014-) | | the only surviving west-side site; has its OWN wind record and an SO2 channel |
| 13-051-0021 | Savannah-E. President | 32.0685, -81.0494 | O3, SO2 (source oriented), wind | | east-side control |
So: the west side had THREE PM2.5 sites (0017, 0091, 1002) and now has one. The 2012 and 2019 closures are themselves the
s58.10 record -- network contraction in the exposed community -- and their daily FRM series 1999-2019 are a pre-history
nobody has used. NO2 (42602): no monitor in the county, ever, in this inventory.

## AQS: unpulled and worth it
1. 42401 SO2 hourly at 1002 and 0021, 2024-2026 (sample --params 42401): the ship/port sulphur marker the Google field lacked.
2. 61103/61104 wind at 1002, 2024-2026: on-site wind at the cluster instead of KSAV 8 km away -> re-run hh_met_equivalence and
   the port-sector conditionals on local wind; test KSAV-vs-1002 direction agreement first.
3. dailyData/byCounty 88101 for 0017 and 0091, 1999-2019 (hh_aqs_pull.py v0.2 `daily`): the west-side FRM pre-history; compare
   the Garden City sites against L&A for the years all were live (2017-2019) to calibrate the old sites to the surviving one.
4. 88101 POC 1 FRM 24-h at 1002 (already in the hourly file, duration 24 HOUR): the NAAQS-primary leg; use for the
   design-value style comparison, never mixed with the T640 hourly.
5. Not worth it now: 81102 PM10 (none in county list), speciation (CSN not at 1002), qaBlanks/qaCollocated (later, for the
   T640-vs-FRM bias term in the melding).

## Census: unpulled and worth it
1. Decennial 2020 PL block-level population (dec/pl, P1_001N, P2 race): blocks, not block groups, are the right unit for
   polygons of 0.46-1.69 km^2; the ACS block-group table over-smooths the four communities.
2. TIGERweb / TIGER block-group geometry for areal weights (not a Data API product; one shapefile pull, keyless).
3. ACS tables not yet taken: B25034 year structure built (housing age ~ infiltration), B18101 disability, B27010 insurance,
   B08134 commute time, B16004 language; subject table S1701 poverty if the C17002 ratio is too coarse.
4. ACS vintages 2009..2023 for the SAME block groups: the temporal panel that sits beside the monitor open/close years
   (did the population around 0017/0091 change before they closed?).
5. Health layer is not Census: CDC PLACES tract-level asthma/COPD prevalence (keyless CSV) is the EJ outcome denominator.

## The match itself (hh_site_to_bg.py)
Census Geocoder `geographies/coordinates` (keyless) returns the 2020 block, block group and tract GEOID for any lon/lat.
Run on the four AQS sites + the nine polygon centroids (met/receptor_polygon_geometry_v1.csv) + the sensors -> met/site_to_bg_v1.csv,
then join met/acs_bg_chatham_v1.csv on GEOID: every monitor and every receptor gets the ACS row of the block group it stands in.
That is the exposure-denominator join the pop-weighted delta has been missing, and it does not wait on the street list
(the street list fixes polygon EDGES; centroids and sites are points).
