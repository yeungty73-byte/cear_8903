
## METHOD_NOTES add EB -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Dropbox: index before mirror (rule fixed before any further mirroring)
- (I1) No mirror runs without an index of the root: hh_dropbox.py index reads directory metadata only; no file is opened, so the desktop client downloads nothing.
- (I2) Only the plan is mirrored: text-bearing extensions, size <= 60 MB, path matching the project pattern; plan_v1.tsv states count, MB and the online-only count before any byte moves.
- (I3) Online-only files are held back unless --hydrate is given explicitly for a reviewed sub-plan.
- (I4) The full index (_full_v1.tsv.gz) stays local; only by_folder_v1.csv, by_ext_v1.csv and plan_v1.tsv are staged.
- Cause of the 'Python is downloading from Dropbox' prompt: mirror-local (v0.2) opened every matching file under a 3 TB root, and opening an online-only file recalls it.

### 2. Credentials
dropbox_creds.txt may hold bare or labelled lines; Notepad's dropbox_creds.txt.txt is found and reported. The generated sl. token expires within hours; `auth` writes a long-lived refresh token as line 3 (three bare lines) and the labelled form is then no longer needed.

### 3. Guide inlined
patch_v7100ch replaces \input{sec_guide_v2} by the guide body between two comment markers and deletes sec_guide_v2.tex; hh_guide_build.py stays the generator, the patch the inliner.

### 4. Reading this turn
No reading-graph run: the turn was spent on the two faults above. Next run order: index -> plan -> mirror-plan of the CEAR literature folder and the Meteorological physics folder only.
