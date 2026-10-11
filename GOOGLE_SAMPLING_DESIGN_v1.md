# GOOGLE_SAMPLING_DESIGN_v1.md — economical, triangulating use of the Maps Platform free tier (CEAR v1.0.13, 2026-10-10)
Constraint set: 10,000 free billable events per SKU per month (Essentials); Air Quality history reaches back 30 days only; Routes
computeRoutes prices only FUTURE departure times against the present traffic model. Month-to-date use ~2% of one SKU. Nothing here
re-pulls what met/route_times_v1*, met/route_roadnames_v1*, met/gaq_hourly.csv already hold.

## What Google can and cannot supply
| want | Google answers it? | instrument |
|---|---|---|
| pre-opening Delta t or field | NO (no archive; futures only) | Drakewell daily, KSAV, AQS, HPMS carry the pre leg |
| present-state connector vs Main St travel time | yes, once via points are real | Routes v2, stratified design below |
| adoption over time (post/post) | yes | repeat the identical Routes design monthly |
| regional AQ field continuity | yes, rolling | Air Quality history every <= 25 d |
| road names actually traversed | yes | Geocoding on each new polyline set (~100 calls) |

## Routes v2 — stratified day sampling, 192 calls per wave
Strata (Drakewell weekday heavy profile, tada_weekday_heavy_profile_v1.csv, fixes the hours): gate-open 06:00, AM peak 08:00,
midday 12:00, PM peak 16:30, evening 19:00, night 23:00 ET x {Tue, Thu} x {Sat} -> 6 hours x 3 day-types = 18 departure cells.
Routes: connector path, Main St / Burnsed legacy path, I-516 control; TRAFFIC_AWARE_OPTIMAL; 2 origins (Grange Rd gate, JDP/SR 21)
-> 18 x 3 x 2 = 108 calls; plus a replicate on a second week of the same strata = 216 calls total, < 2.2% of the SKU. Day-of-week
pairs are drawn at random within the wave (seed 8905) so that waves are exchangeable; the replicate week gives the within-stratum sd
that the v1 grid never had. Analysis: Delta t by stratum with its replicate sd; the quantity that enters the carrier panel is the
heavy-weighted mean over the Drakewell hourly share, not the plain mean.
Waves: W1 after via points are fixed (filled-3.json dummies replaced); W2 mid-Nov; W3 mid-Jan. Geocoding on W1 polylines only
unless a route changes shape (hash the encoded polyline; re-geocode only new hashes).

## Air Quality — rolling continuity, 5 points x <= 720 h
Pull on 2026-11-03, 11-28, 12-23 (every 25 d); hh_airquality_pull.py appends and de-duplicates; 25 calls per pull. Already
shown (gaq_cluster_resolution_v1) to be a regional term only — its role is the Fuentes-Raftery "model output" leg, not a receptor.

## Keyed sources that do the triangulating (not Google)
- AQS hourly FRM/FEM (hh_aqs_pull.py): the reference leg; monitors/byCounty documents no west-side site.
- Census ACS block groups (hh_census_acs.py): EJ layer for the pop-weighted delta and the four communities.
- 511GA events (ga511_poll.py, in repo): incident/closure control for route-time waves.
- OpenTopography (account expires 2027-10-06): 3DEP 1 m clip for sector roughness when NLCD z0 (aersurface_z0_nlcd_v2.csv) needs checking.
- Earthdata TEMPO/TROPOMI (sat_batch.py, in repo): NO2 column context; re-run only for new months.
