
## METHOD_NOTES add DL (2026-10-16, CEAR v1.0.27) — westside figure v0.5 marks; Overleaf messages cleared; reading blocked by encoding

### 1. Q7 answered by the figure (hh_figures_v3.py v0.5, patch_figures3_v05.py)
Three marks, one per tier of met/hh_westside_year_flags_v1.csv: solid = four quarters at schedule; half-tone = one quarter under 75 % of an assumed 1-in-3 (23 of 30) or daily (68 of 91) schedule; hollow = hard flag (two quarters or fewer, method splice, year in progress, or |balanced − plain| > 0.5). No year is dropped: the line through all years stays, so the drawn history is unchanged and the reader sees which points carry less weight. Native QA (hh_figures_v3.qa: out-of-figure, overlap, legend over axes) passes. The assumed schedules are an assumption, stated as such; the AQS monitor file (met/aqs_monitors_chatham_v1.csv) can confirm them next turn.

### 2. Overleaf (prelim_log lines 9 and 11)
- Overfull hbox 56.2 pt at TeX lines 1247–1258 = tab:aggaudit. Cause: my v7.100bq R3 cells "fails ($\chi^2$ 310–569)" and "checked, 1999–2026" sit in `c` columns, which cannot break. Fix: one word each; the detail moves to the remedy column.
- Overfull vbox 59.7 pt in \output. Cause (inferred, not located by line): the Staircase line of the aggregation-admissibility panel grew to about ten typeset lines and a tcolorbox cannot split across pages. Fix: the westside sentence leaves the panel for the fig:westside caption and the flags table. If the vbox message survives, run `python hh_tex_logpages.py prelim_log.txt hh_preliminary_analysis.aux` and paste its output.

### 3. Reading
text_lit/repo/2006 Approximating dispersion from a finite line source.txt and the excerpt cut from it are both returned as binary by the connector (non-UTF-8 bytes from the PDF text layer). The run block writes an ASCII-only copy (non-printable and non-ASCII bytes replaced by spaces) so the Calder/Esplin/Luhar passages can be read next turn and READING_NOTES DE written from the text, not from memory. hh_reading_graph.py was not run this turn; both omissions are recorded against directive 1.

### 4. State of the neutral-slice question after v7.100br
og: neither (indicator withdrawn). wv: dose-shaped on standardised hourly contrast, read with tab:coincidetest as shared rhythm. hh: neither. Next analytic step on this thread is the Calder-weighted dose X̃ (DD), which needs the reading first.
