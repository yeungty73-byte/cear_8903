# MACHINE_ROOTS.md -- the three working roots, from the inventory of 2026-10-13 22:0x CDT (hh_inventory3.py v0.2.2, 9,246 rows)

| tag | path | holds | inventory |
|---|---|---|---|
| repo | `C:\Users\TimothyLeung\cear_8903_repo` | the tracked tree on github.com/yeungty73-byte/cear_8903 (696 CSV 1.38 GB, 729 JSON 1.2 GB, 106 PDF, 147 .py, 1,341 .txt); the scraper's `raw\<cosit>.xls` tree is git-ignored | inventory_3roots.csv |
| dbx_cear | `C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR` | `drakewell\` -- 27 Oakley daily per-direction CSVs (file name `000000<cosit>-<county>-<site>.csv`; 5 are <3 KB stubs: 510132, 510137, 510368, 510369, 510383); `dataRequestsEML\` -- 5 .eml; `literature\`; `OpenCourseWare_MIT\` and three code dumps (`OpenShiftProject-main`, `sensorreadingwebbackend-main`, `sensorreadingwebfrontend-main`) that account for the 1,374 .js, 932 .html, 1,079 .json; the prelim PDF/TeX and 17 figure PDFs | inventory_3roots.csv (first time 2026-10-13) |
| dbx_met | `C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics` | 61 textbook PDFs, 547 MB; the text layers live in repo `text_lit\dbx_met\` | inventory_3roots.csv |

Environment: Anaconda base `C:\ProgramData\anaconda3`; active env `geo` at `C:\Users\TimothyLeung\.conda\envs\geo` (Python 3.12; pandas 3.x -- the 4.0 deprecation warnings are from this build).
Retired paths (do not encode): `...\science\8903\CEAR` (absent as of 2026-10-13 22:0x), `...\COMP\...\cear_8903` (never existed).
Drakewell glob of record: `"<dbx_cear>\drakewell\0000*.csv"`; scripts that read it take the folder as argv[1].
Next inventory build: add `OpenCourseWare_MIT`, `OpenShiftProject-main`, `sensorreadingweb*` to SKIPDIR (they are 3 GB of someone else's code and dominate the JSON profile).
