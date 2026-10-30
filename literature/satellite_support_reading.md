# Satellite observation support: native source review and empirical summary analysis

Native work completed before the local handoff:
- Examined hh_hourly_join.py (blob c4fc0996b5b23a3bf9977aa7185576ad0299b17a) and sat_batch.py (blob 364c4aded9e1ccb3e3837034e00ebb1240e340c6).
- Reconstructed the complete committed hh_tempo_sector_v2.csv and verified blob 06f10cbf71a63d01c19807173a6c5d396e527378 before computing the summaries below.
- Executed tests for explicit good-flag handling,legacy hourly averaging,missing-hour preservation,and the possibility that independent nearest latitude/longitude selection chooses an absent coordinate pair. The last is a synthetic counterexample,not a claim that the actual TEMPO grid has that defect.

The producer selects latitude and longitude independently from accepted TEMPO coordinates and averages selected no2_trop rows by floored UTC hour. It discards file IDs and observation counts in the wide panel. sat_batch retains file IDs in the pixels table,but does not export footprint corners or vertical averaging kernels in the reduced columns inspected here. This is gridded column support,not a ground point measurement.

Native empirical support counts (port / other hours):
Ogeecheeton:ctrl25 82/339;pre26 40/456;post26 47/423.
Hudson:ctrl25 56/343;pre26 42/443;post26 51/407.
Woodville:ctrl25 108/291;pre26 41/444;post26 52/402.
Port shares for ctrl25->post26 are19.4774%->10.0000%,14.0351%->11.1354%,27.0677%->11.4537%,respectively. These are descriptive counts,not effective sample sizes or posterior probabilities.

The legacy sector table's Tybee means can omit missing Tybee values even though the site mask is fixed;differences of reported marginal means must not be advertised as verified paired-hour contrasts. The native CSV delivered in the conversation labels this limitation explicitly.

Reading basis:staged Gneiting2002 excerpt and primary text examined in the preceding turn. The excerpt's full-symmetry/Lagrangian discussion motivates distinguishing metric choice from advection and observation support. The CMD runs the existing hh_reading_graph.py and hh_reading_radius.py over that SOURCE excerpt,not this authored note. Existing points in Euclidean coordinates do not imply a convex study domain or a convex hyperparameter posterior;arbitrary graph-distance substitution can violate positive definiteness.

The local computation scans the staged raw pixels in chunks,reconstructs the exact legacy cell selection,retains granule IDs,counts duplicate/conflicting keys,quantifies pair overlap and time gaps,and compares reconstructed hourly NO2 values with the canonical panel. It does not fetch data,hydrate online-only files,mutate raw inputs,refit models,or silently replace their observation operator. A reproduction mismatch is reported,not repaired by rescaling.

This note and executable audit are a scoped development commit. No manuscript or master-note contents are replaced remotely. The published evidence does not establish non-Euclidean topology,successful covariance estimation,or a causal effect.
