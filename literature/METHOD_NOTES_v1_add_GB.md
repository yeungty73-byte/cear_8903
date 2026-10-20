## METHOD_NOTES GB -- 2026-10-20 (CEAR v1.0.32, turn 4) -- STOP 1 gate decided; U1 magnitude corrected; partial receiver gaps (G1)

Gate (FZ) decided natively. Pooled Beta(1 + 683, 1 + 15549) posterior on the hour-0 share of vessel-hours: mean 0.0421, 95 per cent
interval [0.0391, 0.0453], Pr(share < 1/24) = 0.39, Pr(share < 0.030) = 7e-18. Per file, all seven shares lie in [0.039, 0.051]; day 5
alone is high (0.051, Pr(< 1/24) = 0.015), none is low. Verdict under tab:programme: V4 (drop hour 0, scale 24/23) is retired, not merely
suspended; the year run is released with hour 0 kept. vh_unknown is 16 of 2,162 on day 1 and 0 afterwards (0.7 per cent, below the FZ
10 per cent action line), so the Status column is adequate and no inspection is owed before the year.

Correction to FY U1. The 18-90x message-density ratio is the raw Class A ratio; MarineCadastre caps at one record per vessel per minute,
so in these files hotelling runs at 18.8 and transit at ~47 msgs per vessel-hour, ratio about 2.5. The v0.1 'hotelling = points - moving'
remains the wrong quantity (a count that mixes presence with speed-dependent reporting), but the v0.1 tables were off by a factor near
2.5 on the transit side, not by an order of magnitude. The withdrawal of the v0.1.1 tables (FY, Standing) is unchanged; the reason is
units and the doubled join, not the size of the bias.

G1 (new rule, hh_ais_vh_qa.py v0.1, selftest ok). Partial receiver gaps thin messages while leaving vessel-hours intact (2023-01-04
11:00-12:00 UTC: 530-589 msgs against ~1300, vessel-hours unchanged). Rate = msgs per vessel-hour; an hour is flagged when its rate is
below 0.5 of the day's median; a day with four or more flagged hours is dropped from the daily link like a day with fewer than 20 hours.
Assumption: the rate is stationary within a day up to the mode mix; check: the day median is the reference, so a day-long mode shift
does not flag; action if more than 5 per cent of days are dropped: lower --maxflag is not the answer, the receiver log is (ask
MarineCadastre for the station outage list for 2023). hh_ais_pm_2023_v02 v0.2.1 (next patch) reads met/ais_vh_qa_2023_v1.csv and applies
the drop before the join.

Observation on class 'other' (W4). Its hotelling count (55-67 per hour) is five to ten times the cargo count; if it entered the PM model
it would swamp the port terms with marina moorings. It stays out; the Iphar berth inference may later move the part of it that moors at
the terminal into cargo.

Still open and unchanged: fig 10 year aggregation; SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes;
the local hh_ais_bulk.py (zip-capable v0.1.x) still needs committing so the repo copy stops drifting.
