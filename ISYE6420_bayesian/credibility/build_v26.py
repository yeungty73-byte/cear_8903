"""build_v26.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v26.tex from credibility_report_v25.tex.
(1) Class 89 is presented as the kind of class on which a credibility constant decides anything (Klugman 1992, p. 134), with the count of such classes; class 125 as its opposite.
(2) The same point is linked from Section 5, Table 8 and Section 7. (3) The calibration statistic is written in its Pearson form with N and the ten bars defined and linked."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v25.tex")
if not os.path.exists(src): stop("credibility_report_v25.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
if "classes" not in N or "toomuch" not in N: stop("fig_v20_numbers.json has no 'classes' (run patch_v26.py and the notebook first)")
C, T = N["classes"], N["toomuch"]; K3 = T["K"]["M3"]; E9 = T["err_no89"]
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
if not (C["closer"] > C["n_turn"] / 2 and C["gap_turn"] > .7 * C["gap_all"] and C["gap89"] > 0 and C["Z89"][0] < C["Z89"][1]): stop("the classes that turn on K no longer favour the smaller constant: %s" % C)
a = tex.find("Class 89 alone, however, supplies"); b = tex.find("so that the excess is measured chiefly on one class.", a)
if a < 0 or b < 0: stop("the class 89 sentence of v25 was not found")
tex = tex[:a] + ("The gap lies where credibility has work to do, for when exposure is large or small ``the credibility factor will be one or zero, regardless of how the problem is approached'', and the ``interesting cases'' are the classes "
    "``a long way from the middle'' with ``a moderate exposure'' \\cite[p.~134]{klugman1992}: only %d of the 128 classes are quoted a year-7 count that the two constants set a claim or more apart, they carry %.1f of the %.1f, and $K=%.0f$ is the closer in %d of them. "
    "Class 89 is the extreme of the kind and supplies %.1f (%.2f against %.2f without it): its rate lay between %.2f and %.2f in each of six years, %.0f times $\\mu$, which is the persistent difference that a class rate exists to price, "
    "and the baseline gives it weight %.2f where $K=%.0f$ gives %.2f. The cell of class 125 is the opposite case, one excursion in a class of payroll %.0f, and the moment formula lets that excursion set the weight given to the signal."
    % (C["n_turn"], C["gap_turn"], C["gap_all"], K3, C["closer"], C["gap89"], E9["moment"], E9["M3"], C["r89"][0], C["r89"][1], C["mult89"], C["Z89"][0], K3, C["Z89"][1], C["W125"])) + tex[b + len("so that the excess is measured chiefly on one class."):]
rep("\\textbf{Worked case: class 89} (\\figref{fig:shrink}A).", "\\textbf{Worked case: class 89} (\\figref{fig:shrink}A), the clearest of the %d classes whose quoted count turns on $K$ (\\secref{sec:infl})." % C["n_turn"])
rep("and the high-rate third then reported 936 claims.}", "and the high-rate third then reported 936 claims; class 89 accounts for %.0f of the %.0f claims by which the two differ there (\\secref{sec:infl}).}" % (C["high_diff89"], C["high_diff"]))
rep("four to nine times more than the moment formula allows under the Gamma hierarchies,", "four to nine times more than the moment formula allows under the Gamma hierarchies, a difference that is decided in the %d classes of moderate exposure and distant rate (\\secref{sec:infl})," % C["n_turn"])
rep("for the statistic $X^2=\\frac{N}{10}\\sum_b(h_b-1)^2$, where $h_b$ is the height of bar $b$ and $N=128$.",
    "for the Pearson statistic $X^2=\\sum_b\\frac{(O_b-E_b)^2}{E_b}=\\frac{N}{10}\\sum_b(h_b-1)^2$, in which $N=128$ is the number of test classes (\\secref{sec:data}), the ten bars are those of \\figref{fig:pit}, "
    "each expecting $E_b=\\frac{N}{10}=12.8$ classes, and $O_b=E_bh_b$ is the number that bar $b$ holds at height $h_b$.")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v26.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v26.tex written (%d characters)" % len(tex)); print("    classes: %s" % {k: (round(v, 2) if isinstance(v, float) else v) for k, v in C.items()})
