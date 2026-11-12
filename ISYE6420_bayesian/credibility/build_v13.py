"""build_v13.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v13.tex from credibility_report_v12.tex:
the table of the four extensions of M3 gets a number, a caption and a label, and the text now cites it. Writes nothing unless every anchor is found exactly once."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v12.tex"), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
if "\\label{tab:ext}" in tex or "(d) dispersion &" not in tex: stop("credibility_report_v12.tex is not the expected v12 source")
pairs = [
("adding to \\Mref{M3}, one at a time, (a) a common factor", "adding to \\Mref{M3}, one at a time (\\tabref{tab:ext}), (a) a common factor"),
("\\begin{center}\\footnotesize\\stripes\\begin{tabular}{@{}lccccc@{}}\\toprule",
 "\\begin{center}\\captionof{table}{Four extensions of \\Mref{M3}, each added singly. Margin: 99.5th percentile of the portfolio total minus its mean. Tail pr.: probability of a total of at least the 2{,}139 observed. Calib.~$p$: the test of \\figref{fig:pit}.}\\label{tab:ext}\\footnotesize\\stripes\\begin{tabular}{@{}lccccc@{}}\\toprule"),
("\\noindent Margin is the 99.5th percentile of the portfolio total minus its mean, the tail probability is that of a total at least as large as the 2{,}139 observed, and the calibration $p$ is that of the test of \\figref{fig:pit}. (a) The spread", "\\noindent (a) The spread"),
]
for old, new in pairs:
    if tex.count(old) != 1: stop("anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v13.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v13.tex written (%d characters)" % len(tex))
