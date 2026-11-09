
## METHOD_NOTES add DX -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. R9 (Bayesian decision rule; amends the frequentist verdict wording of DM, DO, DP, DU, DV, never edits them)
For every contrast theta with estimate t and 95 % block-bootstrap or CR1 interval [lo, hi]: se := (hi - lo) over 3.92; posterior under a flat prior N(t, se^2); Pr(H1: theta > 0 | y) = Phi(t over se). Accept iff >= 0.95, reject iff <= 0.05, else unresolved. B10 = posterior odds (prior odds 1). Joint: Frechet bound. Where a bootstrap proportion Pr>0 is on record it is used directly (Bayesian-bootstrap reading, Rubin 1981).
Computed this turn (native): weekend NO2 z = 6.7, 7.6, 5.4 (wv, hh, og) => Pr > 0.9999; weekend PM2.5 Pr(C > 0) = 0.66, 0.31, 0.88 and Pr(C < 0.5) = 0.997, 0.993, 0.991; femrecon joint bounds 0.968 (T640), 0.983 (og), 0.763 (wv), 0.237 (hh); dose cells Pr(T2 > 0) = 0.09, 0.26, 0.25 at the three clock cells, 0.002 at hh-I-516; neutral slice Pr(beta > 0) = 0.999 wv, 0.55 og, 0.63 hh; Pr(Delta > 0) = 0.89, 0.71, 0.84.
Limit: the normal approximation is the sampling distribution, so these are approximate posteriors; the full models already on record (DLM, pooled hierarchical posterior, dynamic model averaging) stay the primary Bayesian estimates.

### 2. Thesis flow (tab:programme): L1 routes <-> receptor air; L2 invariance at connectors; L3 route and appointment choice; L4 HOLC grade -> exposure -> health; L5 joint-gain measures. Standing: L1 split by tracer (NO2 weekly cycle accepted; PM2.5 plume not detectable); L2 on record, restatement as B10 owed; L3 formulated, not estimated (data pending); L4 descriptive, awaiting street perimeters; L5 no admissible measure while S4 open, timing measures as the candidate class.

### 3. R10 (layout): no derivation box is unbreakable across a page; any box longer than 0.6 textheight is split at a Stage or Status line; captions never sit inside a box's float neighbourhood without \FloatBarrier. Faults to locate: p.33 box past the page foot, p.39 box over a caption.

### 4. Overwrite on main
Commit bf790af (13:54 UTC) replaced the versions of hh_palette_v2.py, hh_fig_weekend.py, hh_fig_femrecon.py, hh_fig_dose_cone.py, patch_v7100cc.py and both notes add-files that f034e0e (13:33 UTC, a parallel session) had pushed. hh_figtab_assumptions.py from f034e0e is untouched. Recoverable with git show f034e0e:<path>.
