# Harambee House preliminary analysis — data quality, dependence, directional contrast
Generated 2026-10-02 (CST) from hh_hourly_v2 (11,712 hours, 2025-06-01 → 2026-10-01 UTC), TEMPO scan-hours, HMS smoke days.
Intervention: Brampton Road Connector opening 2026-07-15. Windows: post26 = 2026-07-15→10-01 (79 d); pre26 = the 79 d before; ctrl25 = same calendar window 2025.
Smoke days (HMS, any density over Chatham) excluded from PM2.5 contrasts: [datetime.date(2025, 6, 1), datetime.date(2025, 6, 2), datetime.date(2025, 6, 3), datetime.date(2025, 11, 20), datetime.date(2026, 3, 22), datetime.date(2026, 4, 23), datetime.date(2026, 4, 24), datetime.date(2026, 4, 26), datetime.date(2026, 7, 31), datetime.date(2026, 8, 26), datetime.date(2026, 8, 29)].

## 1. Coverage
| ym      |   pm25_ogeecheeton |   pm25_hudson |   pm25_woodville |   pm25_tybee |   no2_ogeecheeton |
|:--------|-------------------:|--------------:|-----------------:|-------------:|------------------:|
| 2025-05 |               1    |          1    |             0    |         1    |              0    |
| 2025-06 |               1    |          1    |             0    |         1    |              0.3  |
| 2025-07 |               1    |          1    |             0.01 |         1    |              0.26 |
| 2025-08 |               1    |          0.28 |             1    |         1    |              0.14 |
| 2025-09 |               1    |          0    |             0.97 |         0.99 |              0.27 |
| 2025-10 |               0.76 |          0    |             1    |         1    |              0.18 |
| 2025-11 |               1    |          0    |             1    |         1    |              0.25 |
| 2025-12 |               1    |          0    |             1    |         1    |              0.14 |
| 2026-01 |               1    |          0    |             1    |         0.99 |              0.16 |
| 2026-02 |               1    |          0    |             1    |         1    |              0.2  |
| 2026-03 |               1    |          0    |             1    |         1    |              0.25 |
| 2026-04 |               1    |          0    |             1    |         1    |              0.28 |
| 2026-05 |               1    |          0    |             1    |         1    |              0.23 |
| 2026-06 |               1    |          0    |             1    |         0.99 |              0.29 |
| 2026-07 |               1    |          0.42 |             0.99 |         1    |              0.31 |
| 2026-08 |               1    |          0.88 |             0.89 |         1    |              0.24 |
| 2026-09 |               1    |          0.79 |             0.99 |         1    |              0.24 |
| 2026-10 |               1    |          0.9  |             0.5  |         1    |              0    |

Hudson Hill has no PM2.5 from 2025-09 to 2026-06, so it has no pre26 baseline and only a 2025 seasonal control. TEMPO scan-hours cover ~25% of hours (daylight, cloud-free).

## 2. Window comparability (meteorology and wind regime)
| win    |   hours |   smoke_h |   ws_ms |   relh |   tmpf |     calm |   port_og |   port_hh |   port_wv |   pm25_ogeecheeton |   pm25_hudson |   pm25_woodville |   pm25_tybee |
|:-------|--------:|----------:|--------:|-------:|-------:|---------:|----------:|----------:|----------:|-------------------:|--------------:|-----------------:|-------------:|
| ctrl25 |    1896 |         0 |    2.91 |  77.06 |  78.76 | 0.124006 |      0.19 |      0.13 |      0.26 |               5.66 |          4.59 |             6.04 |         5.02 |
| other  |    6028 |       192 |    3.26 |  70.66 |  62.57 | 0.137427 |      0.11 |      0.12 |      0.12 |               7.08 |          4.93 |             7.2  |         6.09 |
| post26 |    1892 |        72 |    2.82 |  77.71 |  80.93 | 0.150714 |      0.12 |      0.09 |      0.14 |               4.98 |          3.54 |             4.82 |         5.61 |
| pre26  |    1896 |         0 |    3.29 |  73.23 |  77.59 | 0.115506 |      0.08 |      0.08 |      0.09 |               4.95 |        nan    |             4.54 |         4.79 |

Port-direction share fell from 0.19/0.13/0.26 (ctrl25) to 0.12/0.09/0.14 (post26) at Ogeecheeton/Hudson/Woodville. Any raw pre–post difference therefore mixes a wind-regime shift with any source change. All contrasts below are within-wind-sector.
Tybee (background reference) rose 5.02→5.61 µg/m³ while the three HH sites fell; correlation of each HH site with Tybee by window:
| win    |   corr_tybee_ogeecheeton |   corr_tybee_hudson |   corr_tybee_woodville |
|:-------|-------------------------:|--------------------:|-----------------------:|
| ctrl25 |                     0.75 |                0.74 |                   0.77 |
| other  |                     0.67 |                0.89 |                   0.6  |
| post26 |                     0.8  |                0.56 |                   0.79 |
| pre26  |                     0.68 |              nan    |                   0.59 |

