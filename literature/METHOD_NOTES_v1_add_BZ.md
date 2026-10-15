## BZ. Two tools for the two questions TL asked today -- CEAR v1.0.24, 2026-10-15, Fable
Q1. Did we test the storm/fog claim on our data? No. The Seinfeld-Pandis clauses (BA, pp. 977/989) entered 8.4.5 as a condition on the SO2
reading and the Storm Events mask was built (28/17/0 h in ctrl25/pre26/post26, hh_storm_mask.py), but the mask was only ever applied as an
exclusion; nothing compared SO2 or PM2.5 inside storm hours with matched dry hours. hh_so2_storm_test.py v0.1 (selftest passes on a planted
record) does it, pre-registered: H1 the odds that SO2 at 1002 exceeds its 2 ppb MDL fall in storm hours against dry hours matched on month x
hour-of-day x mill-sector state; H2 the receptors' PM2.5 anomaly does not fall in the same hours, and rises in fog hours (RH >= 95, ws < 3,
no storm), because fog converts the gas into the particle. Beta(1,1) posteriors on the two rates -> delta log-odds and P(delta < 0); day-block
bootstrap read under a flat prior for the PM contrast. Prediction written before the run: storm row for SO2 negative with P > 0.9; storm rows
for PM near zero; fog row for PM positive at og (the receptor nearest the mill bearing's downwind side), and fog row for SO2 negative. If H1
holds and H2 fails (PM also falls in storm hours), the mask is a wet-deposition mask for both and the asymmetry claim leaves the TeX.
Q2. Have we lined up peak traffic hours with per-community hourly pollution? Both records are hourly -- hh_hourly_v2.csv (11,712 h, three
receptors plus Tybee) and the Drakewell station files (hourly all-vehicle volume, heavy allocated by share) -- and the bridge (tab:bridge,
hh_traffic_bridge_bayes.py) already relates them hourly THROUGH the kernel. What has not been stated is the model-free relation the
question asks for first: a_{s,t} on H_{r,t-l}. hh_diurnal_align.py v0.1 (selftest passes: planted lag-1 relation recovered, port/other
split recovered, null receptor's interval covers zero) writes it in three tables: stage 1, beta_l per receptor x road x window x lag 0-3
(ug/m3 per sd of hourly heavy count), day-block bootstrap read under a flat prior; stage 2, the same beta at lag 0 split by the receptor's
port-sector predicate and by wind-speed class -- the "how do other factors change the relation" table; and the mean diurnal curves of
a_{s,t} and H_{r,t} by window for the figure. Reading rule: a beta that is positive only in port-sector hours and only at u < 3 m/s is the
hourly form of S7/S13; a beta positive in every sector is the regional diurnal (both series peak by day) and not the road; the lag at which
beta peaks is the transport time the kernel assumes to be under one hour (Obs. 2).
Both tools run on files TL holds (hh_hourly_v2.csv 8 MB; the SO2 JSON pulls; open_data/). Neither enters tab:adm until read.
