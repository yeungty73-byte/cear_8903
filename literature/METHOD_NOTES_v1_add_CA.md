## CA. The hourly relation, first run (hh_diurnal_align v0.1) -- what it shows and why it is not yet the road -- CEAR v1.0.24, 2026-10-15, Fable
Stage 1, all hours, lag 0: beta = +0.20 [0.12, 0.30] at og and +0.17 [0.04, 0.29] at wv per sd of hourly heavy count on Louisville; +0.19 /
+0.17 on Brampton; +0.21 / +0.15 on I-516; hh within noise on 6,946 hours. The lag profile decays monotonically at og on every road (0.20,
0.16, 0.12, 0.09 on Louisville), consistent with Obs. 2's sub-hour transport. By window the ctrl25 betas (0.09-0.25) are below pre26 and
post26 (0.25-0.42) on every road and receptor -- the year again, not tau. Stage 2 by wind class: beta is NOT largest in light wind (og on
Louisville 0.29 / 0.16 / 0.34 for u<3 / 3-5 / >5), and it is the same size on all three roads although their heavy volumes differ by a
factor of twenty. Under the BR/BZ reading rule both facts point to a shared day-to-day driver (weekday vs weekend, synoptic weather) rather
than the road: a near-road signal would scale with the road and with 1/u. The port rows are absent because the receptor's port predicate
was not found by the name tried; the column list is printed by v0.1.1.
Assumption check this exposes (TL's standing directive): a_{s,t} has its hour x month mean removed (Eq. 6) but H did not, so beta mixed
within-hour covariation with the heavy count's own weekly and seasonal structure. v0.1.1 applies the Eq. 6 treatment to H, adds a
weekday-only pass, and prints the port columns. Pre-registered expectation: if beta falls toward zero on weekdays with H anomalised, the v0.1
relation was the weekend; if it survives and becomes largest at u<3 and in port-sector hours, it is the first model-free hourly dose
relation and enters 8.2 beside tab:bridge. Nothing enters tab:adm from v0.1.
Storm test: did not run -- hh_hourly_v2.csv has no column named RH and the mask parsed to zero hours; v0.1.1 is tolerant and prints both
files' columns so the next run either produces the table or says exactly which column is missing.
