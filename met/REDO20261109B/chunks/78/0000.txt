## METHOD_NOTES add EU -- 2026-10-18 16:05 CDT (17:05 EDT) (CEAR v1.0.30, second session)  [private]
### TL run 15:46 CDT (commit b58bbb3): what came back
patch_v7100cu applied (4 references sec:grade -> dr:grade, changelog) although its selftest failed: the fixture assertion tested
'sec:grade' against a text that now holds the changelog line, which quotes the token; the assertion should test the \\S\\ref form (one-line
repair, low priority since the patch has run). Build after cu: 2 lines, down from 7. M5b: 1002 flagged 2024-11 to 2025-02 (share
0.315-0.871; the run began 2024-09) and 0021 2021-02 (share 0.344). The 1002 offset episode is now on record; fig:so2cp and tab:so2nwr must
exclude or mark 2024-09 to 2025-02 (next patch, after their captions are dumped). M7: the findstr line matched only the header; the value
is in met/hh_aggaudit_tada_M7_v2.csv.
### Directive 15, the two remaining lines (log text from tex_staged/warn_lines_v2.txt)
L855 'Package microtype Warning: Unable to apply patch footnote on input line 206': the preamble has no footnote macro for microtype to
patch; cosmetic; justified in the v7.100cv changelog. L1092 'Overfull \\vbox (3.0047pt too high) has occurred while \\output is active',
p. 53: a table* page over by 3 pt, under one line of leading; justified likewise; the fix, if wanted later, is the float order of S8.
The p. 57 warning of the previous build was 'There were undefined references' and is gone with cu.
### Machine prose in dr:grade (TL 15:48: 'stated once')
The goal line 'State once the rule ... give the same word the same meaning' and 'in plain terms' in the Status line are rebuilt by
patch_v7100cv (E1, E2). Patterns to add to met/tex_banlist_v1.csv next turn, once its column form is checked: 'state(d) once',
'once and for all', 'in plain terms', 'the same word the same meaning', 'whatever its ... says'.
### tab:metricaudit restated on the file of record (patch_v7100cv E3)
18 stations; cool - warm negative at 17 of 18 (8 contradicted, 10 unresolved); 38 of 153 pairs; 23 of 51 site-years; share falling also
at 051-9216, 051-9828, 179-0018. The panel Staircase line follows. The SO2 numbers are unchanged.
### Not done this turn
No reading-graph run (directive 1 not kept); no new figure. Next: caption pass from tex_staged/captions_worst10_v1.md, fig:ladder first;
SO2 figures marked for the 1002 offset; Das Gupta two-factor run once a heavy-traffic tercile per tract exists.
