# CHECKPOINT_v31.md -- CEAR chat scaffold, v31 (2026-10-12 11:5x CDT / 12:5x ET, chat v1.0.18)
Read CHECKPOINT.md, CHECKPOINT_v29.md and CHECKPOINT_v30.md first. The prose rule (v30) and D0-D13 stand.

## State of main before this push: 9d23715
TL committed v7.83 + so2_* tables (957cf8d); hh_tex_orphan_audit.py v0.1 on main. met/ holds so2_nwr_sector_v1.csv and so2_nwr_grid_v1.csv.
No open_data/nei yet, so hh_so2_point_sources.py has not run.

## The NWR run (so2_nwr_stdout.txt), read
One peak in every period: quiet_pre 19 deg (S 0.313 ppb, share 0.48, z 6.0); episode 18 (0.815, 0.53, 6.5); quiet_post 21 (0.166, 0.38, 3.1);
layberth 18 (0.871, 0.57, 5.4); source_on 19 (0.464, 0.50, sd eq11 0.045 vs boot 0.059, z 9.7); floor 17 (0.038, 0.16, z 5.3).
Second peak 255-257 deg at 4 percent of the mean. Peak S falls 12x into the floor period while the rest of the rose falls 2x.
Monitor 0021 (raw) steps down in the SAME month: mean 1.16/1.03/1.17 ppb -> 0.09 (layberth) -> 0.12 (floor); p99 5.4 -> 2.2 -> 1.3.
Two analysers stepping down together reads as a service campaign (re-zero/re-span/swap) as readily as an emission stop. Written into v7.84:
the bearing is settled (one source, 17-21 deg, between the wedges); the DATE of the stop is not placed on the emission side until the
AQS method_code / detection_limit / poc fields of 1002 and 0021 are read for 2025-08..2025-11 (hh_so2_method_audit.py).
`Fumigation signature' re-grounded: Turner 1970 ch. 5 -- ground-level maxima from an elevated source arrive under unstable daytime mixing
(our GCT-class midday peak, no weekday cycle); inversion break-up fumigation proper is a morning event, so the word is no longer used alone.

## Delivered as chat files this turn (TL commits them; the connector cannot carry PDFs/PNGs and truncates files above ~100 KB)
- hh_preliminary_analysis_v784.tex (332,430 chars, sha1 e3875da4b5dc): tab:so2nwr, fig:so2nwr, remark `Bearing by kernel regression',
  Gauge (bearing) + Note (0021) lines in 8.4, tab:so2place/Placing takeaways `an order of magnitude weaker after', tab:attrib row 3 and
  tab:localstatus4 updated, henry2009 bibitem (turner1970 was already present; the duplicate was caught by the build guard), Figs 6-9
  captions name hh_figures_v3.py.
- hh_fig_so2_nwr.py v0.2 (fig_so2_nwr from met/so2_nwr_sector_v1.csv + so2_nwr_stdout.txt), v3.8 encoding, v3.8 QA, VQA'd on selftest.
- hh_so2_method_audit.py v0.1 (met/so2_method_audit_v1.csv; prints the AQS sampleData re-pull if the slim files lack the fields). Selftest ok.
- hh_figures_v3.py v0.1 -- Figs 6-9 under the one style (hh_style / v3.8 encoding, white ground, DejaVu Serif, >= 7.5 pt, legends below,
  v3.8 QA). fig_gaq_resolution and fig_met_equivalence rendered here on the REAL met tables and VQA'd; fig_sigma_theta and fig_mdm_510649_bf
  rendered on synthetic paths for VQA (real: TL runs `python hh_figures_v3.py all` -- mdm needs tada_raw/drakewell, sigma needs
  met/ksav_1min_hourly_v1.csv). The four PDFs/PNGs rendered here are attached for TL to drop in before Overleaf.

## Figure forensics (the audit TL asked for, Figs 1-14)
Established encoding = hh_figures.py v3.8 + hh_map.py: Palette 20 Denim; ink 14141A, indigo 2B3F7A measured, rust 9C3B1E estimand,
sage 4A6B3A meteorology, orchid 93286B satellite/cost, grey 8C8C86 pending, denim wash DDE3F2 grid, white ground, DejaVu Serif,
nothing under 7.5 pt, titles navy bold, layout QA that withholds a figure. Figs 1-5 comply. Figs 10-14 (hh_figures_v2.py v0.3) comply.
Figs 6-9 deviated and are now redrawn by hh_figures_v3.py:
  Fig 6 fig_gaq_resolution  -- no script on main wrote it (hh_gaq_resolution.py writes CSVs only); the PDF was a matplotlib-default render
                               (tab10 hues, DejaVu Sans, default grid).
  Fig 7 fig_mdm_510649_bf   -- same: hh_network_mdm.py writes a CSV only; default-palette render.
  Fig 8 fig_sigma_theta     -- hh_sigma_theta.py: Palette 19 Bandolier, DejaVu Sans, parchment grid EDE6D6, gold scatter on white (~2:1),
                               5.5 pt class labels, 170 dpi, per-axes legends over data, wrote to fig/ (untracked). hh_sigma_theta.py keeps
                               the statistics; its figure block is superseded.
  Fig 9 fig_met_equivalence -- hh_fig_met_equivalence.py v0.2: 6-6.5 pt legends inside the axes; hue adjacency rust-on-indigo in (b).
                               v3: 7.5 pt, figure legend below, white bar separators, denim band.

## Next
1. TL block: save the four scripts, the TeX and the four figure PDFs/PNGs from this reply; git pull; hash must read 332430 e3875da4b5dc;
   python hh_fig_so2_nwr.py; python hh_figures_v3.py all; python hh_so2_method_audit.py > so2_method_stdout.txt; Overleaf twice; commit;
   paste the method-audit block and the Overfull/Missing lines.
2. If the slim h_42401 files lack method_code/detection_limit: re-pull sampleData 2024-2026 (the script prints the request) and re-run.
3. NEI download into open_data/nei; hh_so2_point_sources.py; name only with a dated document (rule v26).
4. Captions pass Figs 1-14 under prose rule 4; hh_model.py --channel a|b; met/ audit in a fresh chat.
5. Data-grab line (starter prompt): sat (TEMPO/TROPOMI) + 511GA + OpenTopography synthesis, then the PurpleAir comb, then the Google AQ
   sampling design -- each enters Section 8 as a table with a test before any prose is written about it.
