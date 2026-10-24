# CEAR methodological continuation — audit repair

## Native result
The retrieved neutral-decile CSV is preserved in the numerical audit attached with this note. Of ten deciles, 4 at og, 7 at hh and 5 at wv shift by more than 0.15 micrograms per cubic metre after the original month weighting. Maximum shifts: 0.4232, 0.5174 and 0.3573 respectively (rounded CSV values).
Equal-decile-weight exposed-minus-low contrasts change from 0.5909 to 0.1792 at og, 0.8114 to 0.4144 at hh, and 0.5254 to 0.3512 at wv. These are descriptive summaries of ten decile means, not adjusted hourly regression estimates or intervals. The original standardisation renormalises weights separately where month cells are missing; common support must be audited before interpretation.

## Code defects and validated repairs
1. LG.build supplies LX = log10(X + x0). The old sector_stats logged LX a second time and clipped negative values, destroying its variation. Repair regresses directly on LX.
2. Quarter tables omitted a wholly absent quarter. Repair explicitly reindexes quarters 1 through 4 and leaves the quarter-balanced annual mean undefined if any quarter is missing.
3. Date Local, Site Num and Arithmetic Mean are the actual AQS fields. Repair normalises header spacing and preserves monitor, method, parameter and sampling-duration identities. Repeated pollutant-standard summaries are deduplicated; contradictory values within a monitor-day cause an error rather than arbitrary averaging.
4. A fixed count of 23 observations per quarter is not a universal regulatory completeness test. The repaired output explicitly leaves regulatory completeness unassessed without a sampling schedule.
5. Blocks now use the full calendar, including empty days, rather than joining successive observed neutral-slice dates across gaps.

Validation executed here: known LX slope 0.7 recovered as 0.699924; block intervals finite; a wholly absent third quarter detected; spaced AQS fields recognised; duplicate standard rows removed. Real hourly and annual-data results still require rerunning the repaired audit.

## Reading continuation
Gneiting, Balabdaoui and Raftery (2007), pp. 244–246 and 252–256: a uniform PIT histogram is necessary but not sufficient for ideal forecasts. Check marginal calibration, temporal dependence of PIT and its moments, interval coverage, interval width, log score and CRPS. Prefer sharper forecasts subject to calibration, not tighter intervals alone.
Native phrase co-occurrence analysis used the positive-PMI adjacency and seeded/global PageRank lift formula from hh_reading_graph.py on the attached paper. This was a focused reconstruction of those numerical routines, not a claimed run of the entire repository CLI. The attached CSV records phrases and PDF-page locations. The complete CLI is queued below with the correct delimiter.

hh_reading_graph.py splits --seed on semicolons. Earlier pipe-delimited seed commands produced one literal phrase, disabling meaningful personalisation. A printed --question alone did not verify a successful seeded graph.

## Corrections to prior methodological assertions
Non-separability does not stop fixed linear site and time means commuting: Var(Ay) = A Sigma A transpose. Missingness, conditioning and unequal weights can instead change the target. Removing Tybee defines excess but does not automatically eliminate regional or cross-site covariance.
A confidence interval containing zero does not establish equivalence, absence of transport, or the shared-clock explanation. NaN is unestimated, never NONE.
The Choi ultrafine-particle dilution model is not a PM2.5 mass upper bound, and its within-700-m fit cannot establish physical exclusion at 3.4 km.
The earlier tab:honestdid calculation is only an illustrative bias expansion; a valid HonestDiD analysis requires event-study coefficients and their joint covariance. It is not yet a remedy for parallel trends.

## Next decision
Keep the neutral-slice figure's self-contained judgement provisional. Do not replace the old uncertainty display with adjusted point estimates alone. First inspect common month support; next estimate standardised contrasts and their calendar-block uncertainty; then redraw both panels together and retain the caption backlink.
