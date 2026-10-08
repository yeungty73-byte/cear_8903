# Planning frame for the receptor geometry, 2026-10-08 (CEAR v1.0.7)

Purpose. Re-state the study's spatial objects in the vocabulary of the transportation / land-use / air-quality literature now shelved in the Space (Pulugurtha, O'Loughlin & Hallmark 2008; Schulte & Venkatram 2018; Mensink & Matthias 2021; Mensink & Jorba 2022; Clark 2009; Seinfeld & Pandis 1998), so that the connector question reads as a project-level exposure problem and not only as a time-series contrast. Inputs: sagis_neighborhoods_hh.geojson (nine SAGIS polygons), hh_map.py SITES, AQS site table. Output: met/receptor_polygon_geometry_v1.csv.

## 1. Receptors are polygons, not points
| Polygon | km² | Edge→terminal km | Bearing to terminal | Nearest sensor (km) | Reference monitor |
|---|---|---|---|---|---|
| Woodville | 1.69 | 3.62 | 351° | wv inside | **Savannah-L&A inside** |
| Hudson Hill/Bayview | 0.91 | 4.24 | 331° | hh inside | 0.18 km |
| West Savannah | 1.27 | 4.64 | 335° | hh 0.19 | 0.24 km |
| Yamacraw Village | 0.64 | 6.33 | 322° | hh 1.95 | 2.75 km |
| Cloverdale | 1.40 | 6.73 | 347° | og 0.35 | 2.23 km |
| Tremont Park | 0.81 | 7.07 | 354° | og 0.09 | 2.75 km |
| Kayton/Frazier | 0.49 | 7.19 | 329° | og 2.28 | 3.00 km |
| Ogeecheeton/Dawes | 0.46 | 7.58 | 349° | og inside | 3.13 km |
| Liberty City/Summerside/Southover/Richfield | 4.16 | 8.29 | 353° | og 0.18 | 3.82 km |

Reading. (a) All nine polygons sit within a 32° arc (322°–354°) of the terminal, i.e. one wind sector; the port predicate cannot separate neighbourhoods from each other, only from other sectors. (b) The EPA AQS FRM/FEM monitor Savannah-L&A lies inside the Woodville polygon and within 250 m of Hudson Hill/Bayview and West Savannah; the HH cluster has a reference-grade instrument inside it, which the report has so far used only for calibration. (c) Seven of nine polygons have a sensor within 350 m of their boundary; Yamacraw Village (1.95 km) and Kayton/Frazier (2.28 km) do not. Those two are the gap that request #5(3) to CEAR should name.

## 2. The near-road scale and what it implies for the model
The roadside literature synthesised by Karner, Eisinger & Niemeier (2010; 41 studies, >700 measurements) finds most pollutants return to background within roughly 115–570 m of the road edge, with PM2.5 mass showing little gradient and NO2 decaying over the whole range. Two consequences: the PM2.5 port-sector signal at 4–8 km is not a near-road gradient but a sector-integrated plume, which is what the sector lookup f_s already encodes; and the NO2 weekly cycle (met/hh_dayofweek_profile_v1.csv) is the traffic tracer that a near-road framing would predict. Street-scale exposure inside the polygons (I-516, Augusta Rd/SR 21, Bay St, Louisville Rd) is below the resolution of the present sensors and is the layer the TADA counts + a line-source model add.

## 3. Line-source dispersion is the planning-standard tool
EPA's regulatory practice for roadway projects in PM nonattainment/maintenance areas is a quantitative hot-spot analysis under 40 CFR 93.123: project emissions (MOVES) plus background, dispersed with AERMOD at receptors in the area substantially affected. Chatham County is in attainment, so no conformity hot-spot analysis was required for the connector; the method is nevertheless the one a planning reader expects. EPA's RLINE line-source algorithm (Snyder, Venkatram et al. 2013), now the RLINE source type inside AERMOD, is designed for near-surface roadway releases, handles low-wind meander, and is the natural form for hh_dispersion.py: segments r from HPMS, H_{r,t} from TADA, meteorology from KSAV, surface roughness from NLCD, receptors = polygon grids rather than three points.

## 4. What a planning reader will ask, and where the answer sits
- Who is exposed, by how much, and did the project change it? → polygon-level dose Σ_r φ_{s,r}(m_t) H_{r,t}, pre/post, once TADA arrives. Population weights need ACS block groups clipped to the polygons (not yet pulled).
- Is the connector a truck-route designation in effect? → the FAC 2014 routes (SR 307→I-16, SR 307→SR 21→JDP→I-95, Brampton→I-516) and the 510107 station's class share before/after.
- Which measure moves R, D, C together? → Table 32 of the report; the planning literature's standard candidates are gate appointments, designated routes with residential restrictions, connector-end staging, and a CBA that binds monitoring to the project.

Nothing here changes a Table 31 status. It changes how the pending traffic layer will be specified: receptors as polygons, dispersion as RLINE-type line sources, and the L&A monitor as an in-cluster reference series.
