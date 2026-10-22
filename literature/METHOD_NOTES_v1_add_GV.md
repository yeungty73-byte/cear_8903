## METHOD_NOTES GV -- 2026-10-22 (CEAR v1.0.33, turn 25) -- rules T1, T2, H6b; the Status line rewritten; the road-definition question

T1 (floor). A Bayesian-bootstrap contrast with fewer than 8 units on either side is reported TOO-THIN with its two counts; a posterior that is
degenerate because every unit on one side carries the same value is the case the floor exists to stop (D minus A+B, four units at 0).
T2 (grain). The grade contrasts take the 26 HOLC polygons as units (A 3, B 8, C 4, D 8, E 3): D against A+B is 8 against 11, which passes T1; the
block groups remain the units for the community contrast, and the two grains are reported side by side (new beside old).
H6b (names). Neighbourhood names match as substrings of the SAGIS 'name' field; the found and missing lists are printed before any run.
Implemented: patch_holc_routes_v03 (anchor-tested on a v0.2-shaped stub; T1 and H6b exercised on fixtures natively). TeX: patch_siting_status_v1
puts the first run, read under T1, into the Status line of the siting-on box with no verdict (fixture passed; CRLF kept). The dr:redline link fell
back to the secref because the TeX carries no label with 'redlin' or 'lane' -- the redlining derivation is unlabelled or labelled otherwise; the cmd
block lists every \label{dr:...} so the next patch can point at the right one.
Road definition (open, from Houston Q1). The designated filter (motorway, trunk, hgv=designated) is the permitted network; exposure in the
literature happens on feeder surface streets. v0.4 (queued): a third route set = OSM ways in met\osm_roads_v1.csv with m_in_hh > 0 or
truck_restricted = False below trunk class, so the contrast is run for permitted, driven (ORS) and feeder definitions; R2 extends to three.
Assumptions and checks for the T2 run: (i) HOLC polygons are large relative to the 300 m buffer -- the route share is a polygon-area share and is
reported with polygon area; (ii) E (industrial) is excluded from A-D contrasts and reported alone; (iii) no EJScreen indicator yet.
D20: compile t24 clean except the microtype notice and the 3.0 pt page vbox (fig_femrecon page); unchanged, justified until the caption pass.
