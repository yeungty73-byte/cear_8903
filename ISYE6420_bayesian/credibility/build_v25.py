"""build_v25.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v25.tex from credibility_report_v24.tex.
(1) "Smoothed too much" is given a measure on these data, read from fig_v20_numbers.json, with the share that rests on class 89 stated. (2) Figure 1 caption names Klugman's 111.34.
(3) Space: microtype stretch 15 / shrink 40 (the UL_Report setting) and parskip 1pt; no sentence is removed."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v24.tex")
if not os.path.exists(src): stop("credibility_report_v24.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
if "toomuch" not in N: stop("fig_v20_numbers.json has no 'toomuch' (run patch_v25.py and the notebook first)")
T = N["toomuch"]; E, E9, S, K = T["err"], T["err_no89"], T["slope"], T["K"]
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
if not T["rising"]: stop("the year-7 error no longer rises with K above the M1 constant; the sentence must be rewritten by hand")
if abs(E["moment"] - 15.55) > .01: stop("baseline error is %.2f, not 15.55" % E["moment"])
gap, gap9 = E["moment"] - E["M3"], E9["moment"] - E9["M3"]; pct = lambda v: "%.0f" % (100 * (v - 1))
if not (S["moment"] > S["M3"] > 1): stop("slopes no longer ordered: %s" % S)
a = tex.find("The cost is the one Gisler and Reinhard describe,"); b = tex.find("(\\tabref{tab:trim}).", a)
if a < 0 or b < 0 or tex.count("The cost is the one Gisler and Reinhard describe,") != 1: stop("the Gisler-Reinhard sentence of v24 was not found")
tex = tex[:a] + ("The cost is the one Gisler and Reinhard describe, in which outliers ``cause a substantial reduction of the credibility weights'' so that risks without them are ``smoothed too much towards the overall mean'' "
    "\\cite[p.~119]{gr1993}, where too much means more than the withheld year rewards: with $K$ free in \\eqnref{eq:cred}, the year-7 error rises without interruption from %.2f at $K=%.0f$ through %.2f at %.0f, %.2f at Klugman's 111 "
    "and 13.71 once the cell is capped (\\tabref{tab:trim}) to 15.55 at 313.6, and year-7 rates lie %s\\%% further from $\\mu$ than the baseline predicts, against %s\\%% at $K=%.0f$. "
    "Class 89 alone, however, supplies %.1f of the %.1f by which the baseline trails $K=%.0f$ (%.2f against %.2f without it), so that the excess is measured chiefly on one class."
    % (E["M1"], K["M1"], E["M3"], K["M3"], E["klugman"], pct(S["moment"]), pct(S["M3"]), K["M3"], gap - gap9, gap, K["M3"], E9["moment"], E9["M3"])) + tex[b + len("(\\tabref{tab:trim})."):]
rep("and the diamond the estimate on the data.", "the diamond the estimate on the data, and the triangle Klugman's posterior constant of 111.34 \\cite[p.~126]{klugman1992}.")
rep("\\microtypesetup{expansion=true,protrusion=true,tracking=false,factor=1000,stretch=20,shrink=20}", "\\microtypesetup{expansion=true,protrusion=true,tracking=false,factor=1000,stretch=15,shrink=40}")
rep("\\setlength{\\parskip}{1.6pt}", "\\setlength{\\parskip}{1pt}")
if "\\label{eq:cred}" not in tex: stop("eq:cred not found")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v25.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v25.tex written (%d characters)" % len(tex))
print("    year-7 error of the linear formula: %s | without class 89: %s" % ({n: round(v, 2) for n, v in E.items()}, {n: round(v, 2) for n, v in E9.items()}))
