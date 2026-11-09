## CN. Gelb, Kasper, Nash, Price & Sutherland 1974, Applied Optimal Estimation -- Sec. 4.4-4.7 (pp. 132-143), Sec. 8.1 (pp. 278-289) -- CEAR v1.0.24, 2026-10-15, Fable
Read from TL's scan (attached; OCR is rough, quotations checked against context). Two passages earn, one of them a warning the DLM paragraph owed.
Sec. 8.1 (pp. 278-281). Divergence comes in two kinds -- "apparent", where errors are "larger, albeit bounded, than those predicted by theory",
and "true", where they "eventually become infinite"; Example 8.1-1 is a filter that assumes a bias when the truth is a bias plus a ramp, and its
gain k(t) -> 0 so the estimate "diverges as x_1(0) t". The remedy of record is fictitious process noise: "if certain elements of Q are zero,
corresponding elements in the steady-state value of P, and consequently K, are zero. Thus ... the filter disregards new measurements ...
However, if these elements of Q are assumed to be nonzero, then ... the filter will always try to track the true system"; and "the choice of the
appropriate level of the elements of Q is largely heuristic". Earns one sentence (7.5, beside the Li et al. sentence of CG): a q^{1/2} at the
grid floor is exactly the vanishing-Q case this book warns about -- a filter that has stopped listening -- and the reason the report's reading
("no drift") is not that failure is that Q is ESTIMATED under M4 with the Student-t alternative scored against it, so the floor is a property of
the series and not a setting; the ramp of S11 was the bias-plus-ramp truth model tried and declined by marginal likelihood, which is the
test Gelb's Example 8.1-1 says a designer must run. Landed as v7.100az (two-branch patch: after the CG sentence if v7.100aw ran, else both).
Sec. 4.6, Example 4.6-1 (p. 141): with no noise driving the state "the theoretical prediction P(t) -> 0 should be viewed as unrealistically
optimistic, and should in practice be adjusted to account for other expected noise terms" -- the one-line version of the same point; cited
with the 8.1 pages. Sec. 4.5 (pp. 133-136): correlated measurement errors handled by state augmentation make R singular; the derived-measurement
route differences the observations -- noted for the hourly PM2.5 series, whose residual ACF of 0.72 at one hour (tab:screen) is the correlated
measurement error this section treats, and whose remedy here was aggregation to the day rather than augmentation. No sentence.
Sec. 7.6 (pp. 269-273): the covariance-analysis programme -- an n-state filter evaluated in an m-state truth model, with "an error budget showing
the contribution of each system state or driving noise ... both those that are modeled and those that are unmodeled" -- is the form a sensitivity
appendix for the kernel's omitted sink would take; noted for 8.3, no sentence yet. tab:adm: none changes. Queue: Gelb Sec. 5 (smoothing) when the
DLM's smoothed path is next revised; Talts et al. 2018 for the tab:pool calibration row.
