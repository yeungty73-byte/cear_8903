
## READING_NOTES add DY -- 2026-10-18 10:42 CDT (11:42 EDT) (CEAR v1.0.29)  [private]

### Wish-list papers received (TL, attached): Rubin 1981, Ferguson 1973, Chipman et al. 2010, Hill et al. 2020 (BART review), Lyddon et al. 2018
Rubin (1981) came through as a scan without a text layer, so no quote is taken from it; run hh_pdf2txt (OCR) on it once it is in literature\.
The reading graph was not run this turn; the five PDFs need to be placed in literature\ and converted first (run block).

### Lyddon, Walker & Holmes (2018), NeurIPS 31 -- read from the attachment's text layer
- Q-DY1 (sec. 2.1): the conventional update "formally assumes that the model space contains the true data-generating mechanism. We will
  derive a posterior update under weaker assumptions."
- Q-DY2 (sec. 2.1): "Uncertainty in this unknown value theta_0 flows directly from uncertainty in F_0"; theta_0 = argmax_theta int log f_theta dF_0,
  the KL-minimising parameter, "regardless of whether F_0 is in the model space."
- Q-DY3 (sec. 2.2): mixture-of-Dirichlet-processes prior F ~ int DP(c, f_theta) pi(dtheta); posterior DP(c + n, (c f_theta + sum delta_xi) / (c + n));
  "the concentration parameter c is an effective sample size, governing the trust we have in f_theta". Footnote: "The MDP should not be
  confused with the Dirichlet process mixture model DPM."
- Q-DY4 (sec. 2.7): c = 0 recovers the weighted likelihood bootstrap; c -> infinity recovers standard Bayesian inference.

### Method consequences
1. hh_l1_bb.py is the c = 0 case: no trust in any centring model; its posterior lives only on observed weeks (BB3).
2. The GP models (v0.2, v0.3) are the c -> infinity case, and their failed coverage is the misspecification Lyddon et al. address.
3. Upgrade, pre-registered for after the BB run: the posterior bootstrap with the v0.3 GP posterior as centring model and c set by the
   prior variance of the weekday contrast (their Supplement A), so the GP's space-time structure regularises the week-block posterior
   while the data correct its cool-season misspecification. Rule unchanged (FREIGHT-LINKED on beta_H; TRAFFIC-LINKED on the sum).
