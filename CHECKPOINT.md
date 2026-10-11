# CHECKPOINT.md -- CEAR chat scaffold (write-before-wipe)
Updated 2026-10-11 02:5x CDT (03:5x ET), chat v1.0.14, v10. Read this first in a new chat; it is the state, not the history.

## State of main: d69dd76 = hh_hourly_join.py v3 (KSAV index -1 h, confirmed by the join's print line) + re-run of hh_model, hh_placebo_tau,
hh_fem_receptor_reconcile. The aligned join changed 23,420 lines of hh_hourly_v2.csv. Everything below is the aligned basis; pre-alignment
numbers are in *_prejoin3 copies in TL's home directory and in commits <= ef93294.

## tab:model on the aligned join (hh_model_v2.csv, delta_s +- se; pre-alignment in brackets)
og   none -1.30 +- 0.48 [-1.26]   tybee -0.72 +- 0.30 [-0.80]   loo -0.52 +- 0.19 [-0.58]   221 port x post h
wv   none -0.93 +- 0.49 [-0.99]   tybee -0.43 +- 0.31 [-0.53]   loo -0.18 +- 0.20 [-0.24]   249
hh   none -0.95 +- 0.65 [-0.17]   tybee -0.65 +- 0.49 [+0.13]   loo -0.40 +- 0.40 [+0.30]   122 (was 125); CI spans 0 at 146 days
FEM 1002 (hh_placebo_tau true rows): none -2.37 +- 0.87 [-1.85]   tybee -1.58 +- 0.61 [-1.19]   69 h
Pooled (hh_pool_v2): mu none -1.08 [-2.01, -0.14] P(mu<0) 0.98; tybee -0.60 [-1.33, +0.14] 0.96; loo -0.36 [-1.02, +0.29] 0.92.
Reading: og and wv move by 0.05-0.10; the FEM decrement grows on the aligned wind; hh flips sign but is unidentified. The offset was systematic
and explains nothing. TEMPO field unchanged in character (near-far at P 0.01, all eight placebos negative; no distance decay identified).
FEM reconcile (window means of loc-corrected X minus Tybee; no wind in that estimand): identical to pre-alignment except mean_relh at the
second decimal (RH join shifted with the index) -- as expected.

## Placebo grid on the aligned join (met/hh_placebo_tau_v1.csv; pre-opening data only; xi = Tybee)
fake 2025-07-15: FEM +1.56 +- 0.54 (CI > 0), og +0.05, wv +0.60 +- 0.23 (CI > 0)
fake 2025-09-01: FEM -0.29, og -0.56 +- 0.39, wv +0.15
fake 2025-11-01: FEM -0.69 +- 0.47 [was -1.15, CI < 0], og -0.55 +- 0.32 [was -0.70, CI < 0], wv +0.27 -> both CIs now include 0
fake 2026-01-15 / 2026-04-01: all within +-0.7, CIs include 0
true 2026-07-15: FEM -1.58 +- 0.61, og -0.72 +- 0.30, wv -0.43 +- 0.31
Reading: the November-2025 artefact weakens (points ~75% of true-tau, intervals cover zero) but a July-2025 fake date gives a POSITIVE
interaction on the FEM and wv with intervals excluding zero. Fake dates yield nominally 'significant' interactions of both signs. The v6
finding stands, better stated: with a 13-month pre-period the sector x post interaction is identified from a few summer-vs-summer contrasts
and is not dated to tau by this design. Only the two-year pre-period (PurpleAir 2024) or an external dose series (GPA gates / NPMRDS) dates it.

## Instruments (TeX methods paragraph; AQS method/qualifier fields, met/wind_audit_*_v1.csv)
KSAV: ASOS, 10 m, ice-free sonic, 2-min average at HH:53, whole knots, nothing between 0 and 3 kt; met/ksav_hourly.csv label = END of hour
(now shifted -1 h in the join). AQS 1002/0021: RM Young 81000 3-D sonic, hourly vector mean, knots, SX siting flag on 71/84/99.9% of 1002
hours 2024/25/26; label = START. Direction agreement aligned: median 8 deg, 94.5% within 30, offset +0.8 deg. Speed 1002 = 0.34 + 0.34 x KSAV,
sector-dependent ratio 0.24-0.37 from S-SW vs 0.52-0.61 from N-E -> sheltered mast, not calibration or transfer. SO2 42401 MDL 2 ppb; 2026
below MDL at both sites; share >= MDL at 1002 24% -> 15% -> 2%.

## Housekeeping: root-level duplicates of the audit tables and *_stdout.txt removed 02:36; .gitignore now covers *_stdout.txt, *_prejoin3.csv,
__pycache__/, *.pyc. met/ksav_1min_hourly_v1.csv stays uncommitted until the knots fix (speeds are knots). open_data/ stays local.
Attachments from the assistant did not reach TL's Downloads twice tonight; CHECKPOINT v10 was written from a PowerShell here-string instead.

## TL to do, in order
1. Attach hh_grab_met_inputs.py (knots fix in reduce_asos). 2. Attach hh_preliminary_analysis.tex v7.73 -> v7.74 edit set: tab:model + FEM
row re-stated on the aligned basis with the shift named in the caption; placebo paragraph adds the July-2025 positive; methods paragraph on
the two anemometers; SO2 below-MDL footnote. Nothing else moves. 3. purpleair_pull.py back to 2024-06 (two-year pre-period) -- ranked item 1.

## Rules
Nothing survives a wipe unless pushed or attached. Scripts and tables in the same commit. No TeX number without a met/ row. One basis per
contrast; name the estimand; every interaction gets a placebo date before it is read as an effect. Pull before commit. Author-facing notes are
% comments. Wind source is part of the estimand: say which anemometer labelled the hour. An unidentified estimate is reported as unidentified,
never as a null. A regulatory series that changes character across a year boundary is a data-quality question first. Before joining two
hourly sources, state each one's label convention in the script header. A placebo grid is read in both directions: a fake date that produces
a 'significant' interaction of either sign is evidence against the design, not for the effect.