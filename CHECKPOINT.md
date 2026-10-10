# CHECKPOINT.md — CEAR chat scaffold (write-before-wipe)
Updated 2026-10-10 16:5x CDT, chat v1.0.12. Read this first in a new chat; it is the state, not the history.

## TeX lineage (authoritative)
- v7.67 = clean base (every number traces to a pushed met/*.csv). File size 244,043 B.
- v7.70 WITHDRAWN (unverified artefact). The parallel "v7.71" (v7.64 + real-data pass, no v7.65-v7.67) is superseded.
- v7.72 = v7.67 + build_v772.py/build_v772_edits.json (asserted, byte-reproducible), 256,690 B, stamp aefc9e2.
  Adds FRA (734163M, 632473Y), Geocoding inversion, GAQ rem under A3 (model-model half + identity counts), network MDM panel
  (power statement, Queen-Albers multiprocess), tab:localstatus2 +6 rows, tab:pending FRA filled + street list, 5 bibitems.
- NOT yet in any TeX: model-sensor half of the GAQ check (b69f85f) -- re-run hh_gaq_check.py on hh_hourly_v2.csv before citing.

## Today's commits (10-10), in order
d8bd114 regime test · 94d66ff carrier structure · 00c0e8c SODA hoarder · f94d87b FRA 734163M · fcc03d4 crossing exposure ·
b69f85f gaq_check (model-sensor numbers unverified by this chat) · ef0fdc5 road-name audit + GAQ resolution · eb3423f network MDM ·
7019449 multiprocess MDM + PAPER_PLAN_v1 · aefc9e2 hh_tada_extract_summary.py v0.2 (forensics) · [this] v7.72 TeX + build.

## Open items, ranked
1. TL: run `python hh_tada_extract_summary.py` locally; commit the two met/tada_extract_*.csv. met/palette_contrast_matrix.csv unlocated.
2. TL: fill the four real coordinates in route_specs_v2.json (filled-3.json holds dummies 32.1/-81.14); then --test, then 96 calls; then Geocoding on v2.
3. hh_airquality_pull.py every <= 25 days (30-day history horizon; no pre-opening Google field exists).
4. Next analyses (data in hand): hh_gaq_melding.py (Fuentes-Raftery, GAQ x receptors x Tybee); hh_gaq_check.py re-run; SGDLM over receptors (Gruber-West) when hh_hourly_v2.csv attached.
5. v8.0 restructure per PAPER_PLAN_v1.md once v7.72 compiles clean (word-box scan on the MDM panel and the new rem).

## Rules that bit us
Nothing survives a sandbox wipe unless pushed or attached. Scripts and tables go in the same commit. No TeX number without a met/ row.
