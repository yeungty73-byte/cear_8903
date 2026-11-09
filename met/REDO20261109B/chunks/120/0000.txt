## METHOD_NOTES GJ -- 2026-10-20 (CEAR v1.0.32, turn 13) -- hh_ais_event_dc.py (K1-K4): the Kotrikla design on our data, without GPA

Why now. GF M2-M4 asked for an hourly, downwind-conditioned, terminal test; GI set its ceiling (local share 0.29); Kotrikla et al. 2025
(READING GJ Q1) is that design published with PurpleAir sensors and ship-call records. We have no port schedule (GPA dropped) and no
positions yet (v0.3 clip pending), but the vessel-hour table itself marks arrivals: an hour in which cargo hotelling vessel-hours rise by
two or more over the previous hour is a docking (or an anchoring) event. The script therefore needs only files already in met/.

Rules. K1 background = mean hourly PM over the 3 h before the event hour; response = mean over the 3 h from the event hour; dC and %dC
(background floored at 1 ug/m3). K2 strata by KSAV wind at the event hour: downwind (315-45 deg, the port sector), calm (< 2 kn), other;
the verdict term is downwind minus other, graded by tab:programme. K3 Bayesian bootstrap over events (Dirichlet(1), 4000 draws);
events closer than pre + post hours are merged so windows do not overlap. K4 the hourly PM header is printed first and the time and
value columns are flags (I1); the script stops with the header shown if the guesses fail.
Selftest (native): 120 days of synthetic hours, 150 planted hotelling jumps, +3 ug/m3 planted in the 3 h after downwind events only;
150 events found, downwind dC in (2, 4) SUPPORTED, other UNRESOLVED, contrast SUPPORTED.

Assumptions, checks, actions. (a) A +2 vessel-hour jump is an arrival, not a receiver recovery: check with the G1 QA flags (drop events in
flagged hours); action if more than 10 per cent of events fall in flagged hours, raise --jump. (b) KSAV wind represents the terminal-to-
1002 transport direction: the 1002 resultant wind exists (met/wind_ksav_vs_1002_v1.csv) and is the sensitivity. (c) Hourly PM at 1002 is
the T640 series (met/aqs_hourly); the header print tells which file and columns. (d) The event mixes berth and anchorage arrivals until
the v0.3 zone label exists; under the port sector the anchorage (east) is not downwind of 1002, so the stratum partly separates them
already. (e) Kotrikla report that engine power and time at berth had limited influence on %dC; our E1 scaling is therefore tested, not
assumed, by comparing dC against aux_pm at the event (a correlation printed next patch).

Reading-driven changes queued: SO2 hourly as the ship tracer in the same event design (one flag: --pm on the SO2 hourly file); CBPF
(Toscano) on hourly PM and SO2 with the terminal sector; the block-group hierarchical spatio-temporal EJ model (DeMarsh) as the frame
for the PurpleAir x census work, BB-first per LF.

Still open and unchanged: fig 10 (DLM route); SO2 and traffic space-time diagnostics (now with the CBPF route); six prose columns into
SIGNPOST boxes; maneuver mode; second harmonic; 2025 column map; class-split V6 and LF-1 at STOP 2; W4 verifier patch; binned log-log plot.
