# R11: empirical support reconciliation

Native analysis of complete repository summary tables, not raw observations or new fits. Input Git blobs reproduced exactly from retrieved text: met/hh_missing_by_sector_v1.csv = 4c5e1f1cb4fe0df5883841b9c880a8f6bc7e7a17; met/hh_increment_by_stability_v1.csv = a03e1ec279fb67b44eec2f12bc870d0c1e6ade51.

Hudson ctrl25 missingness is 78.80% in the port sector versus 65.98% outside, a 12.82 percentage-point gap. Post26: 30.68% versus 16.72%, a 13.96-point gap. Pre26 is 100% missing in both sectors, not a zero response. Woodville ctrl25 reverses the selection: 5.66% versus 28.34%, a -22.68-point gap. Missingness fractions are rounded; reconstructed available counts are approximate.

Summing stability strata gives 367 Ogeecheeton ctrl25 port hours, but the missingness table has 366 total port hours and zero missingness. Hudson ctrl25 gives 54 stability-stratified port hours versus approximately 53 available in the missingness table. These tables cannot be presumed to share the same support. Their generating code, timestamps, sector definitions and exclusions must be reconciled before pooling. No count has been repaired. Smaller post26 counts may reflect exclusions; larger counts require provenance investigation.

Of the 24 nonmissing stability contrasts, four ctrl25 intervals exclude zero, none pre26, and one post26: Woodville C-D, -1.456 [-2.658,-0.018]. This is a pointwise, borderline interval, not a multiplicity-adjusted or causal conclusion. Comparing windows requires joint draws or an explicit contrast estimator; differences of marginal interval endpoints are not a valid substitute.

Reading: Stull, Practical Meteorology, printed pp.2-3, equations 1.3-1.4, defines meteorological direction as wind FROM, with U=-M sin(alpha), V=-M cos(alpha). Use this convention when auditing source-receptor bearings. Retrieved excerpts only, not a completed new graph/radius book pass.

Dropbox direct listing succeeded for /Tim L's audio-textbooks!/Meteorological physics; all three supplied shared-link metadata calls returned HTTP 400. Their targets remain unresolved. The direct shelf listing is not proof of the shared-link identities.

Next empirical operation: reconstruct both tables on identical timestamp keys and document filter attrition before meteorological tensor/topology comparisons. No DL fit, raw-data rerun, manuscript integration or compilation was performed.
