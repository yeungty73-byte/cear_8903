## METHOD_NOTES add EV -- 2026-10-18 16:40 CDT (17:40 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 16:31 CDT (commit 2083130)
patch_v7100cv: all eight anchors 1 x, changelog; build 2 lines (both justified in cv). findstr for machine prose: one hit, tab:model L557,
'are restated once \\repofile{...} enters the design' -- temporal 'once', not the pattern; the caption is 211 words and second in the
queue, so it goes in the caption pass regardless. M7 v2: 15 stations with >= 24 months, 14 shared months, PC1 share 0.391, mean pairwise r
0.213 (Descriptive): no dominant common factor in heavy counts; stations move separately, which is what M3 found pairwise.
### Dropbox copy of every knit
hh_pushdoc.py already mirrors into %CEAR_DBX%\\mirror when CEAR_DBX is set; TL wants the CEAR folder itself. hh_mirror_pdf.py copies the
PDF, prelim_log.txt and the TeX into CEAR_DBX (root), size-verified; it runs after hh_build.py in the run block. One-time:
setx CEAR_DBX "C:\\Users\\TimothyLeung\\Dropbox\\Tim L's audio-textbooks!\\COMP\\data science\\research\\CS8903_CEAR" (new window afterwards).
### Status of the L1 forms (pollutant at the receptors against routed traffic), for the record
Likelihood-based forms, all on a GP space-time prior: first (Gaussian), second (skew transform, power 0.988), third (Student-t nugget,
nu 4). All three failed the cool-season held-out coverage check (0.86-0.87 against 0.90) and returned no verdict; the third ruled out heavy
tails as the cause, so the shortfall sits in the smooth time-varying part, whose variance is fixed across seasons (fourth form, seasonal
variance, written as a rule, not run). Likelihood-free: hh_l1_bb.py, the Bayesian bootstrap -- Dirichlet(1,...,1) weights on calendar
weeks (two-week blocks when the adjacent-week residual correlation exceeds 0.2), weighted regression of the daily excess on heavy, light,
wind and month; the Dirichlet-process limit of Ferguson (1973) and Rubin (1981). Results on real data: NO2 FREIGHT-LINKED-BB at pooled and at
all three receptors, Pr(beta_H > 0) = 1.000, Pr(beta_L > 0) 0.01-0.22; class-robust (hh_l1_bb_r11) CLASS-ROBUST-BB everywhere, heavy-only
to joint ratio 0.59-0.87. PM2.5 (met/l1_bb_pm25_v1.csv): the opposite sign pattern -- pooled Pr(beta_H > 0) = 0.024, Pr(beta_L > 0) = 0.990,
TRAFFIC-LINKED-BB at pooled, hudson, ogeecheeton and in the warm season; woodville and the cool season UNRESOLVED; BB1 correlation 0.33 at
pooled, so two-week blocks were used as the rule requires. Reading: NO2 excess follows the heavy class, PM2.5 excess follows the light class
and not the heavy one. That split is the current state of the traffic -> residential pollution foundation and it is Bayesian but
likelihood-free; it has not yet entered the TeX beyond the L1 panel staircase (v7.100cp, cq). Open: the NO2 beta scale (3e14) says the
dilution-weighted volume is unnormalised -- report per standard deviation of the regressor before any figure. Planned (rule written,
Lyddon, Walker and Holmes 2018): posterior bootstrap centred on the third-form GP, c between the plain bootstrap (c = 0) and the GP
posterior (c -> infinity); then DP-mixture split of stagnant against ventilated days and BART on met/l1_design_no2_v1.csv and _pm25_.
### What HOLC_2022 (Lane et al. 2022 block file) added
1. cear_lane_validate.py: 2,023,728 national rows scanned, 3,972 Savannah CUA block-grade rows, 3,761 blocks, 60 of 60 workbook cells
   reproduced; population-weighted means by grade for NO2 and PM2.5 (2010), descriptive.
2. Identity K over five strata (A-D plus ungraded N): Black-White gap NO2 1.556 ppb = 0.434 between + 1.122 within (72 per cent within);
   PM2.5 0.858 = 0.233 + 0.625 (73 per cent); the largest within contribution sits in the ungraded blocks (NO2 1.107, PM2.5 0.605),
   whose between term is negative. Inside the A-D core NO2 0.213 = 0.107 + 0.107; grade-D NO2 gap reversed (-0.54).
3. E2 (Dirichlet block-group and tract reweighting) and E3 (tract-shared CACES error, s 0.05-0.20): CUA terms supported and stable for
   both pollutants; core terms unresolved (NO2) or unstable under E3 (PM2.5). TeX: subsection 'Redlined grades and the ungraded city',
   tab:lanescope, dr:redline (Identity K, within kernel), fig:lane_split.
4. Bridge to traffic: hh_dasgupta_decomp.py (two-factor, order-free, Table 1 reproduced) waits for a tract-level heavy-traffic tercile
   from the TADA stations routed through hh_linesource_weight; then the Black-White gap splits into grade effect, traffic-class effect and
   rate effect, bound by Kitagawa's caution (association, not cause).
5. Negative result on record: hh_diesel_disparity on TEMPO pixels found 1 HOLC cell per grade -> TOO-THIN; the block file, not the
   satellite grid, is the HOLC instrument.
