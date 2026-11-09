## READING_NOTES GU -- 2026-10-21 (CEAR v1.0.33, turn 24) -- Giuliano & O'Brien (2007) Transp. Res. D 12:460-473 through hh_reading_graph (giu86a) and hh_reading_radius; the turn-23 run read back

giu86a (native): pp. 1-8 paragraph-split; seeds paid by the load (lift 9.7), turn time (3.4), gate hours (3.2), queuing (2.5), appointment system (1.8);
top edges idling--penalty (2.48), appointment system--required (2.20), off-peak--gate (1.79), transaction--turn time (1.79); radius 2.118, 2 paragraphs
cover 8 of 9 phrases (pp. 7 and 8: the trucker-incentive paragraph and the turn-time paragraph).
Q1 p.460: AB 2650 (enforced July 2003) let terminals choose gate appointments or 70 weekly gate hours to cut queues; 'no evidence of reduced queuing
   or transaction times, and hence that AB 2650 did not result in reduced truck emissions'. The one state regulation on terminal operating practice
   aimed at emissions produced no measurable queue change -- the municipal-lever literature's negative result, and the baseline for any gate-side
   proposal at Garden City.
Q2 p.462: port routes carry 12-14 per cent heavy-duty share against 2-3 per cent on other highways; vessels 59 per cent of port diesel PM, trucks 10
   per cent; trucks regulated because they are visible and local. The 12-14 per cent heavy share is the magnitude our TADA corridors (051-0700,
   051-1113, heavy share rising 1.4 and 2.4 points per year) can be compared against.
Q3 p.465-467: an incentive to discourage appointments (more appointments, more fine exposure); terminal operators not required to report use;
   appointment share from almost none to 30 per cent; one inspector for the whole complex, 12 inspections a day, no fines ever imposed; queues 5-26
   min average, 5-122 min maximum. A rule with no measurement and no enforcement is indistinguishable from no rule -- the design lesson for the
   CEAR asks (gate-hour or appointment proposals need a measured queue series first).
Q4 p.466-467: truckers paid by the load, not by the hour; 63 per cent of appointments kept (6-100), missed mostly for terminal delay; firms using
   appointments for more than 35 per cent of transactions reported longer turn times (3.0 h against 2.4 h). The pay structure is the mechanism that
   makes residential-road routing rational for a drayage driver (minutes saved are paid, residents' exposure is not) -- the premise the route-choice
   model (L3, Train 2009 priors) needs as its utility specification.
Turn-23 run read back. The siting-on box compiled; hygiene clean (0 residual hits); one undefined hyperref (dr:redline, line 1327) because the
redlining derivation's label is not 'dr:redline' -- fixed by patch_siting_fixref_v1, which reads the real label from the TeX. The inventory holds all
four siting inputs except EJScreen: open_data\holc\savannah_holc_v1.geojson (26 polygons), open_data\census\chatham_bg_2023_v1.geojson (block
groups, 1.4 MB), met\osm_routes_geom_v1.jsonl (ORS gate->I-516 routes) and open_data\osm\roads_bbox_v1.geojson (3.8 MB, hgv tags),
open_data\sagis\savannah_neighborhoods.geojson (Hudson Hill, Woodville, West Savannah, Ogeecheeton). met\osm_corridor_tags_v1.csv has no geometry
and is not the routes file. hh_holc_routes v0.2 reads these directly; the cmd block runs it twice (ORS routes; designated OSM roads) so the
route definition is a sensitivity, not a choice.
