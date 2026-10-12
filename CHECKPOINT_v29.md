# CHECKPOINT_v29.md -- CEAR chat scaffold, v29 (2026-10-12 00:1x CDT / 01:1x ET, chat v1.0.17)
Read CHECKPOINT.md (v28 and earlier) first, then this file. Kept separate so the long file is not re-pasted through the connector.

## State of main at a8279c7
TeX on main = analytic v7.80 (TL web upload fa0d048; 320,280 chars, sha1 585bc4c381e8): Section 8 = eq:system in six subsections
8.1 Route adoption and route availability | 8.2 Network flow and freight dose | 8.3 Emission and dispersion field | 8.4 Receptor measurement
and calibration | 8.5 Bayesian attribution (tab:attrib) | 8.6 Environmental-justice decision; each ends in an identification-status Reading.
Figures: hh_figures_v2.py v0.3 (v0.1.2 encoding = Figs 6-9; white ground via hh_style; figure-level legends below the axes; QA = text overlap
+ legend-over-axes). hh_fig_met_equivalence.py v0.2. hh_style.py v0.1. Figure PDFs/PNGs re-exported by TL (fa0d048).
SO2: hh_so2_episode_sector.py (TL run, so2_sector_stdout.txt in repo; met/so2_episode_*_v1.csv NOT yet committed) and hh_so2_offset.py
(TL run; met/so2_offset_monthly_v1.csv, met/so2_bearing10_v1.csv NOT yet committed).

## The SO2 reading (both runs)
Share >= MDL rose in every wind class in 2024-09..2025-02 (1002 wind: GCT 0.37->0.76, OT 0.15->0.50, calm 0.05->0.41, other 0.07->0.56;
KSAV within 0.1); monitor 0021 flat (0.059->0.076) -> in-situ or very local by the script's rule.
Instrument: monthly p05 floor 1.1 (2024-01) -> 1.9 ppb (2025-01), 0.0 in 2025-02, 0.1 (2025-07) -> 1.0 (2026-07), -0.4 in 2026-08: zero
drift ~0.1 ppb/month between re-zeroings; the 2025-01 floor sits at the MDL. Offset-corrected episode share 0.04-0.18 vs 0.02-0.10 before.
Source: hours >= 10 ppb at bearing 5-45 deg from 1002 (10-deg bins: 26%, 54%, 36%, 15% of hours; p99 37-60 ppb; all other bins <= 6%); the
same bins held such hours in quiet 2024 (bin 20 excess +0.10 [-0.07, 0.28]) -> persistent, not new in 2024-09; GCT-class share peaks midday
(0.90 vs 0.66) with no weekday/weekend difference (0.76 vs 0.80) -> elevated continuous point source (fumigation signature). From 2025-10 no
hour >= 10 ppb in any month and p99 <= 3.1 -> the floor is real and offset-robust: the NNE source ceased (or stopped reaching 1002) in
2025-10, one month after the lay-berth month (2025-09: 5% of hours >= 10, p99 21). Neither the lay berth nor the connector.
Consequence for attribution: a fifth row in tab:attrib, 'non-port point source ceased', dated 2025-10, two months before the GCT-sector
PM2.5 onset of 2025-12-01 on every grid; not separated from terminal operations / route relocation, but the only candidate with a date.

## Delivered this turn
hh_preliminary_analysis_v781.tex (chat file; 324,830 chars, sha1 21f49e632901) = main's v7.80 + remark 'Placing the SO2 episode' (8.4) with
both runs' numbers, tab:attrib fifth row, 8.2/8.4 status lines, one localstatus4 row, stamp a8279c7. TL copies it over
hh_preliminary_analysis.tex and commits with the six met/so2_* CSVs and so2_offset_stdout.txt.

## Next
1. TL: copy v781, hash check 324830 21f49e632901, Overleaf, commit TeX + PDF + log + met/so2_episode_{sector,class,diurnal,0021}_v1.csv +
   met/so2_offset_monthly_v1.csv + met/so2_bearing10_v1.csv + so2_offset_stdout.txt.
2. Name the NNE source: hh_so2_point_sources.py -- EPA NEI facility-level SO2 (Chatham, 2020 and latest) with coordinates; bearing and
   distance from 1002 (needs the 1002 coordinates from met/aqs_monitors_chatham_v1.csv); shortlist the facilities inside 5-45 deg within
   10 km; then a dated footprint (permit, closure, fuel switch) for autumn 2025 with a URL per rule v26.
3. Captions of Figs 1-14 rewritten in the object -> diagnostic -> status form (v7.82).
4. hh_model.py --channel a|b for wv and hh. 5. Repo audit of met/ in a fresh chat. 6. Owed from outside unchanged.

## Rules added in v29
A share-above-detection-limit statistic is read only after the instrument's monthly floor (p05) is tabulated; a floor that drifts toward the
limit makes the share a calibration record, not an air record, and offset-robust exceedances (>= 5x MDL) are read instead.
A deliverable TeX carries its version in the file name (hh_preliminary_analysis_v78x.tex) and its expected length and sha1 in the message,
and the block checks the hash before anything else runs; the Downloads collision of 2026-10-11 is why.
A 'web upload' commit is read file by file before its content is assumed (fa0d048 did carry the analytic TeX; it did not carry the CSVs).
