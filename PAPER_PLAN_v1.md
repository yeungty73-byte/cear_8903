# PAPER_PLAN_v1.md — from preliminary analysis to full paper
CEAR v1.0.12 · 2026-10-10 · supersedes nothing; ANALYSIS_PLAN.md remains the data-screening ledger.
Anchor commits: ef0fdc5 (road-name audit, GAQ resolution) · eb3423f (network MDM) · this commit (multiprocess MDM, plan).

## 0. Governing rule
Every numbered statement S1–S11 and every table in hh_preliminary_analysis.tex (v7.70) survives. The restructure changes
the *order of argument*, not the evidence: the paper leads with the three domain models (logistics, transport network,
dispersion) as a joint Bayesian system, and the C/R/M data-screening material moves to an Evidence appendix that the
main text cites by label. No prose paragraph is added where a derivation line will do (SIGNPOST stylometry: small-caps
domain keyword, then `:=`, `⇒`, `∴`; `\lead{Reading.}` paragraphs remain the only prose carriers).

## 1. Section architecture (target ≤ 28 pp. main text + appendices)
1  Question and setting — Def. 1 receptor P, the four communities, τ = 2026-07-15, the connector, the FRA record of the retired crossing.
2  Joint model and identification ledger — ONE derivation panel:
   2.1 Logistics layer: Ben-Akiva–Lerman logit on (Δt, Δσ); Daganzo cycle T_cyc; blockage model (n_T, b) from Form 71.
   2.2 Network layer: Queen–Smith MDM on the Drakewell DAG; Queen–Albers multiprocess test at τ; Hazelton x = Ay with
       unidentified split as the null space of A; power statement H_B/√S_T ≈ 1.2.
   2.3 Dispersion layer: RLINE kernel φ_{s,r}(u*, L); Kennedy–O'Hagan discrepancy δ(u*, L) for the refit-invariant misfit;
       Fuentes–Raftery melding for the GAQ field (block support, additive bias a(s), multiplicative b).
   2.4 Receptor layer: y_{s,t} hierarchical Student-t (existing eq:tmix), SGDLM recoupling (Gruber–West) as the stated extension.
   2.5 Ledger: each node marked observed / latent-identified / latent-unidentified with the dataset that moves it.
3  Data — current §Data, compressed; provenance table (sha256 manifests) moves to Appendix A.
4  Results by layer — 4.1 logistics (carrier panel, crossing exposure), 4.2 network (MDM tables, multiprocess), 4.3 dispersion
   (kernel audit, refit sensitivity, regime shape test), 4.4 receptors (tab:model, M4, calibrated bound, GAQ check).
5  Synthesis — the Consequences box, rewritten as implications between layers (e.g. ¬(flow re-routing detectable) ∧ δ_s < 0 ⇒ δ_s ∉ road term).
6  Measures and pending data — tab:pending with clocks; AB 2650 negative case; gate lever vs road lever.
Appendix A Provenance and QA (manifests, device flags, coverage). Appendix B Data-screening descriptives (current C/R/M tables).
Appendix C Robustness (γ^cm vs γ^ym, ν grid, HAC). Appendix D Build reproducibility (build_v7xx.py chain, commit hashes).

## 2. Figure programme (replace, not add)
F1 Map (keep fig_map; re-key to palette, add the 1.06 km 'Brampton CONN' segment and the two v1 polylines as thin dashed).
F2 DAG of the count network with node = counter, edge weight = MDM coefficient (pre26 | post26), unidentified arc hatched.
F3 Daily log Bayes factor M1 vs M2 around τ (multiprocess MDM) — the Queen–Albers signature plot; flat line is the result.
F4 Kernel: σ_z^{-1} by stability class, original vs v23132 coefficients, with the data within-class slope range as a band.
F5 Receptor panel: δ_s posterior by site under none/ty reference, with calibrated road-term bound as a rule.
F6 GAQ identity: hours with distinct values among {P, og, hh, wv} per pollutant (bar) — shows the field's spatial support.
Retire: fig_ladder (folds into F5), fig_dlm (state path withdrawn with S11), fig_rose (folds into F4 inset).

## 3. Colour (bureaucratic-compliance-palettes.md; semantic assignment, one hue per layer, fixed across all figures)
Base motif denim / sage / rust / warm accent. Layer hues from Palette 19 (Plains Bandolier) for its contrast against pale fields:
  logistics  = bbcrimson A8302E     network = bbsky 2E8FB0     dispersion = bbemerald 3E6B3E     receptor = bbgold CCA138
  text & rules = bbnavy 0F121B      box fields = ccparch EDE6D6 / ttcream E8E2D0
Status encoding (tables and ledger): supported = emerald, open/unidentified = sky (hatched in figures), withdrawn = crimson, pending = gold.
Contrast rule: DFB813/E8C93E/D9B23C never as text < 9 pt (palette note); gold used for fills and markers only.

## 4. Stylometry contract (unchanged, restated)
Small-caps SIGNPOST at the head of every derivation line; definitions `:=`; implications `⇒`; conclusions `∴`;
quantifiers explicit; no carry-forms; three name-forms; `\lead{Reading.}` only in §5; every number traceable to a met/*.csv row.

## 5. Build path
v7.71 = v7.70 + edits for commits ef0fdc5, eb3423f, this one (inversion line; GAQ identity counts; MDM derivation; multiprocess
result; two tab:localstatus2 rows; tab:pending rows for street list and Hazelton/Queen–Albers citations — all now in hand).
v8.0  = first restructured cut per §1–§3, built by build_v80.py from v7.71 as a reordering with asserted anchors (no text loss).
Blocking item for both: hh_preliminary_analysis.tex v7.70 (repo holds ~v7.47, 152,673 B).
