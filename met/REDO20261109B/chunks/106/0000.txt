## METHOD_NOTES add FV -- 2026-10-19 20:10 CDT (21:10 EDT) (CEAR v1.0.31)  [private]
### Your run: three results
1. Opening window 2023-07-26 on the joined daily (1999-2026 plus EPD 2026, POC 3, valid=Y, 47 W4 exclusions): SPIKE-REFRACTORY, n 580,
   Pr_c_pos 0.9725, Pr_b_neg 0.9995, tau mode 365 (share 0.95). Fourth run, fourth agreement on sign; the horizon still settles only
   without a regional control. 2022-08-31 unresolved (Pr_c_pos 0.022). 2026-07-15 TOO-THIN at n 410: the rule counts post-days and the
   validated series ends 08-31 (47 post-days); the valid in {Y, R} sensitivity (95 post-days) is the next run, and is still thin.
2. AIS 2023 clip works at v0.1.3: seven days, 48,000-61,500 frame points per day, 120 hour x class rows (24 x 5), one day at 106 rows
   (a receiver gap on 2023-01-05, hours missing -- flagged, not imputed, per A3). Full-year 2023 is ~1 GB of zips streamed one at a
   time; it goes through autopush below. 2024 stays blocked on the stale listing; 2025 runs after 2023.
3. The join file d_1999_2026_plus_epd_v1.csv replaced 1002 POC-3 2026 rows (15,237 kept + 292 added) and is the daily of record for
   2026 until EPD's certified data arrive (2027-05-01).
### Two portraits
W. W. Law at the pew: sampled palette law_pew -- corduroy camel #ca9e8f, stained-glass blue #64c9cf, church brick #734953, pew oak
#cc844a, tie navy #0b0252 (five; CIE76 >= 25, three bands). The stained-glass medallions hold two portraits; if they are Gilbert and
Law's predecessors at First African Baptist, that is the frame's own claim and needs the church's caption before the TeX repeats it.
The second frame (two people with a Harriet Tubman lantern statue and a Church of God in Christ poster) cannot be Rev. Ralph Mark
Gilbert, who died in 1956; the frame is modern and the people are unidentified. It is sampled as tubman_lantern (bronze #151618,
trench #fef7e2, winter sky #90c1e9, poster red #ba6059; four) and held out of every constituency palette until the people are named.
Rule FP2: no portrait palette is attached to a person the frame does not identify.
### Gemini's palette block and the symbolism notes
The hexes in Gemini's \definecolor block are the sampled ones except headwrap (DEFFF1 for DEF1F1); the Tier roles ('Rain-blockage
indicator', 'Particulate sensor status LED', 'Stagnant boundary-layer midnight soot') are proposals that bind a memory colour to a
figure semantic, and they are not provenance. palettes\cear_palettes_v1.tex carries the corrected hexes with their frame provenance
and the roles as comments; hh_style.py takes the names once the caption pass decides which figure draws which set. The attire
readings (McClain, Lavigne, Thomas, Bullard, Pastor Gordon) are kept in the palette addendum as the identity layer the colours serve;
the measurable half is the CSV. On TL's guess that the Weeping Time speaker in mudcloth is Dr Bullard: the frame does not identify
the speaker and Bullard's public attire is the tailored suit and yellow tie Gemini describes, so the guess is unsupported and the
speaker stays unnamed (FP2).
