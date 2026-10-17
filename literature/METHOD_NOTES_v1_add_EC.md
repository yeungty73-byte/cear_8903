
## METHOD_NOTES add EC -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Why METHOD_NOTES kept reappearing
Patches cd, ce, cf, cg each wrote new text, and three of them quoted notes letters in their own captions and panels after the last audit had run. A list of fixed edits (ce) cannot catch text written after it. hh_tex_hygiene.py replaces the list by a rule: any pointer that leaves the manuscript is rewritten, at run time, to the in-document place that states the same rule (the panel's Rule or Invite line, the caption's own Rule, or tab:programme). It runs as the last step before every compile.

### 2. Rule for future text (applies to both sessions)
No caption, panel line or table cell names a notes file, a notes letter, a register version, a script version or a commit hash. The justification is written where it is used; the notes keep the history.

### 3. Log warnings, causes as far as known without the TeX open
- Overfull hbox 6.58 pt, lines 2--12: the guide tabular; four p-columns of 0.94 linewidth plus six tabcolsep gaps exceed linewidth by about 6.6 pt. Widths now 0.05 + 0.29 + 0.265 + 0.315 = 0.92.
- Suppressing empty link, input line 925; tcolorbox upper part overfull, input line 1296; overfull vbox 3 pt at output: located by warn_context_v1.md before any change.

### 4. Dropbox plan scope
Plan v1 (7,853 files, 10.9 GB, 2,770 online-only) is too wide: the pattern matched 'port' and 'air' inside unrelated folder words. Next plan: --pattern "CS8903_CEAR|Meteorological physics" --local-only; the API route (mirror) for the online-only remainder of the CEAR folder only.
