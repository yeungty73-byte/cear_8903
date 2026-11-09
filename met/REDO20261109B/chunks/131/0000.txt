## METHOD_NOTES GU -- 2026-10-21 (CEAR v1.0.33, turn 24) -- hh_holc_routes v0.2 (H6), the two route definitions, the link fix, D20

hh_holc_routes v0.2 (patch_holc_routes_v02, anchors from v0.1, fixture of the two new readers passed natively): routes from an ORS .jsonl (coords ->
LineString) or from a roads GeoJSON filtered to hgv in {designated, yes} or highway in {motorway, trunk, *_link}; HH membership by centroid of the
block group inside a named SAGIS polygon (H6), counts printed per neighbourhood, unit list written to met\hh_units_v1.txt for the perimeter run.
Rule R2 (route definition as sensitivity): the siting contrasts are reported for both route sets -- the routed gate->I-516 paths (what trucks drive
under the ORS driving profile) and the designated truck roads (what the network permits); a verdict stands only when both agree in sign and grade;
disagreement is reported as the finding (permitted versus driven).
Assumptions and checks: (i) block groups are small relative to HOLC polygons -- coverage share printed (H3), units under 50 per cent coverage are
'ungraded', expected to be most of Chatham since the 1937 survey covered the 1937 city; (ii) centroid-in-polygon can miss a block group that straddles
a perimeter -- the per-neighbourhood count is checked against the SAGIS area; (iii) EJScreen indicator absent this run -- the contrasts are on route
share only, the indicator column empty, which the script tolerates (indicator rows skipped when fewer than 4 units carry a value).
D20: patch_siting_fixref_v1 resolves the dr:redline reference by reading the TeX's own labels (candidate list printed; secref fallback if none);
the 3.0 pt page vbox stays on the fig_femrecon page and is next in line; microtype footnote notice justified.
From Giuliano Q4: the route-choice utility for L3 is per-load pay minus time cost, with no exposure term; the municipal lever is therefore on the
cost side (a measured queue series plus a time-of-day gate price), never on the driver.
