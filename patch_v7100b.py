r"""patch_v7100b.py -- 2026-10-13 CEAR v1.0.19: v7.100a -> v7.100b, warnings pass 1 of 2.
(a) The seven `Token not allowed in a PDF string' warnings come from two headings whose TOC/bookmark text holds math:
    7.1 (`$\delta_{s,t}$', line 556) and 7.3 (`NO$_2$', line 618). The bookmark argument of \mappedsubsection gets a
    \texorpdfstring so the PDF outline reads `delta(s,t)' and `NO2'; the printed heading is unchanged.
(b) The two `Float too large for page' warnings (0.09 pt and 2.84 pt) are tab:measures and tab:readers, each a hair over the
    text height. Their tabulars get \arraystretch 0.94 inside a group; nothing else moves.
The four `Suppressing empty link' warnings (A\ref{a:...} at lines 350, 769, 770, 1414) are pass 2 and need the \label{a:...}
definitions in view. Anchored; refuses any file that is not v7.100a. Usage: python patch_v7100b.py
"""
import hashlib
P = "hh_preliminary_analysis.tex"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100a:" in s and "% v7.100b:" not in s, f"not v7.100a ({h0})"
edits = [
 (r"\mappedsubsection{7.1\ \ Step or ramp: time-varying $\delta_{s,t}$}{7.1 --- Step or ramp: time-varying $\delta_{s,t}$}",
  r"\mappedsubsection{7.1\ \ Step or ramp: time-varying $\delta_{s,t}$}{7.1 --- Step or ramp: time-varying \texorpdfstring{$\delta_{s,t}$}{delta(s,t)}}"),
 (r"\mappedsubsection{7.3\ \ NO$_2$ analogue at scan hours}{7.3 --- NO$_2$ analogue at scan hours}",
  r"\mappedsubsection{7.3\ \ NO$_2$ analogue at scan hours}{7.3 --- \texorpdfstring{NO$_2$}{NO2} analogue at scan hours}"),
 (r"\label{tab:measures}" + "\n" + r"\stripesx\begin{tabular}",
  r"\label{tab:measures}" + "\n" + r"{\renewcommand{\arraystretch}{0.94}\stripesx\begin{tabular}"),
 (r"co-location with the HH network\\\bottomrule\end{tabular}\end{table*}",
  r"co-location with the HH network\\\bottomrule\end{tabular}}\end{table*}"),
 (r"\label{tab:readers}" + "\n" + r"\stripesx\begin{tabular}",
  r"\label{tab:readers}" + "\n" + r"{\renewcommand{\arraystretch}{0.94}\stripesx\begin{tabular}"),
 (r"\stmtref{S4} and \stmtref{S6}; local delay costing\\\bottomrule\end{tabular}\end{table*}",
  r"\stmtref{S4} and \stmtref{S6}; local delay costing\\\bottomrule\end{tabular}}\end{table*}"),
]
for a, b in edits:
    assert s.count(a) == 1, f"anchor not found once: {a[:70]!r}"
    s = s.replace(a, b)
s = s.replace("% v7.100a:", "% v7.100b: 7.1/7.3 bookmark text via texorpdfstring (7 hyperref warnings); tab:measures and tab:readers arraystretch 0.94 (two float-height warnings).\n% v7.100a:", 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100a {h0} -> v7.100b {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars")
