## METHOD_NOTES GG -- 2026-10-20 (CEAR v1.0.32, turn 9) -- meteorology signs are right; the redlining x route-proximity test (H1-H5); two tool fixes

Meteorology. TL asks whether wind, moisture and storms being weakly negative is a modelling problem. Sign: no. In the daily model the outcome
is log PM at the receptor, so a negative wind coefficient is dilution and a negative wet coefficient is washout; both are what the screening
stage (sector conditioning, neutral-stability slices) assumed and what a Gaussian plume requires (concentration scales as 1/u). Magnitude:
-0.09 per SD of wind speed and -0.19 for a wet day on log PM are small because the daily mean is dominated by regional background (GF M3);
they are not weak physics, they are a diluted outcome. Two functional-form checks are owed, not sign changes: (i) wind should enter as
log(ws) (plume: log C = -log u + ...), so Model C fits log ws beside ws and reports which has the lower residual rho; (ii) stability is
absent -- nocturnal inversions trap the hotelling plume, so the mixing-height or sigma-theta series (met/ksav_sigma_theta_v1.csv,
hh_mixing_height.py) enters as a night-stable indicator interacting with the hotelling term. Storms (storm_mask_hourly_v1.csv) are a mask,
not a regressor: a storm hour is removed, never averaged in.

Redlining x HH x routes (hh_holc_routes.py v0.1, selftest ok on a metric fixture). H1 UTM 17N metres; H2 proximity = share of unit area
within 300 m of a designated truck route; H3 area-weighted majority HOLC grade, 'ungraded' below 50 per cent coverage; H4 Bayesian bootstrap
over units of the mean proximity and of the indicator for D vs A+B, D vs C, HH vs non-HH, graded by tab:programme; H5 two CSVs. Honest
status: this is the first time in this chat that HOLC grades enter the analysis; nothing earlier in the repo joins them (the redlining paper
is in literature/, the SAGIS neighbourhoods and ACS block groups are in met/, the routes are in met/osm_roads_v1.csv and route_lines_*.jsonl,
but no script has crossed them). Inputs still to be placed: the Savannah 1937 HOLC GeoJSON; the designated truck-route subset (the OSM tags
file met/osm_corridor_tags_v1.csv marks them); Kait's four perimeters as a unit-id list; the EJScreen block-group CSV for Chatham. Assumption
checks are printed by the script (coverage share, route length, indicator range). Action if HOLC coverage of the HH units is below 50 per cent
(the 1937 map stops at the 1937 city limit; Garden City and parts of the west side may lie outside): the contrast is run on the covered
units only and the uncovered HH units are listed, because 'outside the 1937 city' is itself a finding about where the port grew.

Tool fixes. W4 (patch_refverify_v012): Crossref's parameter is query.bibliographic, not query_bibliographic -- the 400s were mine; the
verifier is now expected to return MATCH lines. patch_pdf2txt_utf8: stdout UTF-8 so a non-breaking hyphen in a filename cannot abort the run.

Still open and unchanged: fig 10; SO2 and traffic space-time diagnostics; six prose columns; maneuver mode; second harmonic; 2025 column map;
class-split V6 at STOP 2; hourly join (GF R2); clip v0.3 with zones (GF R1).
