# T39D conditional posterior
Private research history.
New estimator beside the old: common four-site support per pollutant, weighted mid-distribution ranks recalculated for every draw, UTC epoch-aligned complete blocks, fixed availability comparator, exact Betti integral on [0,2]. Block lengths 84,168,336 hours unless explicitly overridden. Partial boundary blocks excluded; internal missing hours remain on the calendar grid.
Minimum 200 common hours and 10 blocks with common observations. Constant marginals, duplicate timestamps and infinite values stop computation. Dirichlet block mass is spread over its calendar hours, then conditioned on complete-case observation. Zero-observation blocks and counts are retained in diagnostics.
Reference event uses first attachment versus induced-mainland MST maximum. Pool threshold .30 and area threshold .25 retain exploratory thresholds from prior work. The longer area domain and common-support estimator prevent direct substitution for earlier outputs.
Posterior grades withheld until exchangeability and seasonal support are justified. Block-length sensitivity is a diagnostic, not a proof. No canonical TeX integration or compilation.
