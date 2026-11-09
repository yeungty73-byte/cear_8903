## CO. CloudConvert cannot OCR on this account; local OCR instead; network shift v0.1.5 read -- CEAR v1.0.24, 2026-10-15, Fable
The probe (the parallel session's build of hh_cloudconvert_ocr.py) reports credits 10 and, for pdf -> pdf, the single engine qpdf: no OCR engine
on this account, and ten credits are about ten conversion-minutes in any case, less than one scanned book. OCR therefore runs locally and free:
a separate conda environment (not geo, which TL asked never to touch again) with tesseract and ghostscript from conda-forge and ocrmypdf from
pip; `ocrmypdf --skip-text --optimize 3 --deskew` adds a text layer only to pages that lack one and compresses the images, so the shelf's old
scans (Liss & Slinn 1983 first; Gelb 1974 already has a layer but a poor one, `--force-ocr` for it) come out as <name>_ocr.pdf and go through
hh_pdf2txt.py into text_lit as every other book did. The CloudConvert key stays for format conversions that need it (the audio-textbook shelf's
non-PDF files), where qpdf-class engines suffice.
Network shift v0.1.5 (stationary bootstrap, p = 1/3): pre26 mu = +0.023 [-0.010, 0.052], tau = 0.030 [0.002, 0.073] -- tau doubles against the
AR(1) run (0.014) because the honest se is wider at the stations with two-week dependence, and it stays an order of magnitude below ctrl25's
0.134 [0.084, 0.230] and summer24's 0.145; mu is within 0.03 of zero on every baseline. The BR/BS/BT reading stands with the corrected se, and the
8.2 dlw's method clause ("sampling variance by the stationary bootstrap of Politis and Romano, mean block three weeks") is owed once the
parallel session's ax edit of that dlw is read, so the clause is written once.
