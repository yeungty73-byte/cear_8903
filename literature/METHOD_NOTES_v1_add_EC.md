
## METHOD_NOTES add EC -- 2026-10-17 (CEAR v1.0.28)  [private]

### 1. Private speech, by pattern (patch_v7100ci)
Rule: no token in the TeX may point outside the manuscript. A notes pointer inside a derivation panel that carries a Rule, Invite or Oath line becomes 'the panel's Rule line'; anywhere else it becomes 'the decision rule of tab:programme'; 'assumption register' becomes tab:screen. patch_v7100ce worked by exact strings and so missed every variant; ci works by pattern and prints every hit.

### 2. Judgements
Every figure caption ends in a judgement: hypothesis, statistic, conclusion. ci writes them for fig:ladder, fig:map, fig:field and lists every other figure without one, with its caption, in tex_staged/judgement_todo_v1.md; the next patch authors those from the listed captions.

### 3. Log faults (compile before patch_v7100ch, so line numbers after the guide shift by the inlined block)
- Overfull hbox 6.6 pt, lines 2-12: the guide tabular (four p-columns summing to 0.94 linewidth plus column separation); widths now sum to 0.90.
- hyperref 'Suppressing empty link', old line 925: a link with empty text; ci fills \secref{x}{} and \hyperref[x]{} with the section number; the line itself is in warn_context_v1.md.
- tcolorbox upper part overfull, old line 1296: the enclosing box environment is made breakable.
- Underfull hbox (badness 10000) at old line 232 and Overfull vbox 3 pt at output: cosmetic; contexts written for the next pass.

### 4. Dropbox credentials
The cause of 'missing' was the labelled six-line layout, not a doubled extension (TL confirmed the file name). The assistant cannot use the credentials: its sandbox has no network and the file stays on TL's machine; files reach the assistant through bridge or mirror-plan and a push.
