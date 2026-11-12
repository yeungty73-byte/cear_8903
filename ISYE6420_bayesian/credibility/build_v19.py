"""build_v19.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v19.tex from credibility_report_v18.tex: shorter captions for Figures 1 and 2,
and the independence assumption of the panel-B test stated. Numbers are read from fig_v18_numbers.json, which the notebook rewrites on every run."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v18.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "fig_v18_numbers.json")
if not os.path.exists(p): stop("fig_v18_numbers.json not found")
N = json.load(open(p)); pc = lambda v: ("%.1f" % (100 * v)).rstrip("0").rstrip("."); M = lambda m: "\\Mref{%s}" % m if m in ("M1", "M2", "M3", "S96") else ("no pooling" if m == "No pooling" else "the baseline")
def recaption(tex, label, new):
    j = tex.find("\\label{%s}" % label); a = tex.rfind("\\caption{", 0, j)
    if j < 0 or a < 0 or tex.count("\\label{%s}" % label) != 1: stop("caption of %s not found" % label)
    i, depth = a + 9, 1
    while depth: depth += (tex[i] == "{") - (tex[i] == "}"); i += 1
    if tex[i:j].strip(): stop("caption of %s is not followed directly by its label" % label)
    return tex[:a + 9] + new + tex[i - 1:]
join = lambda L: L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]
capK = ("\\textbf{Object.} Densities of $K$: the moment estimate $\\hat K$ over 2{,}000 resamples of the 130 classes, whole and divided by whether class 125 is drawn, and the posterior under \\Mref{M1}, \\Mref{S96} and \\Mref{M3}; "
        "bars are 95\\% intervals, rings medians, and the diamond the estimate on the data. For \\Mref{S96}, $K=\\E\\theta/\\Var\\theta$ under its lognormal law; \\Mref{M2} has no constant (\\drref{dr:K}). "
        "\\textbf{Rule.} Were empirical and full Bayes in agreement, the resampled estimates would fall within the shaded band, which is the 95\\% interval under \\Mref{M3}. "
        "\\takeaway{Only " + pc(N["sh_all"]) + "\\% of resamples fall at or below the upper limit of the band, and only " + pc(N["sh_abs"]) + "\\% even when class 125 is absent"
        + ("; none reaches the \\Mref{M1} or \\Mref{S96} interval" if N["sh_m1"] == 0 and N["sh_s96"] == 0 else "") + ". The disagreement of Q1 survives the removal of the influential class.} \\figback{sec:infl}{\\S4.1}")
C = N["coverage"]; rej = [m for m in C if not C[m]["retained"]]; ret = [m for m in C if C[m]["retained"]]; f = N["further"]; cl = lambda L: join(["%s (%d)" % (M(m), C[m]["cover"]) for m in L])
verdict = ("the test rejects " + cl(rej) if rej else "the test rejects no forecast") + (" and retains " + cl(ret) if ret else "")
capS = ("\\textbf{Object.} Panel A: the estimated rate divided by the raw class rate, against six-year payroll, for the %d classes with at least one claim. Panel B: for each forecast, the test classes whose year-7 count lies above (rust) or below (navy) "
        "its 90\\%% predictive interval. \\textbf{Rule.} In A, the distance from 1 measures the pull toward $\\mu$. In B, if the classes are treated as independent, a calibrated forecast covers a Binomial$(%d, 0.9)$ number of them, "
        "and a number outside %d--%d rejects calibration at the 5\\%% level; the test of \\figref{fig:pit} drops that assumption. "
        "\\takeaway{The baseline pulls a class further than \\Mref{M1} does in %d of the %d classes, than \\Mref{S96} in %d, than \\Mref{M2} in %d and than \\Mref{M3} in %d; %s.} \\figback{sec:est}{\\S5}"
        % (N["npos"], N["ntest"], N["accept"][0], N["accept"][1], f["M1"], N["npos"], f["S96"], f["M2"], f["M3"], verdict))
tex = recaption(tex, "fig:K", capK); tex = recaption(tex, "fig:shrink", capS)
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v19.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v19.tex written (%d characters; captions %d and %d)" % (len(tex), len(capK), len(capS)))
