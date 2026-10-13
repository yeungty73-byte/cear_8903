# CHECKPOINT_v32.md -- CEAR chat scaffold, v32 (2026-10-12 20:1x CDT / 21:1x ET, chat v1.0.19 turn 1)
Read CHECKPOINT.md, then v29, v30, v31. The prose rule (v30) and D0-D13 stand. SKILL.md did not surface in this
Space's file index on two searches this turn; the rules are applied from CHECKPOINT.md and the chat record, and the
first thing v1.0.19 does when SKILL.md is re-pinned is read it.

## Where things stand (facts of record, not re-derived)
- main is 8a3d88c: TeX on main is v7.83 (325,879 chars). TL's tree carries v7.94 (363,233 chars, sha1 d8b3a4b08c9e),
  attached to this chat as hh_preliminary_analysis.tex. v7.94 = v7.93 QA pass + tab:so2sources (International Paper
  Savannah, 24.9 deg / 1.6 km from 1002, NEI SO2 4,260-9,495 t/yr, Form 8-K 2025-08-20) + Storm Events mask (28/17/0 h)
  + AQS regional monitor inventory (no NO2, no CO in the box). Not on main: v7.84-v7.94, hh_figures_v3.py (v0.3.1),
  hh_fig_so2_nwr.py, hh_so2_method_audit.py, hh_aqs_so2_full_pull.py, hh_tada_season.py, hh_storm_mask.py,
  hh_aqs_crawl.py (v0.3), hh_nei_echo_pull.py (v0.3), build_v785/786/787/788/789/790/793/794.py, patch_v1018a-d.py,
  Figs 6-12 PDFs. ONE commit from TL's tree (git add of all of the above) brings main to v7.94.
- Open defect: Fig 12 fig_westside_frm (hh_figures_v3.py v0.3.1) -- y-axis label clipped at the left margin, the year tick
  labels run into the legend row. hh_figures_v3.py is not on main and is not in this sandbox: attach it and the fix is a
  patch on the file as it is, not a rewrite from memory.
- hh_so2_point_sources.py still skips open_data/nei/echo_nei_so2_ga.csv: loader wants column `emissions` (tons),
  hh_nei_echo_pull.py writes `emissions_tons` in pounds. One-line rename + /2000 in the pull script; pending.
- TROPOMI coverage, read from sat_tropomi/fetched.json on main: 2019-08-06..2020-01-06 and 2025-06-01..2026-09-26.
  The 2020-01-07..2025-05-31 span (65 months) was never fetched. The chat's `seven-year pre-history' of v1.0.18 was
  wrong; the TeX is right (A:bg row says `TROPOMI 2019 baseline'). DATA_GRAB_LEDGER gets this line; the gap is a
  sat_batch.py run, not a new source.

## Three roots (TL, 2026-10-12): the inventory now points at the right second root
- repo      C:\Users\TimothyLeung\cear_8903_repo
- dbx_cear  C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\science\8903\CEAR   (Drakewell daily CSVs, the
            decompressed StormEvents_details-ftp_v1.0_d20YY_c2026MMDD.csv files, other 50 MB+ CSVs)
- dbx_met   C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics
v0.1 of hh_inventory3.py pointed dbx_cear at ...\COMP\data science\research\cear_8903, which does not exist; that is
why inventory_3roots.csv (2026-10-12) holds 1,190 repo rows + 15 dbx_met rows and nothing from the CEAR folder.

## Delivered this turn (text; TL copies into the repo and commits with the v7.94 set)
- hh_inventory3.py v0.2 -- corrected roots; JSON/JSONL/.json.gz profiled (top-level type, record count, keys) to
  inventory/json_profile_v1.csv; CSVs above 25 MB streamed (exact rows, header, first/last date, id column) to
  inventory/bigcsv_profile_v1.csv; `attachable` flag (<= 25 MB) in the main inventory; sha1 cap 1 GB. Selftest ok.
- hh_pdf2txt.py v0.1 -- PDFs under literature\, books\, dbx_met -> text_lit/<root>/<relpath>.txt with page markers,
  running heads/feet and bare page numbers removed, de-hyphenated; files above 90,000 chars also written as .partK.txt
  so each part passes the connector; text_lit/pdf_text_index_v1.csv with pages, chars, needs_ocr (< 200 chars/page).
  PyMuPDF if present, else pypdf. Selftest ok (6-page generated PDF: head and page numbers stripped, body kept).

## Next (in order)
1. TL block (below): run both scripts; commit inventory/*.csv, text_lit/pdf_text_index_v1.csv and the text_lit/*.txt
   files (text only, no PDFs) with the v7.94 set. Paste the two console tables (JSON files; CSV above 25 MB) and the
   index tail: that is how the next turn asks for a JSON by shape and a CSV by date range instead of by guess.
2. Attach hh_figures_v3.py -> patch_v1019a.py for Fig 12 (left margin, year ticks vs legend), VQA at figure* width.
3. hh_nei_echo_pull.py v0.4: `emissions` in tons; re-run hh_so2_point_sources.py so met/nei_so2_sources_v1.csv exists
   on disk and tab:so2sources is regenerated from it rather than typed.
4. sat_batch.py for TROPOMI 2020-01-07..2025-05-31 (EarthData token in hand); then Section 8.3 gets the satellite
   table with a test (TEMPO 2025-06.. vs TROPOMI pre-history, same grid), per v31 item 5.
5. Then the PurpleAir comb (derived_pa_qc_hourly_v2.csv, dbx_met) and the Google AQ sampling design.
