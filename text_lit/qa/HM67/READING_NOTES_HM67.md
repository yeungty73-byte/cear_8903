
## HM67 four-source native PDF intake

Processed the supplied Keber2008(148pages),Batterman/Cook/Justin2015(32pages),Mujahid et al.2022(1page),and Noelke et al.2022(23pages) PDFs. All204 pages extracted and rendered. Actual source hashes and page-level diagnostics are in text_lit/qa/HM67/manifest.json and page_quality.csv. Keber reading view suppresses duplicate GlyphLessFont OCR on125pages;all raw extraction retained. Noelke has202 unmapped math-font glyphs;Batterman displayed equations need source-PDF consultation. Full-document VQA and table-to-data transcription are NOT certified. No fresh OCR engine was run.

Native graph/radius runtime functions were recovered from source blobs3abbb86e5686f40af465ea46779cd5137f4479bd and d790e30c1a22968a7d16c5792cfdd4dc1df0ba00. Notebook adapters omit help/docstrings,selftests and CLI entrypoints,not the analysis functions. Keber85nodes/1177edges;Batterman84/1090;Mujahid42/81;Noelke68/927. All3275 positive-PMI edges exported. Whole-text graph computation is not a claim of exhaustive human reading. Selected methods passages read beyond abstract where needed.
