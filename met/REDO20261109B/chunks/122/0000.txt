## METHOD_NOTES GL -- 2026-10-20 (CEAR v1.0.32, turn 15) -- S2 two harmonics, H1 holidays, X1 Christmas contrast, STOP 2 sequence

Gate (ais_season_gate_stdout.txt): R2 0.24 -> 0.56 (transit) and 0.18 -> 0.68 (hotel) with the semi-annual harmonic; residual rho
0.80-0.86 -> 0.42-0.52. Rules: S2 every daily model carries cos/sin at 365.25 and 182.6 days (patch_ais_pm_v024); the GI cos/sin verdicts
are withdrawn as season statements. H1 holiday indicator (12-24, 12-25, 12-26, 01-01, 07-04, 11-23). X1 the Christmas contrast: 12-25 and
12-26 with hotelling at the December mean and transit at a quarter of it; PM at 1002 against the surrounding fortnight by wind sector; two
days give a direction, not a verdict. EN two-week blocks for daily vessel-hour series (rho 0.42-0.52); one-week for PM (rho near 0).
Assumptions and checks: harmonic form checked by the binned monthly means (the two peaks show directly); holiday set a priori, with
leave-one-holiday-out as the check; Aug 9 - Sep 30 absent from the native sample, replaced by the local run on the CSV.
