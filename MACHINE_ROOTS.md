# MACHINE_ROOTS.md -- where things live on TL's machine (CEAR v1.0.20, 2026-10-13)
Read this before guessing a path. Amend by appending rows; do not rewrite rows that scripts already encode.

| key        | path                                                                                   | evidence / note |
|------------|----------------------------------------------------------------------------------------|-----------------|
| anaconda   | C:\ProgramData\anaconda3                                                               | TL, 2026-10-13 |
| env geo    | C:\Users\TimothyLeung\.conda\envs\geo  (Python 3.12)                                   | traceback path 2026-10-13; requirements.txt on main |
| activate   | `call C:\ProgramData\anaconda3\Scripts\activate.bat geo`  (or `conda activate geo`)     | the miniconda3 path used in earlier blocks does not exist |
| repo       | C:\Users\TimothyLeung\cear_8903_repo                                                   | == github.com/yeungty73-byte/cear_8903 main; the C:\ data dump, mostly in sync with main |
| dbx_met    | C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics           | 61 PDFs, 547 MB (inventory_3roots_summary); Dropbox hoarding root, curated |
| dbx_cear   | C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\science\8903\CEAR  (UNVERIFIED)  | hh_pdf2txt.py ROOTS; hh_inventory3 printed MISSING -- TL to paste `dir` of the parent |
| books      | (UNRECORDED -- TL names a separate local books root; path not yet pasted)              | repo\books\ holds byte-identical copies of 20 dbx_met PDFs |
| text_lit   | <repo>\text_lit\<root>\<relpath>.txt                                                   | hh_pdf2txt.py output; `=== p.N ===` page markers; .partK.txt at 90k chars |
| inventory  | <repo>\inventory\                                                                      | *_3roots*.csv, json_profile, bigcsv_profile, tex_refaudit, corpus_terms*, corpus_docs |
| Downloads  | %USERPROFILE%\Downloads                                                                | where chat deliverables land before `copy /Y` into the repo |

Console: cmd.exe is cp1252; any script that prints filenames must `sys.stdout.reconfigure(encoding="utf-8")` (hh_corpus_terms v0.1.2 does).
Connector ceiling: ~90-100k chars per file read from main; long summaries are written as .partK files at <= 88k.
Fixtures: never written under a repository filename (t_stub_*.tex, t_stub_*.csv only) -- 2026-10-13 rule.
Version check before running a delivered script: `findstr /C:"v0.1.2" hh_corpus_terms.py` must print the header line.
