# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 02:0x CDT (03:0x ET), chat v1.0.14, v9. Read this first in a new chat; it is the state, not the history.

## FIRST ITEM (v9): a one-hour timestamp offset runs through every KSAV join
hh_wind_audit.py on TL's raw AQS JSON + met/ksav_hourly.csv + met/ksav_1min_hourly_v1.csv (met/wind_audit_lag_v1.csv): ISD hour t agrees best with
AQS 1002 hour t-1 (r 0.739 vs 0.719 at lag 0; within-30 0.850 vs 0.836) and with the 1-min hour mean at t-1 (r 0.870 vs 0.867); the 1-min hour
mean and AQS agree at lag 0 (within-30 0.945, median 8.0 deg). ksav_hourly's label is therefore the END of the hour (the HH:53 ob rounded up)
while AQS and the 1-min file label the START, and hh_hourly_join.py floors PurpleAir to the start. Consequence: in hh_hourly_v2.csv the wind
paired with PM hour t is the wind of hour t+1; the sector label, met_cell and calm flag in eq:site, the FEM reconcile, the SO2 port split and
the met-equivalence windows all inherit it. Hourly autocorrelation keeps the damage modest, but it is systematic. Fix: hh_hourly_join.py shifts
KSAV by -1 h (or takes direction/speed from the 1-min hour mean where it exists, 2025-06 onward); re-run hh_model, placebo, met-equivalence,
FEM reconcile; diff every met/ table against its v1. Nothing in the TeX changes until that re-run is read.

## Wind: what the raw files say (met/wind_audit_*_v1.csv)
- Instruments: KSAV ASOS ice-free sonic (Vaisala 425NWS class), 10 m, 2-min average reported at HH:53 in whole knots, nothing between 0 and 3 kt;
  AQS 1002/0021 RM Young 81000 3-D sonic, hourly resultant (vector) mean in knots, mast height not in AQS; SX 'Does Not Meet Siting Criteria' on
  71/84/99.9% of 1002 wind hours 2024/25/26 (0021 0/54/99.9%). Method code 066 unchanged all years.
- No direction offset: circular mean 1002 - KSAV(1-min) = +0.8 deg; every 30-deg sector within +-7 deg; circular sd 16 deg.
- Speed is a sheltered-site relation, not a gain: 1002 = 0.34 + 0.34 x KSAV (r 0.72); 0021 = 0.55 + 0.34 x KSAV. Ratio by upwind sector at 1002:
  0.55-0.61 from N-E, 0.46-0.56 from W-N (port sector 330-000: 0.52-0.56), 0.24-0.37 from S-SW -> an obstruction SW of the mast. Ratio lowest
  18-05 LT (0.36-0.43) and in JJA (0.40), highest SON (0.49): leaf-season sheltering + nocturnal decoupling. 0021 shows neither pattern.
- Co-movement on the hour mean: r of hourly changes 0.55, same sign 81% when |dKSAV| > 1 m/s, P(1002 top decile | KSAV top decile) 0.60.
  On the 2-min ISD ob the change-correlation is 0.24: most apparent instability is ISD sampling, not the sensors.
- Aligned Port_s label (1-min hour mean vs 1002): kappa la 0.76, og 0.80, hh 0.71, wv 0.82; 78-83% of KSAV port hours confirmed (hh 66%).
  v0.1's 0.51-0.65 was depressed by the hour offset and the 2-min sample. KSAV remains the labeller of record (sited, 10 m, 2008-2026); the
  1002 refit stays a sensitivity row with the SX caveat; the 'agree' rows (6 port x post hours) are not numbers of record.

## SO2 (met/so2_mdl_v1.csv): MDL 2 ppb at both sites, method 060 all years. Share of hours >= MDL at 1002: 24% (2024) -> 15% (2025) -> 2% (2026);
0021: 6% -> 5% -> 0.2%. The 2026 series lies below MDL; its median (1.1 / 0.1) is zero-drift and carries no information. What is real is the
collapse of above-MDL hours, which began 2024 -> 2025, before the connector; cause unassigned (emissions, met, siting -- SX also on 1002 SO2 in
2024). The earlier 'instrument change' reading is withdrawn; so is any SO2 number for the TeX beyond this paragraph.

## Still true from v6-v8
Placebo tau 2025-11-01 reproduces the true-tau interaction; the measured quantity is a 2026-vs-2025 port-sector difference. 1002 wind ends
2026-08-01 (re-pull in November). FRM control: L&A top-tercile contrast 2024 -1.42, 2025 +2.80 [1.37, 4.31], 2026 -1.25; Mercer - L&A -1.54,
L&A-sector days -0.37 [-0.68, -0.05] all months, +0.03 summer. met/ksav_1min_hourly_v1.csv speeds are KNOTS (reducer bug; direction fine).

## TL to do, in order
1. Copy the attached hh_wind_audit.py + met/ tables into the repo, commit; python hh_wind_audit.py selftest; python hh_wind_audit.py;
   git diff --stat met/wind_audit_*  (expect no diff).
2. hh_hourly_join.py v3: KSAV shifted by -1 h (or 1-min hour mean where it exists) + knots fix in hh_grab_met_inputs.py reduce_asos;
   then re-run join -> model -> placebo -> met-equivalence -> FEM reconcile.
3. Commit met/ksav_1min_hourly_v1.csv only after the knots fix (or now, with the unit named in met/README.md).
4. purpleair_pull.py back to 2024-06 (two-year pre-period) -- ranked item 1 unchanged.
Note: the GitHub connector was unavailable in the turn that produced these files; they were delivered as attachments and TL commits them.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand: say which anemometer labelled the hour. An unidentified estimate is reported as unidentified,
never as a null. A regulatory series that changes character across a year boundary is a data-quality question first. Before joining two
hourly sources, state each one's label convention (start, end, or observation time) in the script header.
