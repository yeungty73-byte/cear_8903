"""build_v27.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v27.tex from credibility_report_v26.tex (either of the two v26 builds). Text only.
Every use of Czado, Gneiting and Held (2009) is set against the printed article: the sentence on the number of bins is quoted as printed (p. 1255), and three of the report's own
choices are tied to what the article says (formal tests of the histogram, intervals for counts, the ranked probability score)."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v26.tex")
if not os.path.exists(src): stop("credibility_report_v26.tex not found (run_v26.cmd must finish first)")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
OLD_A = 'for the Pearson statistic $X^2=\\sum_b\\frac{(O_b-E_b)^2}{E_b}=\\frac{N}{10}\\sum_b(h_b-1)^2$, in which $N=128$ is the number of test classes (\\secref{sec:data}), the ten bars are those of \\figref{fig:pit}, each expecting $E_b=\\frac{N}{10}=12.8$ classes, and $O_b=E_bh_b$ is the number that bar $b$ holds at height $h_b$.'
OLD_B = "for the Pearson statistic $X^2=\\sum_b\\frac{(O_b-E_b)^2}{E_b}=\\frac{N}{J}\\sum_b(h_b-1)^2$, in which $N=128$ is the number of test classes (\\secref{sec:data}); $J=10$ is the number of equally spaced bars, Czado, Gneiting and Held finding that ``typically, $J=10$ or $J=20$ are good choices'' \\cite[\\S2.1]{czado2009}, of which ten leaves each bar $E_b=\\frac{N}{J}=12.8$ classes and twenty only 6.4; and $O_b=E_bh_b$ is the number that bar $b$ of \\figref{fig:pit} holds at height $h_b$."
NEW = ("for the Pearson statistic $X^2=\\sum_b\\frac{(O_b-E_b)^2}{E_b}=\\frac{N}{J}\\sum_b(h_b-1)^2$, in which $N=128$ is the number of test classes (\\secref{sec:data}); $J=10$ is the number of equally spaced bars, "
       "for which ``principled guidelines \\ldots\\ remain to be developed'' although ``$J=10$ or $J=20$ are typical choices'' \\cite[p.~1255]{czado2009}, and of which ten leaves each bar $E_b=\\frac{N}{J}=12.8$ classes where twenty would leave 6.4; "
       "and $O_b=E_bh_b$ is the number that bar $b$ of \\figref{fig:pit} holds at height $h_b$.")
if tex.count(OLD_A) + tex.count(OLD_B) != 1: stop("the X2 sentence of v26 was not found in either of its two forms")
tex = tex.replace(OLD_A, NEW).replace(OLD_B, NEW)
rep("and because counts are discrete that range lies above the nominal 115.2", "and because counts are discrete, whence the ``ambiguities in specifying prediction intervals'' \\cite[\\S2.3]{czado2009}, that range lies above the nominal 115.2")
rep("which is what one expects of models that share a centre and differ only in spread.",
    "which is what one expects of models that share a centre and differ only in spread, and of a score under which ``a single high count case can dominate and obscure differences in the mean score'' \\cite[p.~1257]{czado2009}.")
rep("not to be the true law.", "not to be the true law; formal tests of such a histogram, its authors warn, ``require care in interpretation'' \\cite[p.~1255]{czado2009}.")
rep("\\S2.1 (non-randomised PIT).", "\\S2.1, p.~1255 (non-randomised PIT; number of bins; formal tests); \\S2.3 (intervals for counts); \\S3.2, p.~1257 (ranked probability score).")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v27.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v27.tex written (%d characters)" % len(tex))
