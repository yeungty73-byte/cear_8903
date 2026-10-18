
## METHOD_NOTES add EO -- 2026-10-18 11:46 CDT (12:46 EDT) (CEAR v1.0.29)  [private]

### 1. TL's critique, accepted in part
- The dose-cone test asked whether a road plume's upwind-downwind geometry appears at the receptors; failing it rules out a near-road plume,
  not the daily influx of traffic. Writing that as 'no coincidence, only a shared clock' overstated it. The NO2 bootstrap (class-robust)
  now shows the influx does reach the receptors' daily dose.
- What is still missing is a comparison group. Tybee is one coastal site, not a residential control; a weekday excess at the west-side
  receptors could be city-wide traffic. The freight-and-redlining claim needs within-group vs between-group contrasts across Savannah.

### 2. Rule before the run: hh_between_within.py v0.1
Units TEMPO cells; groups HHEJ (receptor-polygon circles, approximate until the perimeters), HOLC D, C, A-B, ungraded; D split by today's
Black share. Outcomes: NO2 level and weekday signature per cell (weeks as units). Bayesian hierarchical model, unadjusted (total
disparity) and adjusted (distance to terminal and interstates). Contrasts HHEJ-AB, D-AB, HHEJ-D, D_notBlack-AB, HHEJ-NG; rho between.
Checks: >= 8 cells per group (TOO-THIN otherwise), Moran's I of residuals (SPATIAL flag), >= 20 weeks per cell.
Power note: the HHEJ area (about 12 km2) holds only a few 0.02-degree cells, so HHEJ contrasts may be TOO-THIN; if so the redlining
contrast D-AB carries the between-group evidence and the HHEJ cells are described, not graded.
Native selftest: planted HHEJ level and signature recovered (Pr 1.000); planted-null D-AB estimate equals the sample difference.

### 3. PM2.5 bootstrap (TL run): joint fit TRAFFIC-LINKED-BB pooled (Pr(sum > 0) 0.973) but the one-class check is SUPPRESSION-SUSPECT
everywhere: joint beta_H negative, heavy-only weak (Pr 0.94 pooled, 0.998 og, 0.81-0.87 wv hh), light-only positive. PM2.5's weekly cycle
follows the whole fleet; no class attribution. Matches the earlier class regression.

### 4. Housekeeping from TL's log
- CEAR_DBX was overwritten by a placeholder: rerun setx CEAR_DBX with the real path, in a new window.
- hh_build v0.2 (other session): tlmgr download failed at the Illinois mirror; set tlmgr option repository https://mirror.ctan.org/systems/texlive/tlnet.
- Notes letters EB (READING) and EN (METHOD) were taken by the other session; this turn uses EC and EO (directive 18).

### 5. Directive audit
Kept 2, 3, 4, 5, 6, 7, 9, 10, 11, 14, 16, 18, 19 (Lane 2022), 20, 21, 22, 23, 24. Partly 1. Not this turn: 8, 15, 17 (no figure, no compile, no caption).
