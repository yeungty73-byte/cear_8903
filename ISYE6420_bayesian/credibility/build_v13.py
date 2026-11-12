"""build_v13.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v13.tex from credibility_report_v12.tex:
the uncaptioned table of the paragraph "Four extensions of M3" becomes a numbered, captioned table (tab:ext) that the text cites. Writes nothing unless every anchor is found exactly once."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v12.tex"), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
if "\\label{tab:ext}" in tex or tex.count("\\label{fig:pit}") != 1 or tex.count("\\label{sec:eval}") != 1: stop("credibility_report_v12.tex is not the expected v12 source")
pairs = [('half-normal$(0.5)$.\n\\begin{center}\\footnotesize\\stripes\\begin{tabular}{@{}lccccc@{}}\\toprule', 'half-normal$(0.5)$; \\tabref{tab:ext} reports each fit.\n\\begin{table}[H]\\centering\\footnotesize\n\\caption{Four extensions of \\Mref{M3}, each added singly. The margin is the 99.5th percentile of the portfolio total less its mean; the tail probability is that of a total at least as large as the 2{,}139 observed; and the calibration $p$ is that of the test of \\figref{fig:pit}. \\takeaway{No extension moves the class-level log score by two standard errors, whereas the year effect widens the margin by half and contamination, by its scale, renders the margin unusable.} \\figback{sec:eval}{\\S6}}\\label{tab:ext}\n\\stripes\\begin{tabular}{@{}lccccc@{}}\\toprule'), ('\\end{tabular}\\end{center}\n\\noindent Margin is the 99.5th percentile of the portfolio total minus its mean, the tail probability is that of a total at least as large as the 2{,}139 observed, and the calibration $p$ is that of the test of \\figref{fig:pit}. (a) The spread', '\\end{tabular}\\end{table}\n\\noindent (a) The spread')]
for old, new in pairs:
    if tex.count(old) != 1: stop("anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v13.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v13.tex written (%d characters)" % len(tex))
