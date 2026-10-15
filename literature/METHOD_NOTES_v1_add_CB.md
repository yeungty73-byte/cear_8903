## CB. First evidence on the fog asymmetry; the hourly relation after the Eq. 6 treatment of H -- CEAR v1.0.24, 2026-10-15, Fable
Fog (hh_so2_storm_test v0.1.1; RH >= 95, ws < 3, no storm; 1,116 SO2 hours against 9,299 dry hours matched on month x hour x mill-sector):
SO2 at 1002 exceeds its MDL in 5.7% of fog hours against 16.6% of matched dry hours, delta log-odds -1.19 [-1.46, -0.94], P(delta < 0) = 1.00.
PM2.5 anomaly in the same fog hours: og +0.49 [0.18, 0.86], wv +0.80 [0.41, 1.19], hh +0.29 [-0.24, 0.84] ug/m3. Both halves of the
Seinfeld-Pandis asymmetry as pre-registered in BZ -- the gas falls, the particle rises -- on the first run. Not yet claimed, for one reason
found in the design: the dry pool held every wind speed and stability while fog hours are calm and stable by construction, so the SO2 fall
could be an elevated plume staying aloft (Turner p. 44, rule 5) and the PM rise could be stable trapping of every source. v0.1.2 matches on
wind class and Turner class as well; if the two signs survive that match, the sentence in 8.4.5 changes from `the mask conditions the SO2
reading' to a measured asymmetry with its interval, and the fog hours become the one sub-record in which the mill's SO2 can enter the PM2.5
series. Storm rows: the mask file is a list of storm hours with a string event column (hour_utc, event_type, cz_name); v0.1.1 read it as a
flag and found none; v0.1.2 reads it as the list it is.
Hourly relation (hh_diurnal_align v0.1.1, H anomalised by hour x month, weekday pass): the all-hours betas fall from 0.15-0.21 to 0.12-0.21
and the ctrl25 column collapses toward zero (-0.01 to 0.14) while pre26/post26 keep 0.07-0.19 -- the shared-driver component was real and
the v0.1 numbers were inflated by it, and the year difference is still the largest structure. The one new feature is the wind-class split
for I-516 -> wv, 0.96 km apart: beta = +0.38 [0.13, 0.70] at u < 3, -0.01 at 3-5, +0.06 above 5 -- the first light-wind-only hourly response
in the record, at the receptor nearest the counted road, which is the near-road signature the BZ rule asks for. The og and Louisville cells
of the same table must be read before it is a sentence; the port rows arrive with v0.1.2 (the predicate is fromport_<site>, now found).
Bayesian sensor text: Li, Hoi, Mok & Yuen 2023 has no terms file, graph or extract yet; the comb commands are in the block (slug substring
Advanced_Bayesian; seeds Bayesian / posterior / hierarchical / Gaussian process / calibration / low-cost sensor / Kalman) and the first extract
is read next turn.
