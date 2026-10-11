# PAPER_PLAN_v2.md — from data screening to analysis (CEAR v1.0.13, 2026-10-10; supersedes PAPER_PLAN_v1 §1–2)
Purpose of this revision: the prelim is structured as screening -> checks -> remedies -> admissible statements -> pending data. Sections 0–9
now hold enough computed results that the "open" cells of the Reader box and tab:adm can be reduced one by one, and the screening material
(§4–§6) can be condensed into appendices. The new §10 is where results are argued, not listed.

## 1. The "open" items, each with the datum that closes it (status at v7.73)
| open item (where)                       | what it needs                                         | state 10-10                                             | closes when |
|-----------------------------------------|-------------------------------------------------------|---------------------------------------------------------|-------------|
| regulatory standing (Reader box, S9)    | FRM/FEM data per 40 CFR 58 App. C                     | settled by rule; T640 shows delta_s on 70 h             | DONE as "no standing; §58.10 request"; FEM row stays supporting |
| cause of the drop (Reader box, S4)      | identification: sector-specific vs met vs instrument vs re-routing | sector-specific (FEM + sensors); met mix bounded 0.12; correction basis survives; re-routing unidentified at counters | partial: needs GPA gate counts or NPMRDS truck speeds (S4 proper) |
| S3 (vs pre26)                           | placebo range cleared; month-dominance removed        | one interval crosses 0; FEM pre26 null                  | SO2 + on-site wind sector re-run; day-cluster bootstrap on pre26 |
| S4 (trucks moved to connector)          | a counted connector dose                               | no station on the connector; MDM unidentified by power  | GPA R002587 (gate counts) or NPMRDS; Routes v2 waves give present-state Delta t only |
| S6 (a measure lowers l_R, l_D, l_C)     | S4 + local delay data                                  | carrier cycle bounded (road <5% of T_cyc)               | after S4 |
| S11 (ramp vs step)                      | withdrawn; stays withdrawn                             | Student-t flat                                          | — |
| A2 (parallel trends)                    | a longer pre-period                                    | FRM 1999–2019 pre-history now in hand (Market St, Mercer) | hh_model on the FRM daily record 2017–19 vs 2024–26 as a second control |
| kernel (u*, L) indictment               | AERMET-grade inputs                                    | 1-min sigma_theta measured; L_hourly adds nothing; soundings pending | IGRA2 z_i + sigma_v = U sigma_theta into tools/hh_dispersion.py v0.3 |

## 2. New section 10 — Analysis (to be the main section; §4–§6 move to appendices in v8.0)
10.1 Estimands, stated once: window-mean excess; sector x post interaction delta_s; FEM-anchored delta; connector dose (undefined until S4 data).
10.2 Meteorological ordinariness of the windows (met-equivalence panel; fig:metequiv) and the sector-mix bound.
10.3 The decrement on the regulatory instrument (FEM panel; fig:femrecon; tab:femrecon) — with the correction-basis sensitivity.
10.4 Dispersion: what the kernel can and cannot see (sigma_theta panel; tab:refit; Kennedy–O'Hagan discrepancy once AERMET inputs land).
10.5 Freight side: route choice, assignment, cycle (carrier panel), network MDM, FRA crossings — the carriers' interest as measured.
10.6 Exposure and equity: ACS block groups joined to receptors and polygons (site_to_bg), population-weighted delta, the west-side monitoring
     contraction 1999–2026 (fig:westside) as the §58.10 argument.
10.7 What remains open, by datum (table in §1 above), and the calendar (GAQ re-pulls, Routes waves, AQS posting lag, GPA clocks).
Each 10.x ends with the statements it changes in tab:adm. Nothing enters 10.x without a met/ row and a script in the same commit.

## 3. Figures (programme v2.1; all VQA-gated by hh_figures_v2.py; each caption ends in a Judgement)
In hand: fig_mdm_510649_bf, fig_gaq_resolution, fig_sigma_theta, fig_met_equivalence, fig_femrecon, fig_westside_frm.
Retire in v8.0: fig_ladder (replace with tab:adm status column), fig_dlm (S11 withdrawn), fig_rose (fold into 10.2 as sector roses by window on the map).
To build: F10 sector roses on the map (ctrl25 vs post26); F11 RLINE footprint wash; F12 Kennedy–O'Hagan discrepancy surface (after AERMET inputs);
F13 west-side FRM vs receptors daily overlay 2024–26 (FEM as the reference line); F14 ACS equity strip (share NH Black, poverty, income by polygon).
Improvements requested on the v2 figures: tighter titles (statistic in title, hypothesis in caption), Palette 19 roles once bureaucratic-compliance-palettes.md is in the repo.

## 4. Build path
v7.73 (this) -> v7.74 (on-site wind sector re-run; SO2 panel; hh_model.py v3 with basis argument + FEM receptor) -> v7.75 (A2 with the FRM pre-history
as second control; F13) -> v8.0 (section 10 written; §4–§6 to appendices; figures retired; Reader box rewritten around 10.1 estimands).
