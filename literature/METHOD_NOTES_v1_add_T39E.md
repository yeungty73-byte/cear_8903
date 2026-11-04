# T39E support-controlled comparison
Private research history.
T39D block-length runs changed calendar endpoints and observation counts. T39E first trims to a common 336-hour-aligned window, reindexes missing calendar hours, and verifies identical support across block lengths. It retains both per-pollutant four-site support and joint eight-column support.
Paired joint-support contrasts use identical blocks, random seed and complete-case mask; differences are computed draw by draw. No separate-draw subtraction or normal approximation. Joint-mask availability distances are zero, so joint-support Betti-to-availability comparisons are omitted from interpretation.
Zero-observation blocks do not constitute independent pollution evidence. With gamma weights G_b and observed counts n_b, conditional block mass is G_b*n_b/sum(G_c*n_c); n_b=0 contributes nothing. Support-weight effective block count is not a time-series effective sample size.
Original data, T39D code and historical outputs unchanged. New source notes, analytical outputs, staged TeX and inventory delta generated. Block exchangeability remains unassessed; no canonical TeX integration or compilation.
