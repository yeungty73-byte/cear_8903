## CD. Storm and fog, second run (matched on wind and stability): what stands, what fell, and the assumption the reading caught -- CEAR v1.0.24, 2026-10-15, Fable
Fog, matched on month x hour x mill-sector x wind class x Turner class (1,112 SO2 hours vs 3,460 dry): SO2 exceedance log-odds -1.03
[-1.30, -0.77], P(<0) = 1.00 -- the gas half of the asymmetry survives the stability match. The PM half did not: og -0.33 [-0.70, 0.06],
wv -0.16 [-0.54, 0.27], hh noise. The v0.1.1 PM rise (+0.49, +0.80) was stable trapping, as CB feared; fog takes the gas and leaves the
particle, and the sulfate-production route of p. 989 is not seen at the receptors.
Storm (225 hours vs 2,465): PM2.5 is removed -- wv -1.37 [-2.02, -0.64], og -0.66 [-1.31, 0.04] -- and the SO2 exceedance rate is NOT
depleted (15.4% vs 9.0%, log-odds +0.62 [0.21, 1.00] under independent hours). That reverses the pre-registered H1 and matches a sentence
already in 8.4.5: a fresh plume at 1.6 km "is not scavenged efficiently until it has aged and diluted" (Seinfeld p. 990); rain takes the aged
regional aerosol and leaves the fresh tracer, and convective downdrafts bring an elevated plume to the ground (Turner p. 44, rules 2-3).
Assumption caught while reading: the Beta(1,1) posteriors treat hours as independent; the SO2 exceedance indicator's lag-1 autocorrelation
is about 0.72 (tab:screen), so n_eff = n(1-rho)/(1+rho) is roughly a sixth of n. Re-drawn at that deflation (patch v0.1.3 does it from the
estimated rho): fog SO2 -0.99 [-1.68, -0.36], still excluding zero; storm SO2 +0.67 [-0.36, 1.56], no longer excluding zero. So the storm
SO2 statement is `not depleted', not `enriched', and v7.100at writes it that way. The PM contrasts use day blocks and are unaffected.
Hourly relation, port rows (v0.1.2): og on Louisville 0.26 [0.06, 0.44] in port-sector hours vs 0.16 [0.04, 0.27] outside; og on Brampton
0.18 vs 0.14; og on I-516 0.22 vs 0.21; wv in port hours is SMALLER than outside on every road (0.08 vs 0.12; 0.10 vs 0.16; 0.07 vs 0.14).
With CB's wind rows (wv on I-516 light-wind 0.38, og not light-wind-selective) the two receptors give two different signatures and
neither gives both: og's relation prefers the port sector, wv's prefers light wind. That is not yet the near-road dose relation and does
not enter 8.2 as one; it enters CA/CD as the state of the hourly question, with the week-block variant (assumption_register row) as the
next check, since one-day blocks under-cover the counts' 8-16 business-day independence lag.
Assumption register: met/assumption_register_v1.csv lists every parametric statement in the TeX and the code with its check and status;
three rows are PARTIAL (network shift normality and lag-2 ACF; neutral-slice linearity in X; diurnal block length) and one is VIOLATED-then-
repaired (this turn). The three PARTIAL checks are the next tool versions and are listed with their stdout additions.
Bayesian text: the bay84a comb returned "bayesian; posterior; hierarchical; gaussian process; calibration; low-cost sensor; kalman; model
parameters; parameter vector; covariance matrix" -- the book's own vocabulary confirms the seeds and adds the three estimation nouns. The
extract was not run (the commit lists no bay84a part files); the command is in the block and the pages are read next turn.
