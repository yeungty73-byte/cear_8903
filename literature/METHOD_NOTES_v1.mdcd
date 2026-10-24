## BR.2. Station geometry read natively from sites_GPS_Coord.csv (met/drakewell_station_geometry_v1.csv) -- CEAR v1.0.24, 2026-10-15, Fable
Thirty sites listed, 27 files present, two absent (510365 I-16 VOL-CONST, 510443 Islands Expy). The five 1.5 KB shells are not random: four of
them are the I-516 / I-16 corridor stations between the connector and the receptors (510132 I-516 at Gwinnett/Augusta, 510137 I-516 at Ford
Ave, 510369 I-16 west of I-516, 510368 I-16 east of Dean Forest) and the fifth is I-95 at MP 102. These are precisely the counters that would
sit downstream of the merge the carrier panel calls unidentified, so the identification gap of 8.1 is now a documented absence in the
network rather than an inference. Two stations are volume-only (510109, 510264: "CL/WIM OFF VOL ONLY"): heavy is undefined there and the
reducer leaves heavy_share NaN, so hh_network_shift drops them from the heavy model; a total-volume variant is a one-flag change if wanted.
510129's description now reads "Paved 10/2/26": the post26 window ends 1 October by construction, one day before, so it is unaffected, but a
2026-Q4 refresh must mask the paving days. Classes for the pooled reading: legacy street (510107, 510649); approach, connector side (510129,
511113, 510700); I-516 corridor with data (510138); interstate/ramp (eleven); arterial (510334, 510509, 1030159); far field > 25 km (290178,
1790018; 290103 and 290189 are interstate at 31-33 km). Bearings from the terminal: the legacy streets and I-516 at 158-171 deg, the
approach pair at 286-302 deg -- opposite sides of the terminal, which is what lets a class-level contrast in theta_s be read as reassignment
rather than as one corridor's season. hh_network_shift v0.1.1 joins these classes onto its output and prints the class table.
