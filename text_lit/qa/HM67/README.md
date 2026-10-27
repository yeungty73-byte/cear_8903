# HM67 four-source text intake

These texts and graph products were generated natively from the four supplied PDFs,not downloaded as already-prepared TXT and not produced by the installer.

- extracts/HM67/*_raw.txt:all extracted text with every PDF page marker.
- extracts/HM67/*.txt:retrieval copies;Keber duplicate-layer suppression and one Mujahid encoding repair documented.
- graph/*__HM67_*:full-text graph and radius products;all positive edges exported.
- qa/HM67/:hashes,rendering/page diagnostics,corrections,notes and actual runtime adapters.

Not a blanket OCR/VQA certificate. No fresh OCR engine ran. Raster content,displayed equations and table symbols are not all represented reliably as text. The PDF remains authoritative for those objects. In particular,Noelke's202 replacement glyphs and Batterman's image equations require source review before numerical use. Map/photo content is not reproduced as structured GIS data. Rendering all204 pages is recorded separately from exhaustive visual or scientific validation.

Install the already-built packet into the canonical repository,then run run_HM67.cmd. The local step verifies checksums,appends notes,and commits/pushes only this packet. It does not rerun the extraction or graph computation. Raw source PDFs are not silently copied to literature or Dropbox.
