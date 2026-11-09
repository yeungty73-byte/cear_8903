## METHOD_NOTES add FD -- 2026-10-18 19:50 CDT (20:50 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 19:28 CDT (commits f536e5b.., 3b88d66): AIS January 2023 calibration
--index 2024: 366 links named AIS_2024_01_01.zip and so on, but --probe shows those return 404 and AIS_2024_01.zip exists: the 2024 index is
stale and 2024 is published as monthly zips (about 10 GB each). January 2023 pulled cleanly: 31 of 31 days, 7,159 vessel-days, 734 hours,
A2 GCT weekday coverage 1.00. Reading the hourly table: n_GCT_cargo runs 15-38 distinct MMSIs still in the GCT box in one hour, more than
the terminal's berths hold, so VesselType 70-79 is catching barges and small craft; ANCH shows 0-16 cargo and 0-8 tankers waiting, with the
waiting count rising through the first week of January and the tanker count spiking (2023-01-19 09:00, 8 tankers at anchor). Rule fixed in
hh_ais_monthly: a Length >= 150 m table is the berth series; the all-vessel table keeps the anchorage and transit counts.
hh_ais_monthly.py v0.1: monthly zip to a temp file (M3 disk check), members streamed through hh_ais_pull.reduce, two hourly tables appended.
Its selftest imports hh_ais_pull and ran only where that file exists (TL's machine), not in the wiped sandbox.
### Periodising the openings (TL: 'all road connector opening dates, 3-4 quarters before and after')
Events and sources: 2016-05-27 Jimmy DeLoach Connector [SavannahNow; AARoads]; 2022-08 (last day of August by convention, flagged) Jimmy
DeLoach Parkway extension to I-16 [AARoads; Wikipedia]; 2023-07-26 I-16 / SR 307 DDI [AARoads]; 2026-07-15 Brampton Road Connector [GPA;
Railway Age]; 2015 SR 307 widening [CORE MPO], year only, not fitted. hh_opening_windows.py v0.1: for each event and each daily series, K
quarters either side (default 4), model y = a + month-of-year + b post + c exp(-(t - T) / tau) post, Gamma(1,1) week-block weights (Graham
2015 p. 11), tau on {14, 30, 60, 90, 180} by profile least squares inside each draw; verdicts SPIKE (Pr(c > 0) >= 0.95), REFRACTORY
(Pr(b < 0) >= 0.95), both, or unresolved; checks W1 (two quarters of >= 50 days each side), W2 (week-block residual correlation, two-week
blocks if > 0.2), W3 (another listed event inside the window cuts it). Selftest: planted spike 3.0 with tau 30 and shift -0.8 recovered as
SPIKE-REFRACTORY; flat series unresolved; thin post-period TOO-THIN. Series and coverage: AQS PM2.5 daily 2008-2025 covers the 2016, 2022
and 2023 events with four quarters each side; SO2 monthly 2017-2026 covers 2022 and 2023 (monthly, so W1 adapts by --K on months -- next
version); TADA counts 2024-01 on cover the 2026 event with one quarter after (TOO-THIN by W1 until 2027-Q2); KSAV wind is the control
series (an opening should leave it unmoved -- the placebo). Note on the 2022 event: W3 will cut the 2023 DDI out of its post window, and
the 2023 window loses its first quarter to the 2022 extension's tail; both cuts are reported in cut_by_other_event.
### Context to gather around each opening (voracious, but each item a source we already hold or can pull free)
GPA monthly TEU and vessel calls (met/vessel_*; the 2003-2026 TEU series) for the demand side; HPMS AADT panel 2011-2024 for the corridor
redistribution year by year; FRA crossing incidents (met/fra_*) for the at-grade crossings the connectors removed; storm mask for the
weeks to exclude; the SR 307 corridor study for the 2015 widening; GDOT GeoPI project pages for exact completion dates where AARoads gives
only a month. Add each as a column of met/opening_events_v1.csv when confirmed.
### Directive audit
All fixed before any run on real series: events, model, tau grid, checks, verdict rule. The TL run block applies it to AQS PM2.5 first.
