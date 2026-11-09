## METHOD_NOTES add FC -- 2026-10-18 19:05 CDT (20:05 EDT) (CEAR v1.0.30, second session)  [private]
### AIS first pull (TL 18:35 CDT): 31 x HTTP 404
Diagnosis from the source pages: the MarineCadastre download page states the daily CSV set covers 2015 through 2023 and the 2023 index
lists AIS_2023_MM_DD.zip, so the daily pattern is right for those years; the 2024 index page exists (116.7 GB total, updated 25 Feb 2025)
but its file names did not come through a text fetch, and no 2025 index answered. So v0.1 asked for a name 2024 does not use. v0.2 reads
the year's index.html and follows its links (--index 2024 prints the names; --probe tests candidates). Calibration run moves to January
2023, where the names are certain; 2024 follows once --index shows its names; 2025-2026 are not yet published by MarineCadastre, which
bounds the AIS series at 2024-12 for now -- the receptor record's 2025-2026 months get vessel presence only through GPA's monthly calls.
### Frame v0.2, per TL ('cover the nodes plus dispersion physics and meteorology')
Outer box lat 31.85-32.25, lon -81.25 to -80.55, so the offshore anchorage and the approach channel are inside it; segments GCT (berth),
MID (downtown and Ocean Terminal), LOWER (Tybee reach), ANCH (anchorage). Why the anchorage: under the afternoon sea breeze (easterly to
south-easterly at KSAV) vessels waiting at anchor are upwind of the whole study area, and their auxiliary engines run while they wait;
under the night land breeze the berth at GCT is upwind of Hudson Hill and Woodville. The hourly presence table (distinct vessels per
segment and class; vessels still at berth and at anchor) therefore joins the hourly design on the KSAV hour exactly as the Drakewell counts
do, and the dilution weight of hh_linesource_weight applies to it as a set of point sources at the segment centroids. Rule before run:
vessel presence enters the SO2 and the L1 designs as two regressors, berth_still_t and anch_still_t, each multiplied by the same-hour
upwind indicator from the KSAV sector; verdicts by dr:grade; check that the two regressors are not collinear with the heavy-truck term
(variance inflation below 5), since berth activity drives truck arrivals with a lag.
### Coverage of the three station sets
The SAGIS districts, the four Harambee House communities (Hudson Hill, West Savannah, Woodville, Ogeecheeton) and the fifteen Drakewell
stations all lie inside the v0.2 frame's land shadow; the AIS frame is on the water, so 'covering the nodes' means that every receptor and
station has a defined bearing and distance to each segment centroid -- a geometry table met/ais_segment_geometry_v1.csv to be written by
hh_ais_geometry.py next turn, in the form of met/hh_source_geometry_v1.csv.
### R14 amended (reading EO): prior mass by empirical Bayes
Weights w ~ Dirichlet(1 + a f0_i); F0 the third-form GP predictive fitted on the pre-period; a in {0, a_cv, 2 a_cv} with a_cv the
leave-one-week-out predictive-score minimiser of the mixture weight a / (a + n) (Hjort 1988, 1991); verdict graded only when it is the same
at all three; check BB5 (effective weight sample size >= 0.5 n) unchanged.
### Directive audit
The plan-then-pull discipline held: the frame and outputs were fixed and reviewed before the pull, the pull failed on names, and the names
are now taken from the publisher's own index rather than assumed.
