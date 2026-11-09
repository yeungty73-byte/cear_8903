
## METHOD_NOTES add EP -- 2026-10-18 12:03 CDT (13:03 EDT) (CEAR v1.0.29)  [private]

### 1. Directive 1 lapse, admitted
The last native graph run was cov86a (Gneiting excerpt, 2026-10-17); turns since then cited readings without a graph run. This turn:
red86a on Lane et al. 2022, natively, and its five quotes drive the v0.2 upgrades.

### 2. TL run faults and fixes
- hh_tempo_field_v2.csv is a per-window summary (cid, mean_other, mean_down, size_*, win, source, d_km, lat, lon), not a scan-level file:
  v0.1 'run' cannot find a time column. v0.2 reads it as level only (source P rows, size-weighted over windows); the weekday signature needs
  sat_tempo/pixels.csv.gz (1.66 MB, scan-level; header to be checked).
- HOLC pull worked: 26 Savannah polygons, A 3, B 8, C 4, D 8, E 3. Grade E is kept apart.
- Census pull failed on DNS for www2.census.gov: v0.2 'pull-bg' uses TIGERweb REST.
- Build: TinyTeX 2025 against the 2026 CTAN repository; tlmgr cannot cross releases. Fix: point tlmgr at the frozen 2025 archive
  (tlmgr option repository https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2025/tlnet-final), then install tocloft placeins.
- CEAR_DBX still unset in that window (setx applies to new windows only).

### 3. Rule before the run (v0.2)
PWM contrasts HHEJ-AB, D-AB, HHEJ-D, D_notBlack-AB; Lane intraurban I_D, I_AB, I_HHEJ; between-grade share; grading by dr:grade;
>= 8 cells per side; Moran flag. Expected power: 26 HOLC polygons at 2-5 km pixels -> few cells per grade; TOO-THIN outcomes are
reported as such, and the CACES block-level surface is the remedy (wish list).
Native selftest: PWM HHEJ-AB supported (Pr 1.000); I_AB below the mapped PWM (Pr 0.000); grade E excluded; field summaries give level only.

### 4. Directive audit
Kept 1 (red86a native), 2 (Q-ED1..5 -> U1..U5), 3, 4, 5, 6, 7, 9 (v0.2 beside v0.1), 10, 11, 14, 16, 18 (main at 15995e9; ED, EP free), 19, 20, 21, 22, 23, 24.
Not this turn: 8, 15, 17.
