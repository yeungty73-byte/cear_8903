"""build_v24.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v24.tex from credibility_report_v23.tex. Text only.
(1) The deletion of Section 4.1 is argued from the form of the estimator and from its measured cost, not from precedent. (2) The 130 classes and 767 cells are tied to the pages where
Klugman and Scollnik state them. (3) Prior work is corrected: Klugman reported the gap between the posterior and the moment constant, and both he and Scollnik reported intervals."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v23.tex")
if not os.path.exists(src): stop("credibility_report_v23.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
rep(" Deletion serves here as it does for Cook, for whom examining ``the effects of deleting the observation seems a natural next step'' "
    "once a critical observation is detected \\cite[p.~15]{cook1977}, and as it does for Klugman, who on his pure-premium data removes four outlying classes ``to see what might happen'' \\cite[p.~141]{klugman1992}.",
    " The deletion measures and does not clean. Because $\\hat\\sigma^2$ is a sum of squared deviations, the weight of a cell in it grows with the square of its deviation and without bound, whereas the same cell enters a negative binomial "
    "likelihood through a log-density that is linear in a large count; the change under deletion \\cite[p.~15]{cook1977} is the size of that difference, a factor of 2.3 in $\\hat K$ against 3\\% in the \\Mref{M3} constant. "
    "The cost is the one Gisler and Reinhard describe, in which outliers ``cause a substantial reduction of the credibility weights'' so that risks without them are ``smoothed too much towards the overall mean'' \\cite[p.~119]{gr1993}: "
    "capping the one cell lowers the baseline's year-7 error from 15.55 to 13.71 (\\tabref{tab:trim}). To drop the cell from the hierarchies would require what Klugman asks of an outlier, ``a logical explanation'' \\cite[p.~137]{klugman1992}, "
    "and the source, which withholds state and years, offers none.")
rep("and so contribute nothing to any likelihood (\\tabref{tab:repl} reproduces Klugman's figures on the same 130),",
    "and so contribute nothing to any likelihood; Klugman likewise sums ``over the 130 (of 133) classes for which $P_i>0$'' and counts 767 observations \\cite[pp.~125--126]{klugman1992}, and Scollnik omits ``those cases with zero exposure'' \\cite[p.~142]{scollnik1996},")
rep("Each of those analyses judged prediction by a point error alone.",
    "Klugman had already found a posterior constant of 111.34 against the moment 313.55 and traced the gap to $\\tau^2$ \\cite[pp.~126--127]{klugman1992}; he counted the classes that normal 90\\% intervals cover, 124 of 128 \\cite[p.~129]{klugman1992}, "
    "and Scollnik tabulated predictive intervals for five classes \\cite[Table~7]{scollnik1996}. None of those analyses scored a predictive distribution or tested its calibration.")
rep("Ch.~8, pp.~116--129 and p.~141 (outliers removed as a check); Ch.~9, pp.~152--153; Appendix F (Data Set 2), p.~195 for class 125.",
    "Ch.~8, pp.~116--129 (Data Set 2: 130 classes, 767 observations, pp.~125--126; $\\hat\\delta=111.34$ against 313.55, pp.~126--127; coverage, p.~129) and p.~137 (outliers); Ch.~9, pp.~152--153; Appendix F (Data Set 2), p.~195 for class 125.")
for key in ("\\bibitem{gr1993}", "\\bibitem{cook1977}", "\\label{tab:trim}"):
    if tex.count(key) != 1: stop("%s not found exactly once" % key)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v24.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v24.tex written (%d characters)" % len(tex))
