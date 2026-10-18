## METHOD_NOTES add EY -- 2026-10-18 17:30 CDT (18:30 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 17:03 CDT (commit 43b6d6b)
Caption pass 1 applied (fig:ladder, tab:model, 1 x each). Story audit v6: fig:ladder score 1 (from -2), the remaining flag 'say' being the
literal section title in \\tabback{sec:admissible}{8 What the Evidence Lets Us Say}; tab:model score 2 (from -1). The audit scans the
back-link text; two routes: exempt \\tabback arguments in hh_fig_story_audit (one-line patch), or rename section 8, which TL already
intends as the section that grows into the main analysis. Proposed title for TL's decision, not applied: 'Admissible Statements and
Their Evidence'. Build: 3 lines -- microtype L206 and the p. 53 box (both justified in cv) and a new 'Package tcolorbox Warning' at
L1316, page 26, near tab:aggaudit, i.e. at the \\end{derivation} that precedes the v7.100ct block. Its text is needed: findstr
/N /C:"tcolorbox" hh_preliminary_analysis.log. Likely a breakable-box or float-in-box notice from the derivation environment meeting a
table* immediately after it; if so the remedy is a \\clearpage or a float barrier between the panel and tab:metricaudit.
### Caption pass 2 (patch_v7100cx): tab:modelchecks (score 1; Object, Rule, Status absent)
Rule written from the table's own columns (p > 0.05 per cell; whiteness required everywhere; normality may fail where the t law
passes; PIT in [0.1, 0.9]); judgement reads the nine rows: Ljung-Box passes all nine; Jarque-Bera fails wv none, wv loo, hh loo; the t
law passes two of those and fails KS in the two loo cells (og 0.05, wv 0.007); PIT 0.20-0.84. Status: Gaussian retained where it
passes, t where it does not, wv loo reported not interpreted. 'anyway' and 'over-corrects' dropped as sentiment.
### Rule R13 for hh_l1_bb v0.3 (from reading EK; fixed before the run)
In the cool season (Oct-Mar) the design gains heavy_{t-1}, the previous day's dilution-weighted heavy volume, beside heavy_t; the
verdict uses beta_H + beta_H,lag with the same 0.95 threshold; the warm season keeps the same-day term only. Check BB4: the lagged
term must not raise the adjacent-week residual correlation above the BB1 bound; if it does, blocks go to three weeks. Expected under
Q-EK2: the cool-season fits move from TOO-THIN or unresolved toward a verdict; if they do not, the lifetime account is not the cause
and the seasonal-variance fourth form is next. Also carried into v0.3: regressors standardised so beta is per standard deviation (the
3e14 scale of ES).
### Caption queue after this turn
fig:map, fig:field, fig:dlm, tab:hac, tab:speedhet, tab:placebo, tab:logfit, tab:so2place (all score 0), then the 79 floats at 0 that
the dump did not include; fig:lane_split next among figures, under the per-cent rule of EJ.
