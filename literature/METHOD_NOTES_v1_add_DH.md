
## DH -- Did the figures respect the screens? The aggregation audit (tab:aggaudit, v7.100bp)  [chat v1.0.25, 2026-10-16]
### What the screens forbid, stated exactly
tab:acf, tab:sep and tab:screen fix three things: the block of every resampling and the cluster of every variance (no shorter than the dependence lag: PM2.5 48-61 h, counts 8-16 business days, SO2 32 h); the shared regional term before any cross-site contrast (non-separability); and the number of replicates of any contrast between spans. They do not forbid a mean over a span longer than the unit. The earlier phrase `PM2.5 aggregates to the day' means the day is the smallest admissible unit, not the largest permitted span.
### Code trace (hh_fig_neutral_slice.py v0.2; hh_network_profile_fig.py v0.4.1)
- Neutral slice: no aggregation by year. Deciles of X over all neutral-slice hours (about two years), decile means of the hourly excess over ty, Delta and beta with one-day blocks. Excess over ty removes the shared regional term, so Rule 3's cross-site part holds; its seasonal part does not hold by construction -- X depends on wind regime, which is seasonal, so deciles may differ in month composition. Rule 1 fails: one-day blocks against a 48-61 h lag.
- Network profile: no aggregation by year either. Weekday hourly shares pooled within 79-day windows (unit week, admissible). The comparator JS(yr) is ctrl25 against summer24, same season, so Rule 3 holds; but it is one between-year pair, so `less than one ordinary year' rests on n = 1 (Rule 2). The meteorological figure (fig:metequiv) does this properly with 17 consecutive-year pairs from 2008; counts begin in 2024, so a band needs another summer.
- West-side annual means: the one true yearly aggregation, drawn without an interval; its claim (1.54 offset) is computed on 469 paired days. The ">= 50 valid days" rule admits years whose quarters are unevenly covered, which biases a calendar mean toward the covered seasons. Unchecked until hh_aggregation_audit part B runs.
- Night grid: one-week blocks against an 8-16 business-day lag (the text already says the intervals under-cover).
### Verdict
Seven of ten pooled figures pass every applicable rule. Three shortfalls, with remedies and readings fixed before the run (hh_aggregation_audit.py v0.1):
1. Neutral slice: month-standardised deciles; Delta and beta at k = 1, 3, 5. Holds if the standardised curve stays within 0.15 ug/m3 of the raw at every decile and the og-indicator and wv-slope verdicts survive k = 3.
2. West-side: quarter-complete years only; years whose quarter-balanced mean shifts by more than 0.5 are marked.
3. Night grid: 2-week blocks (rerun in hh_night_grid_v02 with --block 10 business days).
4. Network profile: stated as one-pair comparator in the caption until a second pair of summers exists.
### Night transport subset (TL run, 03-07 h local, u < 2 m/s, k = 3)
All nine cells NONE. Arrival shares rose to 25-38% at wv (the geometry the range axiom admits), but T1 and T2 intervals cover zero; hh cells returned nan (too few night hours with hh data), so hh is untested at night, not null. One T3 exclusion at wv-510107 (+0.398 [0.009, 0.811]) without T1 is not a verdict. The foundation status stands.
