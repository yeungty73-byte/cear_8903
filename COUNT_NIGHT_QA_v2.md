# Count and night diagnostics: QA record

Delivered versions: hh_count_septest.py v0.2 and hh_night_grid_v02.py v0.2.1.
No figures, compiled TeX, or actual Drakewell results were generated. Visual QA is not claimed.

Passed tests:
- Duplicate bootstrap block selections retain their frequency (known means 2, 14/3, 10).
- Lag endpoints use exact business dates; gaps cannot become artificial neighbours.
- Lag endpoints remain in a single window.
- Analytically separable moment fixture returns kappa 1 and zero asymmetry.
- Near-zero separability denominator produces NaN, not an unstable ratio assertion.
- Known asymmetric covariance moments preserve asymmetry.
- All four clock bins partition the 24 hours exactly.
- Every direction's mean bin shares sum to 1 in a complete synthetic dataset.
- Second baseline and half-window drift rows are present.
- Shared bootstrap selections preserve synthetic cross-channel correlation.
- A missing station-direction-day reduces joint support and is reported.
- A live-schema synthetic CSV ingestion succeeds; duplicate exports are rejected.

End-to-end synthetic dimensions: 912 input weekday rows, 720 covariance rows,
528 night rows, 16 coverage rows, 54 joint-correlation rows, 64 proxy rows.

Limitations: actual local file coverage remains to be checked. Covariance intervals condition
on estimated standardization; they are diagnostic, not calibrated separability hypothesis tests.
Calendar-aligned block lengths 1/2/4 weeks are sensitivity specifications, not optimality claims.
Common-day night comparisons change the support relative to available-day v0.1 summaries;
coverage CSVs must accompany interpretation. Heavy hourly allocation remains a proxy.
