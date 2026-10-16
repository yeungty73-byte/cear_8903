
## CS -- Saturation re-run read; og as an indicator, pre-registered test; block length by Lahiri; the dump and the run order  [chat v1.0.25]

**Saturation form (bridge_neutral_sat_stdout_v1.txt, main f4d2dec).**
| site | X_half | grid R^2 | slope per unit x (95%) | decile lo / hi | ratio | linear | tercile ratio | verdict |
|---|---|---|---|---|---|---|---|---|
| og | 0.000134 | 0.0036 | 1.04 (-0.02, 2.07) | 1.35 / 1.06 | 0.79 | yes | 64.7 | not u_* |
| hh | 0.000246 | 0.0047 | 1.78 (0.00, 3.30) | 1.59 / -5.95 | -3.75 | no | 60.5 | not u_* |
| wv | 0.0138 | 0.0108 | 1.14 (0.59, 1.65) | 0.99 / 1.44 | 1.45 | yes | 1.6 | bridge |

**Reading.** wv: X_half sits at the slice's median dose and x is linear, a second scale on which the wv response is a dose-response with the bridge verdict (tercile ratio 1.6 against all-class 338). og: the pre-registered branch (a) of CR is met formally and fails in substance -- X_half is the grid's lower bound (the 5th X quantile), so nine deciles are compressed above x = 0.75 and the `linear' decile rule is passed on a scale that cannot distinguish them; the R^2 of 0.004 says the same. The decile means themselves tell the shape: -0.67 in the lowest decile, no trend across the other nine (-0.46 to +0.19 in no order). That is an indicator: near-zero kernel dose at og occurs when the wind is off I-516 and Louisville, so `low X' is a bearing. hh: concave on every scale, 984 hours, not interpreted. The 8.3 sentence of v7.100bc states exactly this.

**Pre-registration for hh_bridge_neutral_sector.py v0.1.** Split at q10 of X in the slice. (a) difference in mean excess, exposed minus unexposed, day-block bootstrap; (b) within exposed hours, slope on log10 X, same bootstrap. INDICATOR if (a) excludes zero and (b) covers zero; DOSE if (b) excludes zero; NEITHER otherwise. Expectation written first: og INDICATOR (difference about -0.6 to -0.7; within-slope covering zero), wv DOSE (within-slope positive, the log-scale 0.47 per decade), hh NEITHER. If og is INDICATOR, the 8.3 statement for og becomes: the og receptor registers whether the roads are upwind and not how many trucks are on them, which is the sector finding of S7/S13 in the kernel's own variables, and the counted-road dose cannot be the og mover -- S4 unchanged, Bound II's 0.07 ug/m3 unchanged, and the bridge row for og closes as `not a dose relation on this slice' rather than staying open on scale.

**Block length (Lahiri ch. 7).** The variance-optimal block is O(n^{1/3}); at n = 11-12 weeks that is 2.2-2.3 weeks, and the MSE is flat within 10% for l = 2-5 (Table 7.1), so the mean block of three weeks (p = 1/3) in hh_network_shift v0.1.5-6 stands without a search. Recorded in the register's network-shift row.

**Why the dump did not travel.** The push in the paste ran before the audit, so met/tex_banlist_v1.csv, met/tex_slash_v1.csv and the four dump parts exist on disk and not on main (commit f4d2dec is marked MISSING 7). They go up with this turn's push; the per-sentence recomposition of the 118 banned-token sentences (39 `read' OTHER, 19 `reading', 14 `closed', 10 `reads', 7 `say', 5 `name') and the 271 prose slashes starts from those parts next turn, in anchored batches of the kind patch_v7100bb used. The bb mechanical batch applied 6 lead renames, 4 `taken as' and 1 `stands as' on the live file.
