"""build_v8.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v8.tex from credibility_report_v7.tex:
exact Monte Carlo calibration test (text, caption, limit vi) and the Descent sentence. Writes nothing unless every anchor is found."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
tex = io.open(os.path.join(d, "credibility_report_v7.tex"), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
if len(tex) < 52000 or tex.count("\\bibitem{") != 28: stop("credibility_report_v7.tex is not the expected v7 source (%d characters, %d references)" % (len(tex), tex.count("\\bibitem{")))
def between(txt, a, b, new, keep_a=True):
    if txt.count(a) != 1: stop("start marker found %d times: %r" % (txt.count(a), a[:50]))
    i = txt.index(a); j = txt.find(b, i + len(a))
    if j == -1: stop("end marker not found after %r" % a[:50])
    return txt[:i] + (a if keep_a else "") + new + txt[j:]
tex = between(tex, "\\lead{A test of calibration.}", "\\lead{Where M2 and M3 differ.}",
 " If a forecast is calibrated, its probability integral transform is uniform, and each of the ten bars of its histogram has expected height 1. The sampling distribution of the bars is not multinomial, however, because the non-randomised transform spreads a single observation over several bars and because the classes share the posterior draw of the hyperparameters; a chi-square reference on nine degrees of freedom would therefore be too lenient. I obtain the exact reference instead by drawing 2{,}000 year-7 data sets from each forecast itself and recomputing the histogram on every draw, which gives the posterior predictive $p$-value of Gelman, Meng and Stern \\cite[eq.~(5), p.~738]{gms1996} for the statistic $X^2=\\frac{N}{10}\\sum_b(h_b-1)^2$, where $h_b$ is the height of bar $b$ and $N=128$. Under that reference the mean of $X^2$ is about 5, and not 9. The baseline is rejected ($X^2=23.6$, $p<0.001$), and so is M1 ($17.3$, $p=0.001$), in each case with the final bar outside the simultaneous band of \\figref{fig:pit}; M2 and M3 are not rejected ($6.0$, $p=0.36$; $7.7$, $p=0.20$), and none of their bars leaves that band.\n\n")
tex = between(tex, "\\includegraphics[width=.96\\textwidth]{fig_pit_test.pdf}\n", "\\label{fig:pit}",
 "\\caption{\\textbf{Object.} Non-randomised probability integral transform histograms for year 7 \\cite{czado2009}, one panel for each of the baseline, M1, M2 and M3. \\textbf{Comparison.} Behind each bar, the dark band is the pointwise 95\\% acceptance region and the pale band is the simultaneous 95\\% region for all ten bars; both come from 2{,}000 year-7 data sets drawn from the forecast under test, so that each panel is judged against its own null distribution. A hatched bar lies outside the pale band. \\textbf{Rule.} Calibration is rejected when a bar leaves the pale band, or when the printed $p$, which is the share of simulated data sets whose $X^2$ is at least the observed one, falls below 0.05. \\takeaway{The first and final bars of the baseline (1.53 and 2.02) and the final bar of M1 (1.98) leave the pale band, and both forecasts are rejected at $p\\le0.001$; every bar of M2 and M3 stays inside it ($p=0.36$ and $0.20$), so that the dispersion parameter converts a rejected forecast into an accepted one.} \\figback{sec:eval}{\\S6}}")
pairs = [
("two quantities fall, the Monte Carlo error with the effective number of draws $m_{\\text{eff}}$ and the shrinkage with exposure:",
 "two quantities fall, for the Monte Carlo error decreases as the effective number of draws $m_{\\text{eff}}$ grows, and the shrinkage decreases as the exposure grows:"),
("(vi) The calibration tests of \\figref{fig:pit} are approximate.",
 "(vi) The calibration test of \\figref{fig:pit} is exact up to the Monte Carlo error of 2{,}000 draws, but it judges each forecast against data that the forecast itself generates, and a forecast that passes is thereby shown to be consistent with year 7, not to be the true law.")]
for old, new in pairs:
    if tex.count(old) != 1: stop("anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v8.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v8.tex written (%d characters)" % len(tex))
