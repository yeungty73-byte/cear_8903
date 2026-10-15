## CK. v7.100aw landed whole; block-se run read; register check 2 built -- CEAR v1.0.24, 2026-10-15, Fable
v7.100aw: 14 of 14 edits applied on the live file (the selftest's `skipped' lines are the fixture's, which holds three of the fourteen).
hh_network_shift v0.1.4 (block se): pre26 mu +0.021 [-0.012, 0.050], tau 0.029 [0.002, 0.072] (was 0.014 [0.001, 0.060] under AR(1));
ctrl25 mu +0.002, tau 0.136 [0.084, 0.230]; summer24 mu +0.040, tau 0.145 [0.090, 0.244]. The remedy widened the between-station spread
against pre26 by a factor of two and moved nothing else by more than a hundredth; the BR reading (flat at tau; year-dispersed against the
prior summers) stands, and v7.100ax restates the dlw on these numbers. Register row `network shift': se remedied; normality PARTIAL (18 of 61
cells heavy-tailed or skewed), listed; the Student-t layer is deferred unless a future run moves mu or tau beyond these intervals.
Register check 2 (hh_bridge_neutral v0.1.2): inside the neutral slice the excess is binned by X decile, the slope over the lower five
deciles is set against the slope over the upper five, and the ratio names the shape -- linear in [0.5, 2], concave below, convex above --
with the decile means printed so the reader sees the curve. Pre-registered: tab:bridge found y ~ log10 X on all hours; if the neutral slice
is concave too, the neutral coefficient is a scale-dependent summary like the all-class one and the kernel's FORM is at issue even where its
inputs are closed; if linear, the slice is the one place a single coefficient is licensed. Selftest on a planted log response returns
`concave' with ratio 0.38.
Formulation rule audited in this turn's TeX: every quotient in the new sentences is \frac (the dlw's inflation term is now prose because
the inflation is gone); `/' appears only in file names and in `A/B channel'.
