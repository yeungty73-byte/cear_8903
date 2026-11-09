# HN30: input contracts, not a promoted model

Status: checkpoint on top of e1ae687a (HN29). The posted RUN_HN28 log repeats the completed c409f94e execution; do not request another HN28 fit.

`hn30_input_contract.py` is a small, natively self-tested helper (`python hn30_input_contract.py` prints PASS). It is not an integrated or validated sampler and promotes no model.

What the fixture tests verify:

1. `exposure_sum` keeps an observed zero product as zero, while a missing traffic value or a missing kernel weight leaves that hour unavailable (`X_available = False`). Stations must be explicit and distinct; a requested station absent from either input is rejected rather than silently dropped. Duplicate source timestamps, infinite values, and negative traffic or kernel values are rejected.
2. `exact_hour_pairs` returns previous/current row indices only where the same site is observed at consecutive exact hours. Pairs never bridge a time gap or a site boundary. Within-site timestamps must be unique and increasing; unsorted input is rejected.

Limitations to state before any inference built on this:

- Strict all-station availability is a complete-case choice. Report the support lost and the selection risk it introduces before reading coefficients from the retained hours.
- Using exact-hour pairs alone defines a conditional transition likelihood. It discards segment-start contributions and is not the full latent hourly process. A repair must explicitly choose and test either this conditional model or a missing-state model; neither is to be called equivalent to the old construction.
- Existing coefficient grades, contribution magnitudes and residual patterns remain provisional under the old gap and exposure construction.

No new fit, literature graph, TeX compile or canonical promotion occurred in this checkpoint. All prior output files and stashes are preserved.
