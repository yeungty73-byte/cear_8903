# COUNT_NIGHT_REPLACEMENT_v021 QA

Count version 0.2.1; night version 0.2.2. Existing diagnostic runner remains compatible;
its old expected-size banner is obsolete, not an executable validation gate.

Both selftests execute and print their success markers. Synthetic tests cover repeated
blocks, exact business-date lags, ratio guarding, full-day bin partition, two baselines,
joint-channel resampling, half-window drift, and missing-day support accounting.
Live-schema synthetic CSV ingestion and duplicate-export rejection pass.

Synthetic end-to-end sizes: {"loaded_rows": 912, "covariance_rows": 720, "night_rows": 528, "coverage_rows": 16, "joint_correlation_rows": 54}.

No actual local Drakewell result, visual QA, figure replacement or TeX change is claimed.
Covariance intervals are conditional exploratory diagnostics, not formal separability
null tests. Fixed clock bands are sensitivity bins, not measured solar transitions.
Mean shares use jointly complete dates: interpret with the coverage outputs.
Installer checks hashes before overwriting and preserves previous scripts as .bak files.