## 3. Difference-in-differences: (port − non-port)_post26 − (port − non-port)_baseline
Day-block bootstrap (resample calendar days), 95% percentile CI. PM2.5 excludes HMS smoke days.
| site        | baseline   | measure          |   did_port_vs_nonport |   ci_lo |   ci_hi |   days |
|:------------|:-----------|:-----------------|----------------------:|--------:|--------:|-------:|
| ogeecheeton | ctrl25     | pm25             |                 -2.35 |   -3.85 |   -0.96 |    155 |
| ogeecheeton | ctrl25     | pm25_minus_tybee |                 -0.78 |   -1.42 |   -0.24 |    155 |
| ogeecheeton | ctrl25     | tempo_no2_1e15   |                 -0.34 |   -1.15 |    0.36 |    136 |
| ogeecheeton | pre26      | pm25             |                 -1.26 |   -2.49 |   -0.07 |    155 |
| ogeecheeton | pre26      | pm25_minus_tybee |                 -0.2  |   -0.86 |    0.51 |    155 |
| ogeecheeton | pre26      | tempo_no2_1e15   |                 -0.78 |   -1.82 |    0.2  |    148 |
| hudson      | ctrl25     | pm25             |                 -0.63 |   -2.71 |    0.94 |     98 |
| hudson      | ctrl25     | pm25_minus_tybee |                 -0.37 |   -1.55 |    0.9  |     98 |
| hudson      | ctrl25     | tempo_no2_1e15   |                 -0.26 |   -1.03 |    0.47 |    133 |
| hudson      | pre26      | pm25             |                nan    |  nan    |  nan    |      0 |
| hudson      | pre26      | pm25_minus_tybee |                nan    |  nan    |  nan    |      0 |
| hudson      | pre26      | tempo_no2_1e15   |                 -0.65 |   -1.75 |    0.35 |    144 |
| woodville   | ctrl25     | pm25             |                 -2.19 |   -3.59 |   -0.77 |    137 |
| woodville   | ctrl25     | pm25_minus_tybee |                 -0.2  |   -0.86 |    0.54 |    137 |
| woodville   | ctrl25     | tempo_no2_1e15   |                 -0.06 |   -0.72 |    0.56 |    133 |
| woodville   | pre26      | pm25             |                 -1.87 |   -3.3  |   -0.5  |    153 |
| woodville   | pre26      | pm25_minus_tybee |                 -0.6  |   -1.39 |    0.16 |    153 |
| woodville   | pre26      | tempo_no2_1e15   |                 -1.03 |   -2.01 |   -0.14 |    143 |

Reading: PM2.5 shows a consistent negative DiD against the 2025 seasonal control at Ogeecheeton (−2.35 [−3.85, −0.96]) and Woodville (−2.19 [−3.59, −0.77]); the Tybee-adjusted version shrinks to −0.78 and −0.20, and against the spring-2026 baseline the Tybee-adjusted estimates are not distinguishable from zero. TEMPO NO2 shows the expected directional signature in every window (port-sector scans carry ~1.0–1.5e15 molec/cm² more NO2 than other sectors), and the post-opening DiD is negative at all three sites but its CIs include zero except Woodville vs pre26 (−1.03 [−2.01, −0.14]).

## 4. Interpretation limits (to be absorbed by the formal model)
- Region-wide decline: NO2 fell ~20% at every site including Tybee between the 2025 and 2026 windows, in all wind sectors. Candidate causes: TEMPO processing/calibration drift within V04, regional emissions, meteorology. TEMPO processing_version must be read from file attributes before this is interpreted.
- Tybee divergence: Tybee PM2.5 moved opposite to the HH sites. Either a Tybee sensor change or a genuine coastal effect; AQS 2026 comparison (epa_pm25_2026.csv) is the check.
- Hudson Hill is uninformative for pre–post PM2.5 until the 2025-09→2026-06 outage is explained.
- Effective sample: hourly ACF(1) ≈ 0.86–0.89; cross-site anomaly correlation up to 0.88. Treat the three HH sites as one correlated cluster, not three replicates.
- Post window is 11 weeks. Seasonal control is one year only.

## 5. Next steps
1. Read TEMPO processing_version per granule; stratify NO2 by version.
2. Pull AQS/AirNow 2026 for L&A and Market Street; recompute PA bias by window; check Tybee.
3. Formal model: hourly PM2.5 (and NO2 scan-hours) ~ site × wind-sector × period + meteorology (ws, RH, T, stability, solar) + smoke flag + hour-of-day × month, AR(1) or block-bootstrap errors, Tybee as covariate rather than subtraction.
4. Extend post window as data accrue; re-run monthly.
