## READING_NOTES GV -- 2026-10-22 (CEAR v1.0.33, turn 25) -- the first Savannah siting run read; Houston, Krudysz & Winer (2008) TRR 2067:38-46 through hh_reading_graph (hou86a) and hh_reading_radius

The siting run (holc_routes_ors/osm_stdout.txt; native re-analysis in holc_routes_osm_reanalysis_stdout.txt). Block groups are the wrong grain for the
grade question: 41 of 246 Chatham block groups lie inside the 1937 survey, and the grades split A 4, B 19, C 8, D 4, E 6 -- under rule T1 (fewer than
8 units on a side) every grade contrast is TOO-THIN, and the SUPPORTED_NEG the v0.2 run printed for D minus A+B rested on four D units all at route
share exactly 0, a degenerate posterior, now refused by T1. The one contrast with enough units, inside the 1937 survey against outside, is
0.022 [-0.024, 0.094], Pr 0.81, UNRESOLVED; route-adjacent block groups are 22 per cent inside and 18 per cent outside. Descriptively, the four D
block groups carry no designated-route area, the six E polygons (Mapping Inequality's industrial code) the most (0.23), and A 0.07, C 0.10, B 0.03.
The four communities: 'Hudson Hill' and 'Ogeecheeton' were not found because SAGIS names them 'Hudson Hill/Bayview' and 'Ogeecheeton/Dawes Avenue'
(met/neighborhoods_sagis_v1.csv); West Savannah (4 block groups) and Woodville (1) were found, and three of those five were graded B in 1937, two lie
outside the survey. Two readings follow, neither a verdict: (a) the 1937 map's D grades are not where the designated truck roads run today, which
is consistent with Kait's chronology (the terminal and connectors came after and outside the 1937 city; Hudson Hill annexed 1939) and inconsistent
with the simple form 'the roads were put through the D-graded blocks'; (b) the pollutant-by-grade gap Lane's block file shows (D 2.4 ppb above
the CUA mean) therefore cannot be explained by designated-route proximity at block-group grain, which leaves the finer road network (the
'surface streets' of Houston below) and the industrial E zoning as the candidates. Both go to the T2 run (26 HOLC polygons as units) and to a
road definition that includes the OSM roads tagged hgv=designated below trunk class.
hou86a (native): pp. 1-5 paragraph-split; seeds sensitive land uses, feeder routes, video measurements (lift 15.9), passenger (2.2), surface streets
(2.1), truck traffic (1.8); top edges intermodal--container trucks (2.16), commute--passenger (2.16), transloading--transfer (2.16); radius 2.886,
2 paragraphs cover 6 of 7 phrases.
Q1 p.38: 400-600 heavy-duty diesel trucks per hour for several hours immediately upwind of schools, parks and residences on the surface streets
   of Wilmington and West Long Beach -- the exposure happens on feeder streets, not on the freeway, which is the unit our designated-road filter
   (motorway, trunk, hgv=designated) misses and the OSM residential/tertiary ways with truck traffic would catch.
Q2 p.39: HPMS gives totals on major roads and no diesel detail; weigh-in-motion gives class on freeways only; local counts rarely split trucks --
   the same three gaps our TADA/Drakewell stations partly close (class-split counts on 18 stations) and the GDOT AADT corridors do not.
Q3 p.39: minority and high-poverty neighbourhoods bear more than twice the traffic density of the rest of the region, 'in the context of structural
   inequalities, including racial segregation, disinvestment, and declining property values' -- the mechanism Mohai and Saha test; the siting-on
   box's Oath 1 is the Savannah form of it.
Q4 p.42-43: two sustained truck peaks (morning, afternoon), a midday dip at terminal lunch breaks, an afternoon decline as commuter cars rise, a
   rise again after 18:30 as commuters leave; Saturday at half the weekday volume. This is the diurnal shape fig:nightgrid and fig:networkprofile
   should be read against, and it says the residential night exposure (Hu, GS Q4-Q5) begins when the commute ends.
Q5 p.41: port-related diesels were 27 per cent of traffic at the Terminal Island Freeway terminus, 600 per hour at the peak -- the magnitude a
   designated connector carries, against which Brampton Road and Louisville Road heavy shares (TADA) can be placed.
