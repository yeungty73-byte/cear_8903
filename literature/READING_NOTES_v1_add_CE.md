## CE. Li, Hoi, Mok & Yuen 2023, Air Quality Monitoring and Advanced Bayesian Modelling, bay84a.part1 -- pp. 15, 103, 136, 166, 170, 182, 188, 202 -- CEAR v1.0.24, 2026-10-15, Fable
Comb verdict: the seeds (bayesian, posterior, hierarchical, gaussian process, calibration, low-cost sensor, kalman) plus the book's own three
(model parameters, parameter vector, covariance matrix) chose three reference-list pages (103, 166, 170 -- the back-matter filter passes a
chapter's end-notes when they are not headed `References'); v0.4.5's filter needs a `>30% lines ending in a year-and-journal' rule for
Elsevier chapter bibliographies. Four pages earn, two of them the exact statement of a model this report already runs.
p. 15 (ch. 1, the book's programme): the three problems the Bayesian treatment is for are input selection, model DRIFT ("the drift in the
model coefficients during operational forecasting can introduce forecast error ... different adaptive seasonal models or transitional model
across the seasons"), and model averaging ("the adaptive Bayesian model averaging will be used to produce a weighted forecast from different
model candidates ... according to the importance of their predictions"). Earns one sentence (7.5 or 8.5, beside the DLM): the daily
local-level model of tab:dlm is the adaptive-coefficient device this literature prescribes for drift, and the two-year placebo grid is the
seasonal-model question posed as a date -- so the book's three devices map onto C10 (averaging over error models), the DLM (drift) and C9
(the leave-one-month-out as crude input selection). Owed.
p. 136 (ch. 3, low-cost sensor correction): the PM response of OPC-type sensors is "linear ... up to 40 ug/m3, but an exponential one for a
full range up to 70"; a quadratic was found for the same model elsewhere; a Neph-type sensor is linear below 50 and saturates at 800; RF,
SVR, FFNN and Gaussian processes are the correction families; and "the transfer learning can mitigate the issue of site-specific models by
doing the learning from data at multiple sites". Earns one sentence (8.4, PurpleAir correction, beside the Kassandros p. 196 sentence of
CC): the EPA national correction is linear in raw PM and RH, and the record it is applied to sits almost entirely below the 40 ug/m3 knee
this literature places on the OPC response, so the linearity assumption of A4 holds by range rather than by sensor -- a smoke day is the
one case that crosses the knee, which is a second reason the smoke mask exists. Assumption register gains a row (PurpleAir correction:
linear in raw; verified by range, not by refit). Owed.
p. 182 (ch. 4, 4.1.3): with the design matrix near-singular "the matrix (B^T B)^-1 may be close to singular and the computed inverse will be
inaccurate ... their standard errors become large"; ridge is the remedy, and "as gamma increases in the ridge trace, the estimated coefficients
are constrained by the Gaussian prior distribution and shrink toward zero" (p. 188, with a worked AR(2) in which a third input 0.2 x1 + 0.3
x2 flips the signs of the first two). Earns one sentence (7, the collinearity line of the bridge: `terminal and I-516 lie on one bearing'):
the bearing collinearity of 8.3 is this book's near-singular B^T B, and its prescription -- a Gaussian prior on the coefficient vector,
read off a ridge trace -- is the formal statement of why the connector-side and I-516 doses cannot be separately estimated from the
present inputs and must be bounded (Bound I/II) rather than fitted. Owed.
p. 188 also: the posterior contour check -- "about 47% of the dots is bounded within the 50% contour and 98% within the 99% contour. Hence
the contours are reliable" -- is the calibration test tab:pool's intervals have not had; one line for the assumption register (posterior
interval calibration by simulation, not done), the next check after the three PARTIAL rows. p. 202 (MLP overview) and the three
reference pages earn nothing. tab:adm: none changes. Part 2 (pp. 2xx: the Kalman and adaptive-BMA chapters the seeds were for) is next.
