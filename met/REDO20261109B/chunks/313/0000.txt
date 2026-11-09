## READING_NOTES GC -- 2026-10-20 (CEAR v1.0.32, turn 5) -- first quotations from the radius tool; what its first two runs taught about itself

Source. The two radius outputs TL attached (ais_aqs_sources__ais86c_radius_v1.md, radius 1.697, 2 paragraphs, coverage 8/8;
iphar2024_portcalls_excerpt__ipr86a_radius_v1.md, radius 4.119, 1 paragraph, coverage 5/6) and their phrase tables.

Quotations at paragraph grain (the unit the directive asks for).
Q1 ais86c p.1 para 1 (hits: navigational status; underway; moored; anchor; vessel): "The navigational status field separates under way
   using engine from at anchor and from moored; speed over ground alone cannot separate at anchor from moored, and a missing speed over
   ground is not a zero speed over ground." -- this is the paragraph behind U3 and behind the berth-against-anchorage split (GA B1).
Q2 ais86c p.3 para 1 (hits: hotelling; transit mode; anchor; mode; vessel): "Ocean-going vessel activity is accounted by operating mode;
   the operating modes are transit, maneuvering and hotelling, and hotelling splits into hotelling at berth and hotelling at anchorage.
   Time in mode is the activity measure." -- maneuvering is the mode v0.2 does not carry; a vessel below 1 kn that is neither anchored nor
   moored (status 0 with SOG <= 1) is counted as hotel today; next patch adds 'maneuver' = status 0 and SOG in (0, 1].
Q3 ipr86a p.2 para 1 (hits: berth; berths; cluster): "since similar vessels tend to stop at similar locations, if all or nearly all port
   calls registered in a place are from one specific vessel type, the type of the other vessels calling at the exact same quay or wharf
   is assumed; only cases for which the share of known calls belonging to the same type is over 0.9 are kept." -- the rule for moving
   part of class 'other' at the Garden City berths into cargo (GB W4).

What the runs taught about the tool (both fixed in patch_radius_v011, R6-R7). Seeds merged as twins vanished from the seed list (seven
given, four used in ais86c; 'port call' lost in ipr86a); local words 'been' and 'identified' entered the radius with lift 1.5 because a
two-paragraph corpus makes every co-located word look associated. Radius 4.119 in ipr86a is the median-edge rule on a five-edge graph:
on a corpus that small the radius is not informative and the tool should be run on the full paper, which is the next acquisition.

Queue. Iphar et al. (2024) Ocean Engineering method paper (APA in GA) for the port-call interval algorithm; MarineCadastre data dictionary
(the other session's excerpt is in text_lit/repo) for the Status and TransceiverClass fields; EPA 2022 Section 3 for the maneuvering band.
