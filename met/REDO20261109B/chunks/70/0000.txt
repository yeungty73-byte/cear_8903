
## METHOD_NOTES add EM -- 2026-10-18 11:15 CDT (12:15 EDT) (CEAR v1.0.29)  [private]

### 1. One-class bootstrap fits (TL run, autopush 07178cc)
CLASS-ROBUST-BB pooled and at all three receptors. Heavy-only Pr(beta_H > 0) = 1.000 everywhere; heavy-only / joint median 0.78 pooled
(0.59 og, 0.70 hh, 0.87 wv); heavy-only pooled 2.40e14 [1.67e14, 3.14e14]. Light-only also positive (Pr >= 0.9998): cars share the weekly
cycle; the joint fit separates the classes in favour of trucks (Pr(beta_H > beta_L) >= 0.995). L1 for NO2: supported, class-robust.
TeX: patch_v7100cq (staircase line + Status restated). Guide: L1 standing updated.

### 2. Workflow (TL questions)
- After autopush, the document push is now one line: python hh_pushdoc.py -m "..." [run outputs]. It always includes the TeX, PDF,
  prelim_log and both notes files, then mirrors the same files to %CEAR_DBX%\repo_mirror\ (Dropbox desktop sync) if CEAR_DBX is set.
- The PDF was not built locally: the attached log is Overleaf's (TeX Live 2026 under /usr/local, output.pdf). hh_build.py compiles
  locally when pdflatex is on PATH (MiKTeX), writes prelim_log.txt itself and traces every warning to input line, page and nearest label
  (tex_staged/warn_trace_v1.md). Overleaf retires only after a local build passes once.
- Dropbox: this session has no Dropbox connector; hh_dropbox.py runs on TL's machine with dropbox_creds.txt. I read Dropbox content only
  after it is mirrored and pushed (dbx_index, dbx_mirror) or copied into the repo.
- conda: cear_shell.cmd (PATH activation, activate.d scripts run, no conda.exe); 'cear_shell.cmd diag' prints AutoRun values.

### 3. Directive audit
Kept 2, 3, 4 (selftests native for hh_pushdoc, hh_build, patch_v7100cq), 5, 6, 7, 9, 10, 11, 14, 16, 17, 18 (main at 07178cc; EA, EM free),
20, 21, 22, 23, 24. Partly 1. 8 none. 15 waits on a current log (hh_build will produce it locally).
