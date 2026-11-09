# METHOD_NOTES_v1_add_HN20.md — lane HN, CEAR v1.0.39, 2026-11-05 17:10 CST (18:10 ET)
Private speech.

## HN-M48  RUN_HN19.cmd defect and repair
TL's run (post-c209e032): self-test PASSED, then STOPPED with no diagnostic. Cause: the line `if not exist X echo msg & goto :fail` — CMD attaches `& goto :fail` to the whole statement, so with the file present the `if` body is skipped but the conjunction still executes `goto :fail`; the message never prints, the fit never runs. Repair in RUN_HN19b.cmd: parenthesised `if ( ... )` blocks; the weight file is regenerated when absent (hh_linesource_weight.py v0.2 with its default roads/receptors inputs, stdout captured); a second guard stops without pushing if regeneration fails; stations set to 510107,510129, the pair present in met/hh_linesource_weight_summary_v2.csv (17 218 hours each, arrived share 0.96–1.00, meander share 0.06–0.09). 510649 has no v0.2 weight and is excluded — a stated scope limit, not a silent drop; a stand-in segment for it (as hh_traffic_dose_test does) is v1.1 if the two-station fit converges and is UNRESOLVED.
This was a tooling failure, not an analytical one; it is recorded because D4/D6 require execution status to be distinguishable from results.

## HN-M49  Errors-in-kernel layer (specified now, run only if needed)
From HN-R19: the kernel w_total has multiplicative error with paired FAC2 ≈ 0.75, i.e. log w_obs = log w_true + δ, δ ~ N(0, σ_δ²), σ_δ ≈ 0.5, larger at U < 2 m s⁻¹. Rule: if M1 converges and β is positive but UNRESOLVED, v1.2 adds the layer X_true = X_obs exp(−δ) with σ_δ fixed at 0.5 (not estimated — it is not identified from three receptors) and reports β with and without it beside each other. If β is SUPPORTED without the layer, the layer is reported as a sensitivity only. If β is CONTRADICTED (posterior mass at the zero boundary), the layer is not run: attenuation cannot create an effect that is absent.
Why not now: adding an unidentified variance parameter to a model whose convergence on the real panel is still unverified repeats the hh_l1_joint_v3 failure mode. Convergence first, then the error layer.

## HN-M50  Manuscript consequence
The "what the data can let us say" section receives, after RUN_HN19b: one SIGNPOST panel with M1/M2 posteriors and their gates, the residual-topology verdict (HN-M47), and a one-sentence statement that the stratified programme (HN-M36–M43) is retained as comparator. No canonical change this turn.
