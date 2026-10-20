## METHOD_NOTES GC -- 2026-10-20 (CEAR v1.0.32, turn 5) -- V6 decided on 191 days; pushdoc and radius repaired; what the year log shows

V6 decided (ais_v6_weekday_gate_stdout.txt; data met/ais_vh_daily_jan_jul_from_log_v1.csv, transcribed from the autopush log lines).
Month means removed; Bayesian bootstrap over 28 calendar weeks; weekend minus weekday. Transit vessel-hours: -33.1 per day
[-50.1, -18.1], Pr(> 0) = 0.000, SUPPORTED_NEG, a 7.7 per cent weekend deficit; hotelling: +0.3 [-34.6, 31.2], Pr 0.51, UNRESOLVED,
flat. Consequence: "ships keep no week" (v0.1 V6) is false for transits and true for hotelling. The weekday dummies therefore cannot
separate ship transits from trucks; they can separate hotelling from both, which is the term tab:vesselso2 predicts positive anyway.
hh_ais_pm_2023_v02 keeps the dummies and reports the exposure-side weekday means (already printed); the caption rule for the AIS-PM link
reads: hotelling is weekday-orthogonal by measurement, transit is not. Caveat carried: the log lines pool classes; 'other' (marina)
rises at weekends, so the cargo-only transit deficit is at least 7.7 per cent; the class split runs on the year file at STOP 2.

Short files. Four days in Jan-Jul have total vessel-hours below 0.75 of the 15-day rolling median: 01-28 (1426), 02-13 (1594),
03-18 (1274), 06-21 (1364); 06-22 has an hour-0 share of 0.004, so the 06-21 outage ran past midnight UTC. These are receiver days,
not vessel days; hours_present and G1 drop them in the daily link, and they are listed here so the caption can cite the count.
vh_unknown peaks at 24-33 per day on 05-04 to 05-11 and 05-26/27 (about 1 per cent), under the FZ action line.

Seasonality. Monthly mean transit 365 (Jan) -> 539 (Apr) -> 356 (Jul 1-14); hotelling 1846 (Feb) -> 2347 (May). The one-harmonic
seasonal term of V2 is too stiff for a spring peak with a July trough; next patch adds the second harmonic (cos 2, sin 2) with the
assumption check: compare BB R2 with and without it, keep it if the adjacent-week residual rho falls.

Tooling repairs with witnesses. P1-P2 (patch_pushdoc_v03): cmd.exe does not expand wildcards and v0.2 tested arguments literally, so
"text_lit\graph\*radius_v1.md" was skipped in two consecutive pushdoc runs; v0.3 globs, de-duplicates, and resolves a bare name through
inventory\inventory_3roots.csv (root == repo) before skipping, printing the resolution. Native test: a glob and a bare name both resolved;
a true absentee still skipped. R6-R7 (patch_radius_v011): see READING GC. Assumption behind P2: the inventory is current -- it is refreshed
after every pull (turn 4 cmd block), and a stale hit is printed, not silent.

Still open and unchanged: fig 10 year aggregation; SO2 and traffic space-time diagnostics; six prose columns into SIGNPOST boxes;
maneuvering mode; second harmonic; class-split V6 at STOP 2.
