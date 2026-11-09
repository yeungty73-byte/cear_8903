## CM. Politis & Romano 1994 read; the stationary bootstrap replaces the fixed block; CloudConvert OCR tool; references received -- CEAR v1.0.24, 2026-10-15, Fable
Read (attached by TL, pp. 1303-1304): the stationary bootstrap resamples "blocks of random length, where the length of each block has a
geometric distribution" with P(L = m) = (1-p)^(m-1) p, start points uniform on 1..N, the series "wrapped around in a circle so that X_1
follows X_N", and -- the property the moving block lacks -- "conditional on the original data ... the pseudo-time series is actually a
stationary time series" (Proposition 1). Their own framing of the choice: the method "is essentially a weighted average of these moving blocks
bootstrap distributions ... where the weights are determined by a geometric distribution", and "how to choose b in the moving blocks scheme and
how to choose p in the stationary scheme ... becomes a smoothing problem". Earns the remedy's form: hh_network_shift v0.1.5 replaces the
3-week moving block of v0.1.4 with the stationary bootstrap at p = 1/3 (mean block three weeks, so v0.1.4 is reproduced in expectation),
circular wrap, 600 draws; the moving-block se is printed beside it for one cell. On a planted AR(1) weekly series the two agree to 10%
(0.062 vs 0.056). Register row `network shift': remedied (stationary se); the normality PARTIAL stays listed. One sentence owed to the
Network-shift dlw's method clause: `sampling variance by the stationary bootstrap of Politis and Romano, mean block three weeks' with the
citation politisromano1994 -- after the parallel session's ax edit of that dlw is read, so the two sessions do not write the same clause twice.
Also received and shelved for the next passes: Talts et al. 2018 (SBC: the posterior-calibration test for tab:pool -- the rank-histogram
procedure replaces the p. 188 contour count), Lahiri 2003/2013 ch. on block length, Kennedy & O'Hagan 2001 (already cited; the inadequacy term
of 8.3), Hoeting et al. 1999 (BMA; C10's lineage), Hoerl & Kennard 1970 (ridge; the collinearity line), two 2024 PurpleAir calibration papers
(physics-based correction; high-RH model) -- the A4 sentence of CC/CE gains its 2024 literature when those two are read.
CloudConvert: hh_cloudconvert_ocr.py v0.1 runs import/upload -> convert pdf->pdf (engine ocrmypdf, OCR on) -> optimize (profile archive) ->
export/url per file, skips files that already have a text layer, logs bytes in/out and job id to met/cloudconvert_log_v1.csv, and prints every
API error whole; the key is read from CLOUDCONVERT_API_KEY and never written. First target: Liss & Slinn 1983, Air-Sea Exchange of Gases and
Particles (the dry-deposition and sea-salt chapters are the sink the kernel omits, BA/BH). If the API rejects `engine: ocrmypdf' or `profile:
archive', the error text names the accepted values and the script is corrected in one line.
