## METHOD_NOTES GM -- 2026-10-20 (CEAR v1.0.32, turn 16) -- full-year STOP 2 under v0.2.3, the lag placebo, the QA drop (J5), hourly 2023 missing, delivery rule A3

What ran. patch_ais_pm_v024 was not on disk (turn-15 attachments not placed), so the year ran under v0.2.3 (one harmonic, no holiday
term); re-run under v0.2.4 in the cmd block. Full year lag 0: AIS 361, PM 348, joined 344; blocks 51, rho 0.013, R2 0.272. Model C:
b_logws -0.346 [-0.488, -0.213]; Pr(b < -0.5) 0.016; Pr(b > -0.2) 0.015 -> both regimes excluded (Pr >= 0.98); local share of daily PM2.5
at 1002 = 0.35 [0.21, 0.49]. Lag 1: b_logws -0.077 [-0.215, 0.049], Pr background 0.960, R2 0.099 -- the placebo: yesterday's wind has no
dilution to do and the model says so; the contemporaneous elasticity is a same-day physical effect, not a seasonal confound.
G1 on the year: 8,700 hours, 198 flagged (2.3 per cent), 15 days to drop. J5 (patch v0.2.5): drop the QA days before the join and print them.
Hourly 2023 PM and SO2 do not exist in met/aqs_hourly (2024-2026 only); the event design waits on one AQS sampleData pull (88101, 42401,
site 1002, 20230101-20231231) through the existing pull script, interface printed first (I1).
A3 (delivery): when the GitHub connector is absent, text deliverables go to the CEAR Dropbox folder as one bundle per turn
(perplexity_inbox_<date>_t<n>.md) unpacked by hh_inbox_unpack.py; the next turn verifies by dir.
Still open: fig 10; SO2/traffic space-time (CBPF); SIGNPOST columns; maneuver mode; 2025 columns; W4; log-log plot; Z4; B1; W5 throughput; J5; S2/H1 rerun.
