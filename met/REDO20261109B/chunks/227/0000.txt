## BF. Zimmerman & Ver Hoef (2024), stat85d2.part1: pp. 18, 24, 25, 26, 39, 118, 235, 269 -- the haul-road case read end to end -- CEAR v1.0.23, 2026-10-14, Fable
The targeted comb of 10-14 (seeds: haul road, distance from road, side of road, moss) selected the whole thread of the one published twin of
S4; notes AD, R and T had three of these pages. This is the full read.

p. 18 (1.1). "Geostatistical data ... are taken at sites that are nonoverlapping subregions ... so small relative to the spacing between them
that nothing of consequence is lost by idealizing them as individual points"; "measurements of a continuous variable at a particular time or
aggregated over time, such as the maximum ozone level recorded on a particular day at each monitoring site in a network". Earns (5, one
clause): the four receptors and the FEM are geostatistical data in the book's sense -- points, one series each -- so the kriging weights of
note R apply and areal (neighbourhood) models do not.

p. 24 (caribou forage, areal). The questions the book poses of an experiment -- treatment difference, interaction, "After accounting for the
treatment effects, is there still spatial dependence in the data, and if so, must we account for it?" -- are the questions tab:sep and the
Driscoll--Kraay bandwidth answer for the receptors. Earns nothing new; confirms the order of operations (fixed effects first, residual
dependence second) that 5 -> 7 follows.

p. 25--26 (Example 1.4). "A haul road from the Red Dog Mine traverses Cape Krusenstern to the coast ... It is theorized that dust escapes into
the environment from trucks. Mosses obtain much of their nutrients from the air, so they are ideal biomonitors". Sampling "more dense near
the road"; explanatory variables "distance from the haul road, side of the road (north or south), year of sample, elevation, slope, and
aspect". The three questions: distance relationship; north/south difference; "In response to the analysis of the 2001 data, trucks on the haul
road began using hydraulic covers rather than tarps ... did the use of hydraulic covers reduce environmental contamination?" Earns (8.1,
beside S4, replacing the one-line twin): the twin's design is this report's in every term -- a line source, a distance decay, a side term
(their north/south is this report's wind sector), a before/after intervention on how the trucks run (covers for tarps; here the connector
for the legacy route), and preferential sampling near the road (here the four west-side receptors); and its intervention question is S4's
verbatim with the nouns changed. One sentence.

p. 39 (2.2.1). C(s,s') = Cov(Y(s),Y(s')), rho(s,s'), gamma(s,s') = (1/2) Var(Y(s) - Y(s')); "the covariance function is positive definite ...
the semivariogram is conditionally negative definite". Earns nothing new (the definitions tab:sep uses).

p. 118 (4.x, OLS fit). Four intercepts: 7.426 (2001 N), 6.744 (2006 N), 7.242 (2001 S), 6.560 (2006 S); slopes -0.515 (N), -0.602 (S); "the model
explains about 89% of the variation"; residual semivariogram sill falls "about 10-fold (the sill is nearly 2.0 for the raw data, but only
about 0.2 for the residuals), but that there is still some evidence of spatial correlation in the residuals"; raw semivariogram "starts
lower, and increases more slowly, in the 45-degree direction ... because the road is oriented southwest to northeast, and we would expect
the most similar values to be parallel to the road." Earns (8.3 kernel paragraph, beside the AH anisotropy clause): the distance term
removes nine tenths of the variance and leaves residual correlation aligned with the road -- the published measurement of what tab:sep's
kappa ratio measures here, and the reason the wind-sector regressions carry Driscoll--Kraay errors rather than independent ones. One
sentence; the 89 percent is the number to quote.

p. 235 (8.8.4, REML-EGLS). With constant mean, REML gives "86.9 for the range, 121.2 for the partial sill, and 0.215 for the nugget effect.
These correspond to very strong spatial correlation, as the range and partial sill are far beyond the bounds of the x-coordinate and
response"; "the strong ridge in the likelihood between the partial sill and range parameter"; the 2006 fitted lines sit above most
observations because "the generalized residuals did not sum to zero". Earns (5 / Sensitivity B, one clause): a range and partial sill
beyond the domain is the likelihood ridge, not a finding, and the Gneiting fit of Sensitivity B is to be read with that ridge in mind --
its range parameter is identified only jointly with its sill.

p. 269 (9.12.3). "we found that the dominant effect was distance-from-road. There also appeared to be some lowering of lead concentration in
2006, possibly due to better coverings on trucks ... although the P-value of 0.118 would be judged non-significant"; conditional simulation
over five strata to make inference on the original scale, "whether or not there is a difference between 2001 and 2006 in each stratum". Note
AJ (Neitlich 2017) recorded the stratum-wise Pr(decrease) = 1.00 against the pooled P = 0.118. Earns (8.5, one sentence): the twin's own
authors move from a pooled P-value to stratum-wise posterior probabilities by conditional simulation on the fitted surface, which is the
move from tab:did to tab:pool this report made and the warrant for reading the stratified night-grid and heavy-dose contrasts as posterior
statements rather than as one pooled test.

Status in tab:adm: none changes. Owed: 8.1 (the twin's design sentence), 8.3 (89 percent / road-aligned residual sentence), 5 (two clauses),
8.5 (conditional-simulation sentence). Queue next: the eight cohort keyness files in text_lit/terms for the next --question strings, then
hh_reading_graph v0.5 (candidate set from the seeds' own pages, the Stull case of note X).
