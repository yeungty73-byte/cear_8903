
## METHOD_NOTES add EA -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Thesis flow, checked link by link (tab:programme, guide regenerated from met/programme_links_v1.csv)
- L1 routes <-> receptor air: modelled with wind sector and line-source dilution (fig:dosecone), storm and fog removal (fog panel), non-separable covariance (tab:covfit, Gneiting beta = 1), weekly freight cycle (fig:weekend). Standing: NO2 freight-specific at all three receptors (beta_H, Pr >= 0.9995); PM2.5 no plume detectable, weekly cycle car-specific (R11 caveat). Bayesian: R9 reading of bootstrap posteriors; DLM and pooled hierarchical posterior on record.
- L2 connector invariance: multiregression dynamic model Bayes factors (fig:mdmbf) and profile distances (fig:networkprofile). Owed: one B10 per connector under R9 wording.
- L3 discrete choice: formulated only (carrier gain in (Delta t, Delta sigma)); estimation needs route speeds and gate times (tab:pending). Planned form: hierarchical multinomial logit with carrier random effects, Bayesian (Train 2009 ch. 12).
- L4 HOLC -> exposure -> health: descriptive (tab:health); BYM2 with spatial+ awaits the street perimeters from Kait.
- L5 joint gain: decision rule written (Pr(Delta U_g > 0 for all g | y) >= 0.95); no measure admissible while S4 open; freight-specific NO2 points to timing measures (off-hour and appointment programmes; Holguin-Veras 2008, 2011 on the wish list).
- Gap list in order: L2 B10 restatement; L1 night split (DZ s.3); L3 data; L4 perimeters; L5 utility measures per group.

### 2. Judgement badge colour (patch_v7100cg)
House hues (CIELAB): orchid 345, model 310, daxiom 315, stblue 283, crimson 31, remedy 74, sage 138, teal 180. Candidates from P1, P3, P6, P10, P12, P14, P19; widest gap: bbsky family (hue 237, gap 47) but white-on-bbsky 3.7 fails 4.5. One lightness step down: 185C78 (L* 36, hue 244, gap 39, white text 7.4:1). Text jink 15516A (8.7:1). Badge (filled, sans small caps) differs in shape from the framed R, M, D boxes.

### 3. Dropbox
No connector reaches Dropbox from this session, and credentials never leave TL's machine. Route: mirror-local (no credentials) or mirror (API) writes the whole text layer to dbx_mirror/ with page markers and 90 kB parts; TL pushes it; this session examines it through GitHub. Scope advice: start with Meteorological physics and CS8903_CEAR/literature (about 1.2 GB of PDF; text is far smaller); dbx_cear's .js, .html, .css trees are skipped by extension.

### 4. Warrant line (p. 22)
The dilution-panel Status lists T1', T2' without saying why they decide. The Warrant line (W1-W4) states the plume prediction, the w proportional to 1 over U confound, the meaning of the 0.34 -> 0.07 drop, and the rule mapping. Inserted before the Status, nothing removed.
