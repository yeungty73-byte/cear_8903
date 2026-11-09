## METHOD_NOTES add FR -- 2026-10-19 17:45 CDT (18:45 EDT) (CEAR v1.0.31)  [private]
### Palettes (the outstanding item)
hh_palette_vqa.py v0.1 is the measurable half of the VQA route: significance = chroma x coherence x rarity over CIELAB bins, forced picks
per named region, six colours with CIE76 >= 25 and a two-step lightness ladder, provenance per pick. Selftest: a 1.5 per cent pink patch
and a 1.7 per cent yellow stripe are chosen over the grey and navy halves of a synthetic frame; the forced region leads. The sandbox
cannot fetch images, so the screencap list (R1-R6, T1-T6) and the reasoned seed palettes sit in palettes\bureaucratic_compliance_palettes_add_v2.md,
marked provisional until TL's or Gemini's screencaps run through the script. Rule PV1: no seed hex enters hh_style.py; only sampled hexes do.
### The accidental art
met\ais_transit_*_frame_v1.tif rendered in log grey is the Savannah reach drawn by six years of hulls: the river channel to Garden City,
the Wilmington and Skidaway branches of the Intracoastal, the pilots' fan to the sea buoy. It is a candidate figure (fig:transit_frame)
once it passes hh_style.py's gate; as a figure it would be the first in the document whose data are the ships themselves.
### AIS clip 404 (v0.1.2, other session's patch)
The 2024 listing parsed 366 real names but the first GET 404'd, so either the href is not relative to <year>/ or the extension in the
listing differs from the one the regex kept. Diagnostic before any fix: the first three rows of met\ais_bulk_index_v1.csv and a HEAD on
that URL. No patch written blind.
### EPD ingest
Still unrun: the placeholder path was pasted literally. The two spreadsheets are in %CEAR_DBX%\open_data\ per TL; the run block resolves
them with a for /r loop so the path is never typed.
