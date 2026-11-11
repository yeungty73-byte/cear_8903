"""build_v10.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v10.tex from credibility_report_v9.tex:
M4 (both variance terms) reported; sensitivity and M2 table numbers aligned with the notebook; limit (iii) and the Q2 implication narrowed.
Writes nothing unless every anchor is found exactly once."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v9.tex"), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
if len(tex) < 54000 or tex.count("\\bibitem{") != 28 or "\\Mref" not in tex or "\\Mdef{M4}" in tex: stop("credibility_report_v9.tex is not the expected v9 source")
fig = "\\begin{figure*}[!t]\\centering\n\\includegraphics[width=.96\\textwidth]{fig_pit_test.pdf}"
pairs = [
(fig, "\\lead{Both terms at once.} Because the regression of \\secref{sec:data} found both variance terms, I also fitted a fourth model, \\Mdef{M4}, whose variance is $(1+\\delta)m+\\frac{m^2}{\\phi}$. Its posterior confirms the regression inside a full likelihood, since $\\delta=0.57$ $[0.33,0.85]$ and $\\frac{1}{\\phi}=0.020$ $[0.008,0.035]$ both exclude zero. Its test log score, $-330.6$, exceeds that of the quadratic law by 4.7 (standard error 3.1) and equals that of the linear law to within 0.2 (standard error 1.6); its coverage is 114 of 128 classes; and it passes the calibration test ($X^2=7.7$, $p=0.20$). The data therefore establish that both terms exist, and they show as well that, for the prediction of a single year, the linear term does nearly all of the work.\n\n" + fig),
("no class mean changes by more than 2.2\\% and the log score moves from $-335.3$ to $-335.5$.", "no class mean changes by more than 2.0\\% and the log score moves from $-335.3$ to $-335.2$."),
("the log score changes by $-0.37$, with a standard error of 0.58, and the coverage remains 112.", "the log score changes by $-0.32$, with a standard error of 0.57, and the coverage remains 112."),
("(.0356, .0484)", "(.0355, .0487)"), ("(1.12, 1.87)", "(1.13, 1.85)"), ("(15.9, 30.0)", "(15.7, 29.9)"),
("and the model that the evidence next recommends contains both terms.", "and a model that contains both terms (\\Mref{M4}) confirms each of them without predicting better than the linear law alone."),
("(iii) Each model has one dispersion parameter for all classes and one variance term, although the data ask for two.", "(iii) Each model applies one dispersion law to all classes, and whether the dispersion differs from class to class is untested.")]
for old, new in pairs:
    if tex.count(old) != 1: stop("anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v10.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v10.tex written (%d characters)" % len(tex))
