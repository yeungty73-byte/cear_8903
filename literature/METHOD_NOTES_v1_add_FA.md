## METHOD_NOTES add FA -- 2026-10-18 18:15 CDT (19:15 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 18:03 CDT (commit 1befb16)
derivation is defined at TeX L121 as a breakable tcolorbox already, so the 'upper box part has become overfull' at L1316 is not a
breakability fault: the upper part of a breakable box is the first page's segment and it exceeded the space left on p. 26 because the
box opens near the bottom of a page with a table* queued. Remedy for patch cy: a \\clearpage before the aggregation-admissibility
panel, or `enhanced jigsaw` plus `pad before break` options; the clearpage is the one-line form and is justified where used. Also in
cy: bibitems kitagawa1955 and dasgupta1978 and their \\cite in dr:redline (self86a found neither in the PDF).
### GPA -- weighed in dataRequests/GPA_options_and_reply_v2.md
Option B plus C plus a waiver sentence; A (pay $280) not now; D (let lapse) only as fallback. The anchor is GPA's own Terminal KPIs page,
whose turn-time definition (gate-in to gate-out) both answers half of R002588 and lets R002587 ask for the series behind a published
figure rather than for a search. Monthly is the admissible unit for our count and SO2 series in any case (tab:aggaudit), so the loss
against hourly data is the route-choice identification, which no free source supplies either.
### Untapped free data -- DATA_GRAB_CANDIDATES_v1.md
NOAA AIS (daily vessel positions, free bulk) is the one source that adds a new observable: container-vessel arrivals and berth dwell
by day and hour at Garden City, a leading proxy for gate volume. BTS Port Performance (Jan 2025 on) checks the AIS calls. Google Routes
and OpenRouteService (keys on hand) give the traffic-aware route-time costs the route-share model needs. Rule before any download
(directive 21): write the AIS clip plan (bounding box of the Savannah River reach from Fort Pulaski to Garden City, 2024-01 to present,
cargo vessel types only, daily files) into DATA_GRAB_REGISTER.md and have TL review it; then hh_ais_pull.py with a selftest.
### Route-share model, rule sketch (to be fixed in full before its run)
Counts at station s in hour h of day d, by class c, are multinomial draws over the routes r that pass s, with route utility
V_r = -beta_t time_r(h) - beta_d distance_r + alpha_r, time_r(h) from sampled Google Routes queries, priors from Train (2009); the
connector's alpha shifts at 2026-07-15 (opening); verdict on Pr(alpha_connector,post > alpha_connector,pre). Checks: hierarchical over
hours with ESS and R-hat as in dr:grade; posterior predictive of station totals; identification caveat stated: aggregate shares, not
individual choices.
