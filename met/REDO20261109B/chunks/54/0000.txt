
## METHOD_NOTES add DW -- 2026-10-17 (CEAR v1.0.28)  [private; nothing below is cited in the TeX]

### 1. Weekly-cycle runs (TL, 2026-10-17 08:11 ET, 07:11 CST)
- NO2 (TEMPO, 337-339 days): adjusted C~ = 0.62 [0.44, 0.80] wv, 0.59 [0.43, 0.73] hh, 0.39 [0.24, 0.52] og (10^15 molec cm-2); r_H 0.12-0.18; all SUPPORTED. Raw beside: 0.69, 0.63, 0.41. Tybee placebo +0.11 (regional weekly cycle, removed by the difference).
- PM2.5 (335-825 days): adjusted C~ = 0.07 [-0.23, 0.39] wv, -0.13 [-0.62, 0.39] hh, 0.16 [-0.11, 0.45] og; MDI 0.31, 0.50, 0.28; all NOT-DETECTED.
- The NO2 ordering wv > hh > og follows distance (0.6, 1.04, 3.4 km).
- Limit: one contrast cannot separate heavy from light-duty volume. Pre-registered next: two equations, (Mon-Fri) - Sun and Sat - Sun, with class ratios r_H and r_L from Drakewell F1-F3 and F8-F13; solve for (beta_H, beta_L) with week-block intervals; beta_H interval > 0 => freight-specific.

### 2. Figure grammar (applies to every fig*.py from this turn on)
- (G1) A figure draws its decision rule as a region, a band or a threshold the marks can be inside or outside of; the verdict is read off position, not off a legend word.
- (G2) New method at full strength, old method as a tint of the same hue joined to it.
- (G3) Colour encodes one variable per figure (tracer, or receptor), shape encodes a second; never both on colour.
- (G4) Captions carry Object, Rule, Status (+ Comparison, Premise or Limit when present) and a back-link; no notes letters, no version tags, no file names of notes.
- (G5) Subscripted symbols in figure text go through mathtext ($H_{\mathrm{cal}}$), never as plain 'H_cal' (the kerning fault TL found in fig 17).

### 3. Private speech
READING_NOTES, METHOD_NOTES, the assumption register and CHECKPOINT files are version history. The TeX states each rule where it is used (derivation panel, caption Rule line) and cites that internal anchor. hh_fig_story_audit.py lists every TeX line that points outside the manuscript; each is translated, none is deleted without a replacement anchor.

### 4. Amendment R7 (reading graph on short documents)
For texts under 30 pages: --window 80 --maxdf 0.75; grep eligibility otherwise excludes every core phrase (Karner 2010: 1 of 56 eligible).

### 5. Palette roles
hh_palette_v2.py: tracer pair bbsky-nciorange (hue gap 180); site triad bbemerald, ncimagenta, pwcobalt (gaps about 120, L* 40-60); fills ttcream, ccparch, pwrose, ccgold; reference bbnavy (contrast 18.7). Old method = tint. The earlier navy-amber and rust-indigo pairs remain in hh_style.py for figures not yet redrawn.
