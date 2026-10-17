# Figure story plan v1 (2026-10-17)

Each figure is rebuilt in the order core claim -> decision mark -> link. The core claim is what the figure decides; the decision mark is the rule drawn as a region, a threshold or a posterior gauge (hh_decision.py); the link is the next step of the argument the judgement hands to.

| Figure | Core claim (primary purpose) | Decision mark to add or keep | Link it feeds |
|---|---|---|---|
| fig:sigmatheta (one-minute sigma-theta against hourly inputs) | hourly inputs understate lateral spread at night | 1:1 line plus the band of hourly-to-one-minute ratios inside which the line-source weight leaves every dose-test verdict unchanged; points outside the band coloured by day and night as now; gauge: Pr(night ratio < band floor given y) | L1: whether the dilution weight can be trusted at night |
| fig:metequiv (meteorological equivalence of windows) | the comparison windows have the same wind regime | equivalence band (pre-set tolerance) on the sector-share difference; gauge Pr(within band given y) | L1 and L2: the window contrast is not a weather contrast |
| fig:networkprofile | the diurnal truck profile did not move at the connectors | year-to-year Jensen-Shannon distance as the reference line; points above it flagged | L2: invariance |
| fig:mdmbf | no level shift at tau | Bayes-factor scale bands (Kass-Raftery) on the y-axis; gauge Pr(shift given y) | L2 |
| fig:placebogrid, fig:nightgrid | placebo dates and night hours return the null | the observed estimate as a line against the placebo distribution; tail mass as the posterior-predictive probability | L1 robustness |
| fig:so2nwr, fig:so2cp | one bearing, one dated stop (the mill) | the dated change point with its posterior interval; bearing sector shaded | L1 source attribution, port excluded for SO2 |
| fig:field | NO2 field does not fall off from the terminal | decay length at its 200 km bound marked as a threshold | L1: corridor scale |
| fig:ladder | which statements stand now | already a ladder; add the 0.95 line on the probability axis | L5 admissible statements |
| fig:map | where everything is | port and corridor wedges already drawn; add the 0.6, 1.04, 3.4 km route distances used by fig:weekend | L1 geometry |
| fig:porttrend, fig:sourcesplit | port share of the burden over time | share threshold that would change the measure class | L5 |
| fig:westside | annual means do not rest on seasonal coverage | quarter-audit marks (done); add the daily-anomaly slope band | L1 trend |
| fig:weekend, fig:dosecone, fig:femrecon, fig:neutralslice | redrawn this cycle | decision zones and crosses (done); gauges optional | L1 |

Caption order for all: Object -> Premise or Comparison -> Rule -> one-sentence judgement -> back-link.
