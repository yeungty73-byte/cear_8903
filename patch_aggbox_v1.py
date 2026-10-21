# patch_aggbox_v1.py -- 2026-10-21 CEAR v1.0.33 (turn 21). The derivation box "Aggregation admissibility under the screens of \S5" (p.33): (a) two literal
# "\S5" become \secref{sec:st}{\S5 Space--Time Dependence} (title of the box and caption of tab:metricaudit) per the secref stylometry; (b) the Staircase line,
# one 900-character wall of numbers, is split into four \dl lines (Composition / Standardised contrast / Blocks / Westside), which also removes the 3.0 pt
# overfull upper part reported at input line 1316; (c) a Scale line carries the F10 decomposition of the 1002 FRM daily record (shares are base-independent;
# from scale_decomp_pm25_1002_west_stdout.txt, turn 19). Anchors are exact strings of the turn-20 TeX; the patch stops if any anchor is missing or doubled.
import sys, shutil
p = "hh_preliminary_analysis.tex"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
SEC = r"\secref{sec:st}{\S5 Space--Time Dependence}"
edits = [
 (r"\begin{derivation}{Aggregation admissibility under the screens of \S5}", r"\begin{derivation}{Aggregation admissibility under the screens of " + SEC + "}"),
 (r"Admissibility audit of the two series the screens of \S5 had not reached:", r"Admissibility audit of the two series the screens of " + SEC + " had not reached:"),
]
old_stair = r"\dl{\textsc{Staircase.} Repaired audit (calendar-day blocks, fit on the supplied $\log_{10}X$). Composition: $\chi^2(\text{decile}\times\text{month})=409$ (og), $310$ (hh), $569$ (wv), all $p<10^{-6}$; month standardisation moves a decile mean by up to $0.42$ (og), $0.54$ (hh), $0.36$ (wv)~$\mu$g\,m$^{-3}$, beyond the $0.15$ tolerance at every receptor. On the standardised hourly contrast with 3-day blocks, $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.14\,[-0.43,0.59]$ while $\beta_{\mathrm{wv}}$ stays at $0.51\,[0.20,0.82]$ (the $0.23$ quoted from a fit through nine standardised decile means in v7.100bq was the wrong estimand and is superseded). Blocks: at 3-day blocks $\Delta_{\mathrm{og}}=0.59\,[0.04,1.11]$, $\Delta_{\mathrm{wv}}=0.53\,[0.12,0.90]$, $\Delta_{\mathrm{hh}}=0.81\,[-0.09,1.55]$; $\beta_{\mathrm{wv}}=0.51\,[0.20,0.84]$, $\beta_{\mathrm{og}}=0.02\,[-0.25,0.33]$, $\beta_{\mathrm{hh}}=0.15\,[-0.64,0.87]$. Westside: see the caption of Fig.~\ref{fig:westside} and \repofile{met/hh_westside_year_flags_v1.csv}.}{\repofile{aggaudit_A_stdout_v2.txt}; \repofile{aggaudit_B_stdout_v3.txt}; \repofile{met/hh_westside_year_flags_v1.csv}}"
new_stair = "\n".join([
 r"\dl{\textsc{Staircase} 1, composition. Calendar-day blocks, fit on the supplied $\log_{10}X$: $\chi^2(\text{decile}\times\text{month})=409$ (og), $310$ (hh), $569$ (wv), all $p<10^{-6}$; month standardisation moves a decile mean by up to $0.42$ (og), $0.54$ (hh), $0.36$ (wv)~$\mu$g\,m$^{-3}$, beyond the $0.15$ tolerance at every receptor.}{\repofile{aggaudit_A_stdout_v2.txt}}",
 r"\dl{\textsc{Staircase} 2, standardised contrast. On the standardised hourly contrast with 3-day blocks $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.14\,[-0.43,0.59]$ while $\beta_{\mathrm{wv}}$ stays at $0.51\,[0.20,0.82]$; the $0.23$ of v7.100bq, a fit through nine standardised decile means, was the wrong estimand and is superseded.}{\repofile{aggaudit_B_stdout_v3.txt}}",
 r"\dl{\textsc{Staircase} 3, blocks. At 3-day blocks $\Delta_{\mathrm{og}}=0.59\,[0.04,1.11]$, $\Delta_{\mathrm{wv}}=0.53\,[0.12,0.90]$, $\Delta_{\mathrm{hh}}=0.81\,[-0.09,1.55]$; $\beta_{\mathrm{wv}}=0.51\,[0.20,0.84]$, $\beta_{\mathrm{og}}=0.02\,[-0.25,0.33]$, $\beta_{\mathrm{hh}}=0.15\,[-0.64,0.87]$.}{\repofile{aggaudit_B_stdout_v3.txt}}",
 r"\dl{\textsc{Staircase} 4, scale (rule F10). The 1002 FRM daily record, 2017-11 to 2026-06, on the log scale: variance shares year $0.035$, month-in-year $0.122$, week-in-month $0.264$, day-in-week $0.579$; the annual marks of Fig.~\ref{fig:westside} hold $3.5\,\%$ of the variance, so a cross-year statement is the year effect of the daily model with two harmonics against the first full year, never a difference of annual means; year flags in \repofile{met/hh_westside_year_flags_v1.csv}.}{\repofile{scale_decomp_pm25_1002_west_stdout.txt}; \repofile{met/scale_decomp_pm25_1002_west.csv}}",
])
edits.append((old_stair, new_stair))
for a, b in edits:
    n = s.count(a)
    if n != 1: sys.exit(f"anchor count {n} (need 1): {a[:90]}")
    s = s.replace(a, b, 1)
shutil.copy(p, p + ".bak_aggbox"); open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched: 2 secref links, Staircase split into 4 lines, F10 scale line added; backup", p + ".bak_aggbox")
