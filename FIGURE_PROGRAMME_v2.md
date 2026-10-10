# FIGURE_PROGRAMME_v2.md — illustrations that carry argument, not decoration (supersedes PAPER_PLAN_v1 s2)
Palette 19 roles fixed: logistics crimson A8302E · network sky 2E8FB0 · dispersion emerald 3E6B3E · receptor gold CCA138 · text navy 0F121B · fields EDE6D6/E8E2D0.
Declined as cliche unless they decide something: burn-in traces, generic ACF/PACF, scree plots, train/validation curves. Each figure below states the decision it supports.

| id | figure | data | decision it carries | status |
|---|---|---|---|---|
| F1 | map: receptors, polygons, counters as DAG nodes, v1 polylines dashed, "Brampton CONN" 1.06 km segment, FRA crossings sized by E_c | hh_map.py + met/ | geometry of the whole argument | re-key |
| F2 | network DAG, edge = MDM coefficient pre26 / post26, unidentified arc hatched, node size = heavy/day, forecast sd as halo | met/hh_network_mdm_v1.csv | power statement visible: Brampton node fits inside I-516 halo | to build |
| F3 | Queen-Albers panel: filtered coefficient ribbon, daily + cumulative log BF, standardised forecast errors, tau marked | hh_figures_v2.py | intervention did not propagate (flat BF) — the one Bayesian "trace" that is a result, not a diagnostic | built (Louisville arc, fig_mdm_louisville_bf); Grange arc when 511113 attached |
| F4 | kernel sigma_z^{-1} by stability class, original vs v23132, with the data within-class slope band | tab:refit tables | coefficients exonerated, (u*,L) indicted | to build |
| F5 | receptor delta_s posteriors by site x regional term, calibrated road-term bound as a rule, placebo set as ticks | tab:model, tab:placebo, met/hh_bridge_calibrated_delta_v1.csv | sign and size under every specification; what the counted roads can own | to build |
| F6 | GAQ spatial support: distinct values among {P,og,hh,wv} per hour by pollutant | fig_gaq_identity | the field cannot resolve within-sector contrasts | built |
| F7 | PIT histogram + reliability curve of the one-step predictive, pre vs post, for the MDM nodes and the hourly site model (Gneiting-Raftery calibration), not ACF | model residuals | are the predictive distributions calibrated across tau? (replaces train/val curves) | to build |
| F8 | marginal-likelihood surface over (nu, q) for the daily state model, with the flat-on-q marginal as contour (M4 grid) | met/hh_nu_select_v2_grid49.csv | why S11 is withdrawn: Gaussian vs t separates, nothing finer | to build |
| F9 | discount-factor profile: cumulative log predictive by delta for each node; the chosen delta is where it peaks | hh_network_mdm.py sweep | model-choice shown, not asserted | to build |
| F10 | GIS pre/post: port-sector increment of a_{s,t} by 30-degree sector drawn as rose-at-receptor on the map, ctrl25 vs post26 | tab:rose, hh_increment_by_stability | the light-wind NNW signature as geography | to build |
| F11 | RLINE footprint phi_{s,r} for I-516 and Louisville at each receptor by stability class, as map wash | tools/hh_dispersion.py | where the counted roads can and cannot reach | to build |
| F12 | Kennedy-O'Hagan discrepancy delta(u*,L) posterior surface once AERMET inputs exist; placeholder shows the data within-class slopes vs kernel | pending AERMINUTE/IGRA | the open term made visible | pending |
Retire: fig_ladder (folds into F5), fig_dlm (state path withdrawn with S11; F8 explains why), fig_rose (becomes F10).
