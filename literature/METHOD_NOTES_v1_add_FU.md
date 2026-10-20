## METHOD_NOTES add FU -- 2026-10-19 19:40 CDT (20:40 EDT) (CEAR v1.0.31)  [private]
### Analytics: 2026 daily PM2.5 at 1002 against the EPD flags and the day's weather (native, Bayesian bootstrap, rule before run)
Data: 243 validated POC-3 days (met\epd_1002_poc3_daily_flags_v1) joined to the GHCN daily for KSAV 2026 (AWND, PRCP, TMAX, WDF2); 243 joined.
Model (fixed before the run): log PM = b0 + b_SX SX + b_IM IM + b_IT IT + b_wet 1[PRCP > 0] + b_port 1[WDF2 in 315..45] + b_wind z(AWND)
+ b_T z(TMAX) + c1 cos + s1 sin (one annual harmonic). Weights: Dirichlet(1) over calendar weeks, 4,000 draws, weighted least squares per
draw (hh_l1_bb rule). Dependence check (EN): adjacent-week residual correlation 0.044, under the 0.2 gate, so one-week blocks; 35 blocks.
OLS R2 0.51. Results (median, 95 per cent interval, Pr(b > 0)):
  IM prescribed-fire days  +0.55 [0.44, 0.69]  Pr 1.000  -> +73 per cent  SUPPORTED
  IT wildfire days         +1.05 [0.87, 1.25]  Pr 1.000  -> +185 per cent SUPPORTED
  wet day                  -0.11 [-0.17, -0.04] Pr(b<0) 0.9995 -> -10 per cent  SUPPORTED (washout)
  TMAX (per sd)            +0.15 [0.06, 0.23]  Pr 0.9995 -> +16 per cent   SUPPORTED
  SX siting-fault span     +0.12 [-0.13, 0.46] Pr 0.819  -> UNRESOLVED; the span is a winter-spring block and the harmonic takes part of it
  port-sector wind (NW-N)  +0.07 [-0.06, 0.19] Pr 0.856  -> UNRESOLVED on daily means; the hourly join is the right instrument (tab:model)
  wind speed               -0.01 [-0.05, 0.04] Pr 0.365  -> UNRESOLVED
Consequences: rule S2 is confirmed quantitatively -- the EPD's own IM and IT flags index a 73 and 185 per cent excess, so those 61 days
join the W4 exclusion set before any 2026 window is fitted; rule S1 stands as a term, not a filter, because the SX shift is not
resolvable from 103 days inside one season. met\epd2026_bb_terms_v1.csv is the file of record.
### Three palettes from TL's thirteen frames (hh_palette_vqa P4', constraints per region where the memory is light or saturated)
civic (STA bus at Chippewa Square, Forrest Gump): STA red #641c30, STA blue #1f365e, banner gold #966c47, bus white #a4b7c5, square oak
#555542 -- five colours; a sixth fell inside 25 CIE76 of the blue. weeping (Weeping Time, Dr McClain, the Westside fire): rose red
#90071e, kente green #896149, umbrella light blue #4faadd, umbrella purple #644ce8, headwrap white #def1f1, burnt frame #321911 -- six,
five lightness bands. gothic (Factors Walk, oaks, Bonaventure): cobbles #4e5567, Savannah red brick #6e4d37, Marshall House shutter
#789074, Gracie marble #cdb999, leaf litter #1f1e1b -- five. palettes\palette_savannah_memory_v1.csv carries provenance; the PNG shows the
three ladders. The weeping palette is the residents' companion set; civic and gothic are the visitors' sets and stay out of the
constituency figures (rule FP1).
### Run faults
Flickr: `set FLICKR_KEY=<...>` failed because cmd reads the angle brackets as redirection; type the key bare. AIS 2023: the clip opened
the .zip as text (KeyError BaseDateTime) and Windows refused the tempdir unlink while the chunk iterator held the file; patch_ais_v013
fixes both. Opening windows on the 2026 file alone: TOO-THIN by construction (no pre-period); the run needs the long daily joined to the
2026 table, and the block below writes that join first (columns date_local, mean, site, poc, valid).
