# Dispersion kernel specification, 2026-10-08 (CEAR v1.0.7) — `tools/hh_dispersion.py` v0.1

Sources read this turn (attached PDFs): Snyder et al. 2013 (RLINE), Venkatram & Horst 2006, AERSURFACE User's Guide EPA-454/B-20-008, Karner et al. 2010, EPA PM hot-spot guidance (2015 ed.), Hagler et al. 2020, Chang et al. 2015, Isakov et al. 2017.

## What the kernel computes
phi_{s,r}(m_t) [s m^-2]: concentration at receptor s per unit line-source strength on segment r under hour-t meteorology. Dose = sum_r phi_{s,r}(m_t) · q_{r,t}, with q_{r,t} = H_{r,t} (trucks h^-1 from TADA class 5-13) × EF (g veh^-1 km^-1, MOVES or C-LINE defaults) / 3600 / 1000 per metre.

## Formulation (RLINE, Snyder et al. 2013)
- Line = sum of ground-level Gaussian point sources, integrated numerically; spacing < min(receptor distance, sigma_y)/3 (their §2.4 and Eq. 23–24 motivate the receptor-distance rule; the sigma_y rule was needed to pass the Calder check below).
- Vertical spread: stable sigma_z = a (u*/U_e) x (1 + b_s (u*/U_e) x/L)^(-2/3); unstable (1 + b_u (u*/U_e) x/|L|)^(-1); a = 0.57, b_s = 3, b_u = 1.5 (Eq. 18–19). Implicit in U_e through the mean plume height zbar (Eq. 20).
- Horizontal spread: sigma_y = c (sigma_v/u*) sigma_z (1 + d_s sigma_z/L) stable; (1 + d_u sigma_z/|L|)^(-1/2) unstable; c = 1.6, d_s = 2.5, d_u = 1.0 (Eq. 21–22).
- Effective wind U_e = sqrt(2 sigma_v^2 + U(zbar)^2), sigma_v^2 = 0.6 w*^2 + 1.9 u*^2 (Eq. 7–8); meander weight f = 2 sigma_v^2/U_e^2, meander term radial 1/(2πR) (Eq. 11–17).
- Minimum source–receptor distance 1 m; receptor height 1.5 m default (PurpleAir mounting heights are request #5(2) to CEAR).

## Meteorological bridge (v0.1; the part to replace with AERMET)
KSAV gives U at 10 m, direction, cloud; hh_hourly_v2.csv already carries the Turner class. Golder (1972) maps class → 1/L given z0; u* from the log law with Businger–Dyer corrections; w* = u*(z_i/(k|L|))^(1/3) with z_i = 1000 m for unstable hours only; sigma_v ≥ 0.2 m s^-1 (AERMOD floor). RLINE's own low-wind u* adjustment (Qian & Venkatram 2011) is not implemented; stable light-wind hours will have slightly too-small u* and therefore slightly too-small sigma_z, i.e. conservative (higher) concentrations.

## Why not the Horst–Venkatram closed form
Venkatram & Horst (2006) show the HV approximation holds within 1% except for wind angles approaching 90° to the line and normalised concentrations below 10^-2. The receptors here sit beside I-516 and Augusta Rd/SR 21 at all angles, and a first implementation of HV in this script reproduced errors of 40–50% at 60° in my own geometry handling. The numerical sum is vectorised and costs ~1 ms per segment-hour; for ~12 segments × 11,712 hours × 9 polygon-centroids that is minutes, not hours. HV stays as a future fast path once the geometry handling is validated against the numeric sum.

## QA run in __main__ (passes)
1. 10 km line, wind normal, ground-level source and receptor: plume term equals Calder's infinite-line formula sqrt(2/π)/(U_e sigma_z) to <1% at x = 50, 200, 500 m for classes B, D, F; the total exceeds it by the meander share f (0.02–0.05 for D/F, 0.35–0.42 for B as RLINE specifies).
2. Convergence n = 129 vs 1025: ratio 1.000.
3. Calm limit (0.3 m s^-1): upwind/downwind ratio 0.5, i.e. meander carries half the mass upwind as the model intends.
4. Near-parallel wind (85° from normal): concentration falls to 0.14 of the normal-wind value at 100 m, which is the regime where meander and parallel-wind handling matter and where RLINE's own evaluation reports its weakest skill.

## Surface roughness table (`met/aersurface_z0_nlcd_v2.csv`)
Values are AERSURFACE Table 6-6 (EPA-454/B-20-008, pp. 6-11–6-12) verbatim for the NLCD 2001–2016 class system used by Annual NLCD, read from the OCR'd copy of the Guide on 2026-10-08. The Developed classes 21–24, Pasture/Hay and Cultivated Crops carry the Guide's airport / non-airport split: non-airport Developed 0.02–0.04, 0.05–0.10, 0.2–0.3, 0.7 m; airport Developed 0.01–0.08 m. KSAV is an airport tower, so the met bridge in hh_dispersion.py takes the airport rows for Developed cells within 1 km of the anemometer; receptor-side z0 for the nine SAGIS polygons takes the non-airport rows. The earlier v1 table (derived by the §2.4.1.3 mixture rule before Table 6-6 was legible) overstated non-airport Developed roughness by 1.1–2.2× and has been removed; nothing was run on it. Aggregation is ZORAD: inverse-distance-weighted geometric mean within 1 km by 30° sector. Seasons: 1 late autumn/winter no snow, 3 spring, 4 midsummer, 5 autumn (season 2 unused in Savannah).

## Receptors, in planning terms
Hot-spot practice places receptors where people are present over the averaging time, at breathing height, outside the right-of-way (EPA 2015 guidance). For this study the receptor set is a 100 m grid clipped to the nine SAGIS polygons plus the three sensor points and the L&A monitor, so that the modelled dose can be compared both to the sensors (validation) and population-weighted by block group (exposure). Nothing in this file changes a Table 31 status; it specifies the traffic layer that S4 waits on.
