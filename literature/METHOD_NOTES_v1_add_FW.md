## METHOD_NOTES add FW -- 2026-10-20 05:20 CDT (06:20 EDT) (CEAR v1.0.31)  [private]
### AIS 2023: the full year is on disk
358 daily files streamed overnight through autopush (met\ais_hourly_2023_v1.csv, 2.58 MB, 365 days). Per-day frame points run 30,000-80,000
with a seasonal rise from about 55,000 in January-February to 70,000-80,000 in April-May and October-November; days with fewer than 120
hour x class rows are receiver gaps (2023-01-28 with 75 rows, 02-13 with 72, 03-18 with 60, 06-21 with 90) and are dropped by rule V1,
not imputed. 2024 stays blocked on the stale listing; 2025 runs next.
### Native analytics on the January month (the only AIS month in the sandbox)
734 hours, 31 days, 7,159 vessel-days (6,246 cargo, 913 tanker). Cargo vessels present per hour: mean 35, sd 13; tankers 5; vessels
hotelling at Garden City Terminal 17 per hour. Weekday against weekend, Bayesian bootstrap over 31 day blocks, 4,000 draws, ratio minus
one: cargo +0.004 [-0.27, +0.20], Pr(weekend lower) 0.48; tanker +0.12 [-0.21, +0.62], Pr 0.28; GCT hotelling +0.07 [-0.19, +0.24],
Pr 0.25. Verdict: UNRESOLVED on every class -- there is no weekly cycle in ship traffic that the data can see, where the TADA heavy-truck
counts have a strong one (tab:tadawin). Consequence for the attribution logic: a weekday/weekend contrast in receptor PM separates
road freight from ship traffic, because only the former varies by weekday; rule V6, the weekend contrast becomes a discriminating
instrument between the two sources and is added to tab:remedy's design.
Diurnal: cargo present 16 at 00h against 26-42 at every other hour; hotelling 7 against 12-21. The 00h dip is a file-boundary
artefact candidate (each daily zip opens at 00:00 UTC, 19:00 EST, and the first hour of a file is thin); rule V4 drops hour 0 and
rescales until the vesselday first_in times settle it. Dwell per vessel-day: median 3.9 h cargo, 4.0 h tanker, 90th percentile 9.2 h,
maximum 18.6 h; log-dwell skew -1.8 and -2.0, KS against lognormal p < 0.001 -- the truncation at the calendar-day boundary, not a
process law, so dwell is a per-day exposure count, never a distribution to be fitted. 3,443 of 7,159 vessel-days (48 per cent) include
GCT hotelling.
### The full-year link, written as a script (hh_ais_pm_2023.py v0.1, rules V1-V6 in the docstring)
Daily exposure = vessel-hours by class, moving and hotelling; join to 1002 POC-3 valid=Y daily PM and KSAV 2023 daily wind (speed,
port-sector share, precipitation); log PM on the exposures with one harmonic and weekday dummies; BB over weeks with the EN block
rule; verdicts by the grading rule. Selftest recovers a planted hotelling effect (the fixture's moving and hotelling columns are
collinear by construction, which fires the V5 warning; the real split is printed). The native run waits for the 2.58 MB table, which
the connector cannot pass; TL's run block below does it in one line.
### Opening windows, Y + R
2023-07-26 SPIKE-REFRACTORY again (n 593, Pr_c_pos 0.958, Pr_b_neg 0.999) -- fifth agreement; 2026-07-15 TOO-THIN at n 460 even with the
49 raw days (95 post-days against the rule's floor). The 2026 window is parked until the certified series extends.
### Directive 1
Not kept this turn: the reading budget went to the January analytics and the join script; Ferguson Section 5 and the BART review are
the two readings owed.
