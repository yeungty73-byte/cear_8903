## READING_NOTES add EZ -- 2026-10-19 15:00 CDT (16:00 EDT) (CEAR v1.0.30, second session)  [private]
### Hjort (1991), sections 7 and 9G -- graph bb86j, seeds 'two-sample; non-i.i.d.; regression; censored'
Top edges: semiparametric--semiparametric regression 3.87; rate--rate models 3.99.
Q-EZ1 (p. 14, section 7) the regression form puts a Dirichlet-process prior on the residual distribution F with centre Phi: "When a is
large then the distribution of F becomes concentrated in Phi, which gives us the familiar textbook normal regression model. This is
accordingly a Bayesian generalisation with built-in uncertainty about the residual distribution", with inference on "regression deciles
x'beta + sigma F^{-1}(j/10)" and "Pr{Y(x) <= y} = F((y - x'beta)/sigma)".
Q-EZ2 (p. 22, section 9G) "The BB method can be generalised to two-sample situations, and indeed to more general non-i.i.d. models, as
shown in Section 7"; the example estimates a difference of medians with F1 ~ Dir(a F1,0).
Consequence (TL's shower thought, METHOD_NOTES FN): Q-EZ1 is the exact form that answers 'our residuals are neither normal nor plain
Student-t': a residual law that is a Dirichlet process centred on Phi (or on the refit t) with prior mass a, so the normal and the refit-t
are the a -> infinity limits and the data pull F away from them where they fail. It is R14 restated for the L1 residuals rather than for
the design weights, and it is the written form for L1 v0.3's residual model. Q-EZ2 licenses the W5 differenced series as a two-sample
BB (receptor minus control) without a shared likelihood.
