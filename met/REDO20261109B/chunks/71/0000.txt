
## METHOD_NOTES add EN -- 2026-10-18 11:32 CDT (12:32 EDT) (CEAR v1.0.29)  [private]

### 1. Local build (TL run)
TinyTeX (TeX Live 2025 under %APPDATA%\TinyTeX) is on PATH; pass 1 stopped at '! LaTeX Error: File tocloft.sty not found'. hh_build v0.1
then wrote that failed log over prelim_log.txt and hh_pushdoc pushed it (commit 6041a4b). Restore: git checkout 84aa355 -- prelim_log.txt.
hh_build v0.2: missing .sty -> tlmgr search --global --file -> tlmgr install -> rebuild (<= 40); prelim_log.txt only on success.

### 2. Link badges (rule fixed before choosing)
Candidates: every palette colour with white-on-fill contrast >= 4.5. Score: minimum CIELAB Delta E76 to the house text colours
(bbcrimson, bbgold, bbemerald, bbsky, bbnavy, ttpurple, pwcobalt, nciorange, ncimagenta, judgement 185C78 and 15516A, sage).
Winner APTN brown 6E4A2E: min Delta E 37.6 (to bbcrimson), contrast 7.83; runners-up Tipi Tales brown 5E4530 (35.0), Classroom brown 6E5238
(34.0). Greens in the open 100-172 deg arc fail: stgreen 10.5 and pwgrass 15.1 from bbemerald. Filled badge (like the judgement badge),
sans bold, so it reads apart from the framed A, C, R, M, D labels.

### 3. 'clock' -> 'daily influx' (TL): five caption and prose sites rewritten; H_clock -> H_influx; residual 'clock' lines are listed by the patch.

### 4. Directive audit
Kept 2-7, 9-11, 14, 16-18, 20-24 (main at 6041a4b; EB, EN free). Partly 1. 8: badge colour by rule, no figure. 15 waits on the build.
Analytics this turn: the PM2.5 bootstrap and its one-class check are in the run block (rule unchanged from NO2).
