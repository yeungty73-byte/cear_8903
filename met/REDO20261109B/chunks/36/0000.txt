
## DD -- Native analytics on the route geometry; the transport run diagnosed; DBMA fixed before the run  [chat v1.0.25, 2026-10-16]

### 1. Native: receptors against the gate truck routes (osm_routes_geom_v1.jsonl, nine driving-hgv routes; met/route_receptor_geometry_v1.csv)
Receptors trilaterated as before (residual 2-3 m). For each wind-from direction, an upwind ray of 3 km `arrives' if it passes within 300 m of the route.
- og: every gate truck route is 3.4-8.5 km away; no direction arrives within 3 km. The og response to `traffic' cannot be a gate-truck plume at near-road range; its indicator (fig:neutralslice) and its timing-only verdict are the port bearing.
- wv: 600 m from the gate-to-I-516 route; 124-169 of 360 directions arrive; 0 of them in the WSW-W sector of the regional burden; 33-61 in the port sector.
- hh: 1.04 km from the gate-to-I-516 route; 63-91 directions arrive; 30 of them in WSW-W, 0-23 in the port sector.
- Station point against polyline (the v0.1 run used points): wv-510129 37 against 124 directions; hh-510129 26 against 68; hh-510107 12 against 51. The station point under-counts arrivals three- to four-fold, which is why the v0.1 run arrived in only 1-7% of hours. met/route_lines_by_station_v1.jsonl gives 510129 and 510107 their route polylines (2.5 and 2.9 km within 1.5 km of the station); 510649 Louisville Road lies 1.5 km from every gate truck route and stays a point.

### 2. Native: who lives near the routes (polygon_population_v1.csv, receptor_polygon_geometry_v1.csv)
Only Woodville's centroid lies inside the near-road range of Karner 2010 (196 m from a gate truck route); Hudson Hill 1.2 km, West Savannah 1.4 km, the og polygons 2.8-4.0 km. Woodville holds 720 of the 11,186 residents of the nine polygons (6.4%). The alliance's resident-side gain from route measures is therefore concentrated where the geometry also gives the best test (wv, 124 arrival directions).

### 3. Native: the carrier side (route_times_v1_grid_held.csv)
The connector route is shorter in duration than the legacy residential route in every hour: weekday mean 122 s (43-193 s, least at 15:00), weekend 153 s (103-196 s). F5 of the dialectic now has a number: about two minutes per trip.

### 4. The k = 3 transport run (v0.1, station points)
Eight of nine cells NONE, hh-510107 TIMING-ONLY on 1% arrived hours; og-510649 T3 +0.221 [+0.027, +0.416]. With arrival shares of 1-7% the test had almost no arrived hours; the run is under-powered by construction, not informative against dispersion. TL's selftest failure is the pre-fix file: v0.1 paired a 15-minute travel with the previous hour (ceil) and drew iid traffic; patch_transport_v011.py fixes both and adds --export-hourly.

### 5. Fixed before the next run
- Transport v0.1.1 with --roads met/route_lines_by_station_v1.jsonl, k = 3. Expected: wv-510129 arrival share near a third of hours (124 of 360 directions, weighted by the wind rose).
- DBMA (hh_dbma_exposure.py) on the exported hourly tables, daily unit: p(M2) + p(M3) > 0.5 -> the transport dose carries information beyond the shared clock at that cell; p(M1) > 0.5 -> clock; p(M0) > 0.5 -> none. Contrast rule: the cone verdicts (tab:coincidetest), the transport verdicts and the DBMA reading go into one table; the TeX changes only where the three agree, and a disagreement is written as a disagreement.

### 6. Prose rules restated for every TeX edit (TL, standing)
Banned unless the sense is literal: read, reading, register, ledger, carry, close, say, matter, name and their forms; slashes only for arithmetic. Every wall of text passes the decomposition: main point -> auxiliary exposition kept for later -> sentimental modifier dropped -> nested sentential logic -> recomposed compound sentences in varied structure -- or, where the logic is a chain, a SIGNPOST derivation panel.
