## METHOD_NOTES add FN -- 2026-10-19 15:00 CDT (16:00 EDT) (CEAR v1.0.30, second session)  [private]
### AccessAIS, second screenshot (VQA)
The order panel shows one AOI of 283,563 sq mi, 1/1/2020-12/31/2025, 130.95 GB, '2GB exceeded', and 'order 1 of a maximum 1 active orders for
this email address'. The grey rectangle on the map spans the coast from about Charleston to Orlando, so the drawn AOI is the whole South
Atlantic bight, not our frame; the typed box in the dialog (-90, 29 to -89, 28) is a 1 x 1 degree test near the Mississippi coast and is
well formed (top-left latitude 29 > bottom-right 28). TL's hypothesis -- that the tool wants a drawn or typed rectangle over data -- is
right in effect: it accepts either, and the earlier refusal was the inverted latitudes, not the absence of dots. Constraints the panel
states: 2 GB per order, one active order per address, so requests are sequential. Scaling 130.95 GB over 283,563 sq mi to our frame of
about 1,900 sq mi gives roughly 0.9 GB for six years if traffic were uniform; the Savannah reach is denser than the bight average, so the
six-year clip may run 2-4 GB. Plan: type the frame exactly (Top left -81.25, 32.25; Bottom right -80.55, 31.85), CREATE, and read the Size
column; if under 2 GB, one order for 2020-2025; if over, set the slider to one calendar year at a time (six orders, sequential). The
rectangle does not need to grow -- Washington is irrelevant, Orlando is irrelevant; the frame is the frame.
Disk: each clip is processed by hh_ais_pull --local into hourly tables of a few MB and then deleted; the 5-10 GB budget holds one clip at
a time, which the one-active-order rule enforces anyway.
### valid column
Values are 'Y' (15,620) and 'N' (103); the filter is --filter valid=Y. POC spans at 1002: POC 3 2017-11-07 to 2026-08-31 (6,035 days),
POC 23 2017-11-07 to 2023-07-31, POC 1 2023-03-14 to 2026-06-30; POC 3 spans both windows and is the W6 series.
### TL's shower thought: have we settled the non-normality that blocked the first three L1 forms?
Settled for the verdict, not for the parametric model. The screening found receptor innovations that are neither normal nor plain Student-t
(tab:modelchecks: Jarque-Bera fails three cells; the KS over t_{3,4,6} fails the two loo cells; nu refit per site). The three GP forms
(Gaussian, skew transform, t-nugget) all carried a residual law and all failed cool-season coverage, so they returned no verdict. The
Bayesian bootstrap sidestepped the law: it assumes exchangeable week blocks and nothing about the residual distribution, and it gave the
verdicts on record (NO2 FREIGHT-LINKED-BB, PM2.5 light-class). What it does not give is a predictive or a residual model: its posterior
lives on the observed weeks (Rubin, EN) and matches the true posterior to second order with skewness unmodelled (Hjort, EX). So the
block is lifted for the question 'does the heavy class drive NO2 excess' and remains for 'what does next quarter look like' and for
any statement about the residual law itself.
What closes it (rule, from EZ, fixed now for L1 v0.3): the residual law F is a Dirichlet process centred on the refit t (nu as selected per
site in hh_nu_select) with prior mass a; a -> infinity recovers the refit-t GP form, a -> 0 recovers the BB; a by Hjort's cross-validation
(ET). This is R14 applied to the residuals and gives a predictive (through F) while keeping the data free to leave the t where it fails
(the cool season). Check: coverage on held-out cool-season weeks >= 0.90, the test the GP forms failed; verdicts by dr:grade and stable
across a in {0, a_cv, 2 a_cv}.
### Run order unchanged
W6 (POC 3, valid=Y) -> W5 (Duval 0108, then Glynn 0006) -> W4.
