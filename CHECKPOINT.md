# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 19:0x CDT (20:0x ET), chat v1.0.13. Read this first in a new chat; it is the state, not the history.

## TeX lineage (authoritative)
- v7.67 = clean base (every number traces to a pushed met/*.csv), 244,043 B.
- v7.70 WITHDRAWN (unverified artefact). The parallel "v7.71" (v7.64 + real-data pass) is superseded.
- v7.72 = v7.67 + build_v772 (FRA, Geocoding inversion, GAQ rem under A3, network-MDM panel, Queen-Albers line, tab:localstatus2 +6, 5 bibitems).
- v7.73 = v7.72 + build_v773 (judgement caption convention; fig_mdm_510649_bf, fig_gaq_resolution; regulatory-standing closure in Reader box; bibitem cfr58).
- v7.74 = v7.73 + build_v774 (one-minute sigma_theta derivation panel; fig_sigma_theta; tab:pending IGRA row; bibitems yamartino1984, epa2000met).
- v7.75 STAGED, not built: tex_staged/v775_met_equivalence_snippets.tex (this chat) -- needs TL's v7.74 file in hand to assert.
- Repo copy of hh_preliminary_analysis.tex is STILL ~v7.47 (152,673 B). TL holds v7.72-v7.74 locally (stash "pre-pull-local-2026-10-10" if made).
- NOT in any TeX: model-sensor half of the GAQ check (b69f85f) -- re-run hh_gaq_check.py on hh_hourly_v2.csv first.

## Commits 10-10, in order (all on main)
d8bd114 regime test · 94d66ff carrier structure · 00c0e8c SODA hoarder · f94d87b FRA 734163M · fcc03d4 crossing exposure ·
b69f85f gaq_check · ef0fdc5 road-name audit + GAQ resolution · eb3423f network MDM · 7019449 multiprocess MDM + PAPER_PLAN_v1 ·
aefc9e2 tada_extract forensics · a255669 CHECKPOINT v1 · 6da446a DATA_GRAB_LEDGER + FIGURE_PROGRAMME_v2 · 38c813b met grabber v0.1 + gaq_cluster_resolution ·
22a793c grabber v0.2 · 266bbae grabber v0.3 + ksav_1min_qa · 8b05b3b hh_sigma_theta · 9924552 hh_aermet_lite v0.1 · [this] hh_met_equivalence + CHECKPOINT v2.

## Results ledger since CHECKPOINT v1 (one line each; table in met/)
- sigma_theta (8b05b3b): log sigma_theta ~ log U + hour + month R^2 0.63; >= 37% of lateral-turbulence variance invisible to hourly stability schemes. met/ksav_sigma_theta_v1.csv.
- AERMET-lite (9924552): adding z/L from hourly inputs moves R^2 0.649 -> 0.653; L_hourly in span(hourly inputs), sigma_theta not. met/ksav_aermet_lite_check_v1.csv.
- met equivalence (this): TV(post26, ctrl25) = 0.282 [0.254, 0.309] on 86 sector x U x stab cells; 88th pct of 153 historical same-window pairs, P(TV > max consecutive-year TV) = 0.17 -> post26 inside the climatological envelope. ctrl25 is the outlier (port-sector share 0.328 = top of the 2008-2025 range 0.192-0.333; post26 0.280 = the 18-yr median; pre26 vs ctrl25 TV 0.349 exceeds every historical pair). Sector-mix implied shift m_s vs ctrl25: og -0.001 [-0.05, 0.05], hh -0.12 [-0.16, -0.07], wv +0.03, ty +0.05; vs pre26 all |m_s| <= 0.09 -> |m_s| <= 0.12 << |delta_s| (og -1.24, ty -0.79). Calm share rose 0.127 -> 0.157, stable 0.515 -> 0.526, mean U 2.94 -> 2.85: the met shift that did occur is dilution-reducing. met/hh_met_equivalence_{tv,mix,marginals}_v1.csv; fig/fig_met_equivalence (qa_bbox-gated). Stability is a Turner-type proxy from solar elevation + sky cover + U, declared as such.

## Owed by TL (hand commits), in order
1. git stash / pull --ff-only (see v1.0.12 tail); `python hh_grab_met_inputs.py reduce`; `python hh_grab_met_inputs.py igra2`; commit met/ksav_1min_hourly_v1.csv, met/kchs_soundings_v1.csv.
2. hh_preliminary_analysis.tex v7.74 + build_v772/773/774 .py/.json; fig/ (fig_mdm_510649_bf, fig_gaq_resolution, fig_sigma_theta, fig_met_equivalence); hh_figures_v2.py.
3. `python hh_tada_extract_summary.py` -> commit met/tada_extract_monthly_weekday_heavy_v1.csv, met/tada_extract_weekly_heavy_2026_v1.csv. met/palette_contrast_matrix.csv still unlocated.
4. Attach v7.74 TeX so v7.75 can be asserted; attach bureaucratic-compliance-palettes.md so figures take Palette 19 hues.

## Open analyses, ranked (data in hand unless noted)
1. v7.75 build on v7.74 (met-equivalence panel + figure + tab:localstatus2 row + changelog).
2. hh_gaq_melding.py (Fuentes-Raftery): needs met/gaq_hourly.csv (local) + hh_hourly_v2.csv (repo, 3.7 MB) attached.
3. Mixing height from met/kchs_soundings_v1.csv once committed -> convective z_i into hh_aermet_lite v0.2 -> kernel refit with sigma_v = U sigma_theta.
4. PIT / reliability of every one-step predictive across tau (F7); discount-factor profile (F9).
5. Grange arc of F3 (needs 511113 daily file attached). Routes v2 only after real via points. GAQ re-pull >= 2026-11-03.
6. Awaiting Kait: street list for the four community perimeters ("Brampton CONN" identity). Awaiting Rodney/Drakewell: hourly TADA for 510107/510700/511113 (tada_raw/manifest.jsonl: 10-07 scrape blocked by reCAPTCHA Enterprise; deferred 519828, 510509).

## Rules that bit us
Nothing survives a sandbox wipe unless pushed or attached (it wiped again mid-turn today; the seed-8905 pipeline re-ran byte-identical). Scripts and tables go in the same commit. No TeX number without a met/ row. Figures pass qa_bbox before they ship. cmd.exe: no inline `::` comments. Rotate every key pasted into chat.
