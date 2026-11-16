"""build_v23.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v23.tex from credibility_report_v22.tex. Text only.
Adds the warrant for case deletion as a diagnostic (Cook 1977, p. 15; Klugman 1992, p. 141) and records that the influential cell was checked against the printed appendix (Klugman 1992, p. 195)."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v22.tex")
if not os.path.exists(src): stop("credibility_report_v22.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
if "cook1977" in tex: stop("cook1977 is already cited")
rep("are diagnostics of the moment estimator alone, and every hierarchy is fitted to all 767 cells.",
    "are diagnostics of the moment estimator alone, and every hierarchy is fitted to all 767 cells. Deletion serves here as it does for Cook, for whom examining ``the effects of deleting the observation seems a natural next step'' "
    "once a critical observation is detected \\cite[p.~15]{cook1977}, and as it does for Klugman, who on his pure-premium data removes four outlying classes ``to see what might happen'' \\cite[p.~141]{klugman1992}.")
rep("\\Ldef{ii} The data were transcribed from print.",
    "\\Ldef{ii} The data were transcribed from print, although the influential cell is no artefact of transcription: the appendix gives class 125 a payroll of 1.666 and 11 claims in year 6 \\cite[p.~195]{klugman1992}.")
rep("Ch.~8, pp.~116--129; Ch.~9, pp.~152--153; Appendix F (Data Set 2).", "Ch.~8, pp.~116--129 and p.~141 (outliers removed as a check); Ch.~9, pp.~152--153; Appendix F (Data Set 2), p.~195 for class 125.")
rep("\\bibitem{czado2009}", "\\bibitem{cook1977} R. D. Cook, ``Detection of influential observation in linear regression,'' \\emph{Technometrics}, 19(1), 15--18, 1977.\n\\bibitem{czado2009}")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v23.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v23.tex written (%d characters)" % len(tex))
