"""build_v17.py -- run inside ISYE6420_bayesian/credibility after figs_v17.py. Builds credibility_report_v17.tex from credibility_report_v16.tex:
new captions for Figures 1 and 2, with every number read from fig_v17_numbers.json; M1 added to the worked case of class 89."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v16.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "fig_v17_numbers.json")
if not os.path.exists(p): stop("fig_v17_numbers.json not found; figs_v17.py did not finish")
N = json.load(open(p)); pc = lambda v: ("%.1f" % (100 * v)).rstrip("0").rstrip(".")
def recaption(tex, label, new):
    j = tex.find("\\label{%s}" % label); a = tex.rfind("\\caption{", 0, j)
    if j < 0 or a < 0 or tex.count("\\label{%s}" % label) != 1: stop("caption of %s not found" % label)
    i, depth = a + 9, 1
    while depth: depth += (tex[i] == "{") - (tex[i] == "}"); i += 1
    if tex[i:j].strip(): stop("caption of %s is not followed directly by its label" % label)
    return tex[:a + 9] + new + tex[i - 1:]
none1 = "no resample reaches the upper limit of the \\Mref{M1} interval" if N["sh_m1"] == 0 else "%s\\%% reach the upper limit of the \\Mref{M1} interval" % pc(N["sh_m1"])
capK = ("\\textbf{Object.} Lower panel: the moment estimate $\\hat K$ over 2{,}000 resamples of the 130 classes, on a logarithmic axis. Upper panel: 95\\%% intervals, with a ring at the point estimate or posterior median, "
        "for the moment estimate (black), \\Mref{M1} (rust) and \\Mref{M3} (navy); \\Mref{M2} is absent because it has no constant (\\drref{dr:K}), and \\Mref{S96} because I did not retain its hyperparameters. "
        "\\textbf{Comparison.} Tan bars are resamples from which class 125 is absent, and grey bars those in which it is present. "
        "\\textbf{Rule.} If empirical Bayes and full Bayes agreed, the posterior intervals would lie inside the bulk of the histogram. "
        "\\takeaway{Only %s\\%% of resamples give a moment estimate at or below the upper limit of the \\Mref{M3} interval, only %s\\%% do so even when class 125 is absent, and %s; "
        "the disagreement of Q1 therefore survives the removal of the influential class.} \\figback{sec:infl}{\\S4.1}" % (pc(N["sh_all"]), pc(N["sh_abs"]), none1))
f, c, mp = N["further"], N["cover"], N["med_pull"]
capS = ("\\textbf{Object.} Panel A plots the estimated rate divided by the raw class rate against six-year payroll for the %d classes with at least one claim; panel B plots the year-7 count of each of the 128 test classes, "
        "ordered by the \\Mref{M3} prediction, against the 90\\%% predictive intervals of \\Mref{M3} (band) and \\Mref{M1} (rust lines). "
        "\\textbf{Comparison.} In panel A, open rust circles mark the baseline, green triangles \\Mref{M1}, grey diamonds \\Mref{M2} and navy squares \\Mref{M3}; in panel B, navy dots lie inside the \\Mref{M3} interval and black crosses outside it. "
        "\\textbf{Rule.} A ratio of 1 means that the estimate equals the raw rate, and the distance from 1 measures the pull toward $\\mu$. "
        "\\takeaway{The baseline moves a class further than \\Mref{M1} does in %d of the %d classes, further than \\Mref{M2} in %d and further than \\Mref{M3} in %d; the median pull, as $|\\log\\text{ratio}|$, is %.3f for the baseline "
        "against %.3f, %.3f and %.3f for \\Mref{M1}, \\Mref{M2} and \\Mref{M3}. Of the 128 test counts, the \\Mref{M1} interval holds %d and the \\Mref{M3} interval %d (\\Mref{M2}, not drawn, holds %d), against a nominal 115.2.} \\figback{sec:est}{\\S5}"
        % (N["npos"], f["M1"], N["npos"], f["M2"], f["M3"], mp["Baseline"], mp["M1"], mp["M2"], mp["M3"], c["M1"], c["M3"], c["M2"]))
tex = recaption(tex, "fig:K", capK); tex = recaption(tex, "fig:shrink", capS)
old = "against predictions of 23.8 from the baseline, 29.9 from \\Mref{M2} and 30.5 from \\Mref{M3}."
if tex.count(old) != 1: stop("worked-case anchor not found exactly once")
tex = tex.replace(old, "against predictions of 23.8 from the baseline, 32.6 from \\Mref{M1}, 29.9 from \\Mref{M2} and 30.5 from \\Mref{M3}.")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v17.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v17.tex written (%d characters)" % len(tex))
