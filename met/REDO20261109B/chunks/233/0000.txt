## BP. Stull met83h parts 2--3: coastal fetch, encroachment and the limits of the worked examples
CEAR v1.0.23; 2026-10-14. Literature note, not a method-run log.

Retrieval chain: hh_reading_graph v0.5 local candidates -> met83h question string
(plume centerline; pollutant dispersion; stable boundary; mixed layer; convective mixed)
-> text_lit/extracts/Practical_Meteorology_2015_R_Stull_OCR_compact__met83h.part2.txt
and __met83h.part3.txt. Both retrieved from GitHub this turn. Part 2 is truncated
near the end by the connector; part 3 supplies the continuation and the exercise page.
Only the passages actually returned below are treated as read.

Locator convention: bracketed p.713 etc. are the extractor's PDF-page locators.
The Project File contents list instead places Mixed-Layer Temperature at printed
p.697 and Gaussian Concentration Distribution at printed p.734. The observed offset
is 16 pages in these chapters. Do not silently use extraction locators as printed
bibliographic pages. Until rendered pages confirm them, cite chapter/equation.

### 1. Sea-breeze TIBL, continuation following extract p.671
Quote: "Above this height, the air still feels the marine influence, and not the
warmer land." Stull's worked case gives 0.365 km at x=5 km, F_H=0.2 K m s^-1,
M=5 m s^-1 and gamma=3 K km^-1. Equation 17.10:
    z_TIBL(x) = [2 F_H x / (gamma M)]^(1/2).
This is a model conditional on heat flux, incoming stratification, fetch and wind,
not a Savannah measurement. It motivates a fetch-sensitive dilution check; it does
not establish the west-side receptors' TIBL depth. A river shoreline cannot be
substituted for the marine shoreline without a new upstream-history argument.
Integration delivered this turn: one dlw in the C12 derivation, with the equation,
its conditions, and the distinction between an onshore indicator and measured z_i.

### 2. Extract p.713, mixed-layer temperature / encroachment
Quote: "Use the potential temperature profile at the end of the night (early morning)
as the starting sounding for forecasting daytime temperature profiles."
Quote: "This method of finding mixed layer growth is called the encroachment method,
or thermodynamic method, and explains roughly 90% of typical mixed-layer growth on
sunny days with winds less than 10 m s-1."
The required inputs are an initial vertical temperature profile and accumulated
heating. The reported 90% is the textbook's regime-specific characterization, not
an R^2 for Savannah and not validation of hh_mixing_height.py.
Integration: a second C12 dlw distinguishing reconstruction from measurement.

### 3. Extract p.714, entrainment / flux ratio
Quote: "This special ratio works only for heat, and does not apply to other variables."
The ratio is A=0.2 for free-convective entrainment heat flux relative to surface
heat flux. General growth relation: dz_i/dt = w_e + w_s.
Do not transfer A=0.2 to pollutant flux, assume subsidence zero, or infer vertical
mixing from the unchanged coefficient in a binary sea-breeze sensitivity check.
Integration: the second C12 dlw includes entrainment and subsidence explicitly.

### 4. Extract pp.718--719: repeats of BL
The neutral profile and the worked stable profile are returned again; no new result.
The worked 11.3 versus 5.9 m/s comparison is illustrative, not an observed Savannah
bias or a calibration of the kernel's misfit. The logarithmic relation requires
neutral, horizontally suitable conditions; it is not 'exact on overcast hours'.

### 5. Extract pp.749--750 and p.757: repeats of BC / exercises
The 75 m stack and its roughly 292 m equilibrium centerline are a worked example,
not the Savannah mill's effective stack height. The example cannot identify the
actual 1.6 km footprint or exclude a ground-level contribution by itself.
Part 3 returns the remaining footprint example and exercises A11--A22: no new
empirical observation is licensed. No new sentence is owed from these repeats.

### 6. Corrections to earlier literature integration
Stull's worked sigma_v>sigma_w example demonstrates anisotropy consistent with one
stable example; it is not a necessary-and-sufficient stability classifier.
Angular sigma_theta^2 is not velocity variance or a component of TKE. The day/night
sigma_theta contrast does not hold shear production fixed and does not identify
buoyancy production. The patch replaces both earlier dl lines with these limits.

### Delivered integration
patch_v7100an_verified.py adds the two C12 relations and replaces the two misleading
one-minute-wind relations. It also withdraws the FRS exposure lower-bound inference
identified during source checking (documented in METHOD_NOTES BQ).
No manuscript status or causal attribution is promoted by this reading.
