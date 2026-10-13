# CHECKPOINT_v34.md -- 2026-10-13 CEAR v1.0.19 (continues v33)

## State of main at this checkpoint
- main = 8c8192b (2026-10-13 05:59Z). TeX of record on TL's tree: v7.98 (Overleaf'd 10-12 night); build_v798.py, DATA_GRAB_REGISTER.md.
- text_lit/: 134 texts indexed by hh_reading_terms v0.3 (text_lit/terms/terms_index_v1.csv). 15 EMPTY, of which 13 are fig_*.txt
  (self-output) and two are scanned: `Introduction to Dynamic Meteorology (Solutions) (2003) Holton' and `1987TO~1.txt' (79 pages, 0 tokens;
  by name and length this is Toxic Wastes and Race 1987 -- the OCR candidate for the ucc1987 citation).
- text_lit/extracts/: v0.2 diagnostic output still on main (92 Viscelli, 28 Bullard, 26 CBA parts; no Corburn -- `--auto Corburn' matched
  nothing because the 60-char slug ends before the author). To be replaced by the v0.4 run below.

## Findings of record this turn
1. Ligature root cause. The PDF text layer keeps the Unicode presentation glyphs U+FB00..FB04 (`traﬃc', `signiﬁcant'); the v0.3 tokeniser
   accepted A-Za-z only, so every such word split (`signi' + `cant', `scienti', `nding', `uence', `speci', `cial', `identi'). Corburn's v0.3
   table carries all of them. v0.4 NFKC-normalises at read; the corpus repair stays for texts that truly dropped the glyph (`coe icient',
   `land ll'), now gated by a healthy-shelf dictionary instead of a 20x ratio (v0.3 found 21 repairs; most broken forms were above the ratio).
2. Shelf contamination. fig_*.txt, cear_8903_prelim.txt and hh_preliminary_analysis.txt were counted as shelf. Excluded.
3. Near-duplicates not caught by file name: Pulugurtha (`&' vs `;'), Schulte--Venkatram (same), Jason's Law 2015 (two names), TEMPO 2017
   (plain and _ocr). Each pair flattened its own keyness by counting against itself. v0.4 skips on top-300-stem Jaccard >= 0.85 with
   token and page counts within 3 percent, and writes duplicates_v1.csv.
4. Shelf-wide keyness ranks EJ register words (community, health, local, public, people) at the top for every EJ book because the
   reference shelf is mostly atmospheric physics. v0.4 adds cohort keyness (book against its own domain's other books) and generic
   damping by document frequency; shelf keyness is kept as a column.

## Scripts (this commit)
- hh_reading_terms.py v0.4 -- NFKC; healthy-shelf ligature repair -> ligature_repairs_v2.csv; self-output excluded; near-duplicate skip;
  cohorts (ej, freight, airq, met, hydro, statmech, stats, policy, other) from path/title rules, override via terms/cohorts_override.csv;
  z_shelf, z_cohort, df_share, proper flag, score; cohort_<name>_terms.csv = subject-domain grep lists; bigram PMI. --selftest passes.
- hh_reading_extract.py v0.4 -- terms by score (proper excluded), --question overlay x2, one passage per page (merged windows), MMR
  diversity (lambda 0.7), chapter-opening pages forced in (--chapters 3), budget --budget 4 parts; --auto matches slug or file name.
  --selftest passes (chapter pages found, twin pages 21/22 not both chosen, proper noun excluded, budget respected).

## Next
1. TL runs the block (terms v0.4 over the shelf; extracts for Corburn, cba2005, Viscelli, Bullard at budget 4/3/4/3; UCC 2007 at 3).
2. Fable reads the extracts from main (about 14 connector calls), writes literature/READING_NOTES_v1.md page-anchored notes, then the 8.6
   rewrite (readership A) with the SAGIS row into tab:geo in the same build. Rule unchanged: no sentence from a text without a note.
3. hh_pdf2txt.py v0.2: add unicodedata.normalize("NFKC", ...) at write so future txt never carries the glyphs; OCR pass for 1987TO~1 and
   the Holton solutions (pymupdf + tesseract, or skip Holton -- it is not cited).
4. Data side unchanged from v33: Fig 12 at figure* width; NEI loader column fix (tab:so2sources from disk); TROPOMI 2020-01..2025-05 run;
   hh_figures.py / hh_map.py / hh_figures_v2.py 7.2-in canvases per the print audit; GA511 poll keeps running (snapshot cannot date pre-10-01).
