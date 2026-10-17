
## METHOD_NOTES add EE -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Judgement grammar
Caption = Object -> exposition (Premise, Comparison) -> Rule -> judgement -> back-link. The judgement is one compound sentence: posterior, or for a descriptive figure the decisive contrast, => verdict => the link it feeds. Word budget 45 outside math. A Status line that only repeats the judgement is removed. patch_v7100cj applies this to six figures; the rest follow the figure story plan.

### 2. Decision marks in figures
hh_decision.py gives each figure one mark of its rule: a posterior gauge (zones 0-0.05, 0.05-0.95, 0.95-1), a dashed threshold with its meaning, or a shaded zone. The figure story plan (tex_staged/figure_story_plan_v1.md) assigns one per figure; scripts are changed through patch files, one figure per patch, each run through hh_palette_v2.audit before staging.

### 3. Method upgrades from the readings (directive 2)
- L4: BYM2 with PC priors (sigma: U = 1, alpha = 0.01; phi: P(phi < 0.5) = 2/3), scaled ICAR; exposure and HOLC grade entered as spatial+ residuals; spatial+ condition checked by deviance explained by a smooth of each covariate (must be < 1, else not identifiable).
- L3: travel-time coefficient sign-constrained, beta_t = -exp(beta_t*), Rossi-Allenby-Misra modified prior; implied prior on beta_t plotted before the fit.

### 4. Dropbox
No Dropbox connector is available to the assistant; the bridge (requests file, inbox, outbox) and mirror-plan with a push remain the two routes.
