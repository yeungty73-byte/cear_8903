## BR. The Drakewell network whole: a reduction that fits the connector, and a partial-pooling shift model written before the run -- CEAR v1.0.24, 2026-10-15, Fable
Fact of the record. open_data/ now holds 27 station files (300-440 KB each; five at 1.5 KB are empty shells: 510132, 510137, 510368, 510369,
510383) and sites_GPS_Coord.csv. Everything in 8.2 so far reads four of them (510107, 510649, 510129, 511113). The connector's 25 KB ceiling
is why: no station file reaches me whole. hh_drakewell_compact.py v0.1 reduces all 27 to three small tables (weekday weekly heavy/total by
window; weekday diurnal share profile by window; an inventory with coverage, rows per date and coordinates), windows read from
hh_windows_v2.csv when present. Selftest passes on a planted two-direction station.
Model, fixed before the data are seen (hh_network_shift.py v0.1, selftest passes on a 12-station fixture with planted +0.30 / -0.15 / 0
shifts and one thin station). For station s and baseline b in {ctrl25, pre26, summer24}: y_sb = log mean weekly heavy (post26) - log mean
weekly heavy (b); sampling variance from the weekly log-series, inflated by (1+rho)/(1-rho) with rho the pooled weekly AR(1) -- the
independence lag of 8-16 business days that tab:screen found one-week blocks under-cover is met by inflation rather than by blocks.
theta_s ~ N(mu_b, tau_b^2), flat prior on mu_b, half-Cauchy(0.25) on tau_b (C10's scale), Gibbs 4000 after 1000 burn. Reported per station:
posterior mean, 95% interval, P(theta_s > 0), shrinkage weight; per baseline: mu, tau, share of stations with P > 0.95 and < 0.05.
Reading rule. Small tau with mu away from zero = a regional volume change (season, economy, the ctrl25 outlier year) that no connector
attribution survives, and the four-station contrasts of tab:tadawin are then read against mu rather than against zero. Large tau with the
approach stations (510129, 511113, Grange) high and the legacy streets (510107, 510649) low is the reassignment the joint-gain case needs,
and is still undated (the count-side Oath). The ctrl25 baseline is expected to disagree in sign with pre26 (the four-station result); the
model's job is to say whether that disagreement is network-wide (then it is the years) or local (then it is the streets).
Not claimed. Direction channels are summed per date in v0.1; the direction-specific night-grid work keeps its own tool. Stations with fewer
than four weeks in either window are listed, not modelled. Nothing here enters tab:adm until the run is read.
