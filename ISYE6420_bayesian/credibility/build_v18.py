"""build_v18.py -- run inside ISYE6420_bayesian/credibility after figs_v18.py. Builds credibility_report_v18.tex from credibility_report_v17.tex:
captions of Figures 1 and 2 rewritten for the redrawn figures, every number read from fig_v18_numbers.json."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v17.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "fig_v18_numbers.json")
if not os.path.exists(p): stop("fig_v18_numbers.json not found; figs_v18.py did not finish")
N = json.load(open(p)); pc = lambda v: ("%.1f" % (100 * v)).rstrip("0").rstrip("."); M = lambda m: "\\Mref{%s}" % m if m in ("M1", "M2", "M3", "S96") else ("no pooling" if m == "No pooling" else "the baseline")
def recaption(tex, label, new):
    j = tex.find("\\label{%s}" % label); a = tex.rfind("\\caption{", 0, j)
    if j < 0 or a < 0 or tex.count("\\label{%s}" % label) != 1: stop("caption of %s not found" % label)
    i, depth = a + 9, 1
    while depth: depth += (tex[i] == "{") - (tex[i] == "}"); i += 1
    if tex[i:j].strip(): stop("caption of %s is not followed directly by its label" % label)
    return tex[:a + 9] + new + tex[i - 1:]
join = lambda L: L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]
capK = ("\\textbf{Object.} Densities of the credibility constant $K$ on a logarithmic axis: the moment estimate $\\hat K$ over 2{,}000 resamples of the 130 classes, whole and divided by whether class 125 is drawn, "
        "and the posterior of $K$ under \\Mref{M1}, \\Mref{S96} and \\Mref{M3}. Bars are 95\\% intervals, rings medians, and the diamond the estimate on the data; for \\Mref{S96}, $K=\\frac{\\E\\theta}{\\Var\\theta}$ under its lognormal law, "
        "and \\Mref{M2} is absent because it has no constant (\\drref{dr:K}). \\textbf{Rule.} The shaded band is the 95\\% interval under \\Mref{M3}; if empirical Bayes and full Bayes agreed, the resampled estimates would fall within it. "
        "\\takeaway{Only " + pc(N["sh_all"]) + "\\% of resamples fall at or below the upper limit of the band, and only " + pc(N["sh_abs"]) + "\\% even when class 125 is absent"
        + (", while none reaches the \\Mref{M1} or \\Mref{S96} interval" if N["sh_m1"] == 0 and N["sh_s96"] == 0 else "") + "; the disagreement of Q1 therefore survives the removal of the influential class.} \\figback{sec:infl}{\\S4.1}")
C = N["coverage"]; rej = [m for m in C if not C[m]["retained"]]; ret = [m for m in C if C[m]["retained"]]; f = N["further"]; mp = N["med_pull"]; cl = lambda L: join(["%s (%d)" % (M(m), C[m]["cover"]) for m in L])
verdict = ("the test rejects " + cl(rej) if rej else "the test rejects no forecast") + (" and retains " + cl(ret) if ret else "")
capS = ("\\textbf{Object.} Panel A plots the estimated rate divided by the raw class rate against six-year payroll, for the %d classes with at least one claim and for each estimator. Panel B marks, for each forecast, "
        "the test classes whose year-7 count lies above (rust) or below (navy) the 90\\%% predictive interval, the classes being ordered by year-7 payroll. "
        "\\textbf{Rule.} In A, the distance from 1 measures the pull toward $\\mu$. In B, the number of classes covered is Binomial$(%d, 0.9)$ under a calibrated forecast, so that a number outside %d--%d rejects calibration at the 5\\%% level. "
        "\\takeaway{The baseline pulls a class further than \\Mref{M1} does in %d of the %d classes, than \\Mref{S96} in %d, than \\Mref{M2} in %d and than \\Mref{M3} in %d (median $|\\log\\text{ratio}|$ %.3f against %.3f, %.3f, %.3f and %.3f); %s.} \\figback{sec:est}{\\S5}"
        % (N["npos"], N["ntest"], N["accept"][0], N["accept"][1], f["M1"], N["npos"], f["S96"], f["M2"], f["M3"], mp["Baseline"], mp["M1"], mp["S96"], mp["M2"], mp["M3"], verdict))
tex = recaption(tex, "fig:K", capK); tex = recaption(tex, "fig:shrink", capS)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v18.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v18.tex written (%d characters)" % len(tex))
