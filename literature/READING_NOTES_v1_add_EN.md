## READING_NOTES add EN -- 2026-10-18 18:45 CDT (19:45 EDT) (CEAR v1.0.30, second session)  [private]
### Six Bayesian-bootstrap papers (TL's bonus set, now in literature/) -- graph bb86a, native, seeds 'Dirichlet; exchangeable; observed values; posterior; weights'
Lift across the set: dirichlet 6.11 (9 sentences), posterior 3.84, dirichlet distribution 3.12, multinomial 2.62; top edges likelihood--bayes
rule 3.14, dirichlet--dirichlet distribution 2.96, beliefs--update beliefs 2.96. Radial grep on the seeds' pages:
Q-EN1 Rubin (1981, p. 1, OCR): the BB and the bootstrap rest on "somewhat peculiar model assumptions and the resulting inferences are
generally sensitive to these assumptions"; neither "should be applied without some consideration of the reasonableness" of them (OCR
corrected by hand from 'semewhal peculiar model wssumpions').
Q-EN2 Rubin (p. 3): the BB posterior puts probability "spread equally among the observed values" -- the BB3 caveat in our hh_l1_bb docstring,
in his words.
Q-EN3 Laird and Louis (1991? the file's authorship to be checked against its first page; it cites Hjort 1976 and Ferguson), p. 1-2: the BB
"uses a (non-degenerate) Dirichlet process prior for P" with "parameter aF0 ... a > 0 has interpretation as prior sample size", Rubin's BB being
the a -> 0 case; Section 6 'opening for empirical Bayes versions of the bootstrap'.
Q-EN4 Clyde and Lee (2001, p. 2): Rubin's prior prod omega_i^-1 with the multinomial likelihood "leads to a Dirichlet(1,...,1) distribution for
the posterior distribution of omega"; bagging is "a Bayesian analog" with omega drawn from the BB; Section 4.2 extends the BB to variable
selection.
Q-EN5 Carota (2009, p. 3-4): informative Dirichlet priors "embedding" two parametric variance models "without assuming the full parametric
model".
Q-EN6 Muliere and Secchi (1994, p. 2, 6): Efron's and Rubin's bootstraps are "first order equivalent from the predictive point of view" (Lo
1987).
Consequences (METHOD_NOTES FB): the prior-mass dial a with prior guess F0 is the same dial as Lyddon's c; implement it in hh_l1_bb v0.3 as
--prior-mass with F0 the third-form GP predictive, and grade only where the verdict holds across a in {0, 10, 50}. Carota's embedding is the
route for the seasonal-variance fourth form without committing to it.
### Rubin 1981 OCR, examined
The OCR'd PDF re-rasterised each page from 3904 x 6112 to about 650 x 1018 pixels, which is why it is unreadable to the eye; its text layer
is 16,828 characters with 17-26 per cent of words outside a lexicon built from the five companion papers ('Hayesian buustcap'). Two files
built natively and attached: 1981-Bayesian-bootstrap_searchable_v1.pdf (the original full-resolution page images with the OCR text as an
invisible layer, so it reads as the original and searches as the OCR) and 1981-Bayesian-bootstrap_ocr_QA_v1.pdf (left the original page,
right the OCR text with out-of-lexicon words in red). Copy both into literature/; the searchable one replaces the OCR output for reading.
