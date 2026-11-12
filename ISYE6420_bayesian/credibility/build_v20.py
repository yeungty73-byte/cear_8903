"""build_v20.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v20.tex from credibility_report_v19.tex.
Every number that changes is read from fig_v20_numbers.json, which the notebook writes; a sentence whose premise the numbers no longer support stops the build."""
import io, json, math, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v19.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "fig_v20_numbers.json")
if not os.path.exists(p): stop("fig_v20_numbers.json not found (run the notebook first)")
N = json.load(open(p))
for key in ("forced", "wall", "ess", "rhat", "K_M1", "pit", "coverage", "further", "sens", "pymc"):
    if key not in N: stop("fig_v20_numbers.json has no '%s' (%s)" % (key, "PyMC cell did not run" if key == "pymc" else "notebook did not run to the end"))
def rep(old, new, n=1):
    global tex
    if tex.count(old) != n: stop("expected %d of %r, found %d" % (n, old[:70], tex.count(old)))
    tex = tex.replace(old, new)
def recaption(label, new):
    global tex
    j = tex.find("\\label{%s}" % label); a = tex.rfind("\\caption{", 0, j)
    if j < 0 or a < 0 or tex.count("\\label{%s}" % label) != 1: stop("caption of %s not found" % label)
    i, depth = a + 9, 1
    while depth: depth += (tex[i] == "{") - (tex[i] == "}"); i += 1
    if tex[i:j].strip(): stop("caption of %s is not followed directly by its label" % label)
    tex = tex[:a + 9] + new + tex[i - 1:]
M = lambda m: "\\Mref{%s}" % m if m in ("M1", "M2", "M3", "S96") else ("no pooling" if m == "No pooling" else "the baseline")
join = lambda L: L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]
th = lambda v: ("%d" % v) if v < 1000 else ("%d{,}%03d" % divmod(int(v), 1000))
pc = lambda v: ("%.1f" % (100 * v)).rstrip("0").rstrip(".")

# 1. Table 2: interval of K under M1, from the draws
rep("(25.4, 45.7)", "(%.1f, %.1f)" % (N["K_M1"][1], N["K_M1"][2]))

# 2. Section 4, assumption check
f = N["forced"]
rep("When $\\phi$ is forced to a large value, \\Mref{M2} returns the grid answer for \\Mref{M1} ($\\mu$ 0.0415 against 0.0415, and $\\alpha$ 1.439 against 1.433).",
    "When $\\phi$ is held at $10^6$, \\Mref{M2} returns the grid answer for \\Mref{M1} ($\\mu$ %.4f against %.4f, and $\\alpha$ %.3f against %.3f)." % (f[0], f[2], f[1], f[3]))
if abs(f[0] / f[2] - 1) > .01 or abs(f[1] / f[3] - 1) > .01: stop("M2 with phi held large no longer agrees with M1 to 1%%: %s" % f)
r, e = N["rhat"], N["ess"]["M2"]
rep("is 1.005 for \\Mref{M2}, 1.002 for \\Mref{M3} and 1.001 for \\Mref{S96}, and the effective sample sizes for $\\mu$, $\\alpha$ and $\\phi$ in \\Mref{M2} are 4{,}674, 1{,}554 and 4{,}817.",
    "is %.3f for \\Mref{M2}, %.3f for \\Mref{M3} and %.3f for \\Mref{S96}, and the effective sample sizes for $\\mu$, $\\alpha$ and $\\phi$ in \\Mref{M2} are %s, %s and %s (the fit of \\tabref{tab:post})." % (r["M2"], r["M3"], r["S96"], th(e[0]), th(e[1]), th(e[2])))
P = N["pymc"]; a = tex.find("\\emph{Checked (d).}"); b = tex.find("\\\\\n\\emph{Action.} None of the four", a)
if a < 0 or b < 0: stop("check (d) not found")
tex = tex[:a] + ("\\emph{Checked (d).} Refitted in PyMC by NUTS (4 chains of 1{,}000 retained draws, %s, largest $\\hat R$ %.3f), \\Mref{M3} has posterior means $\\delta=%.3f$ $[%.2f,%.2f]$ and $K=%.1f$ $[%.1f,%.1f]$ and a year-7 log score of $%.1f$; "
                 "my sampler gives $%.3f$ $[%.2f,%.2f]$, $%.1f$ $[%.1f,%.1f]$ and $%.1f$."
                 % ("no divergent transition" if P["div"] == 0 else "%d divergent transitions" % P["div"], P["rhat"], *P["delta"], *P["K"], P["log"], *P["h_delta"], *P["h_K"], P["h_log"])) + tex[b:]
if abs(P["delta"][0] - P["h_delta"][0]) > .02 or abs(P["K"][0] / P["h_K"][0] - 1) > .03 or abs(P["log"] - P["h_log"]) > .5: stop("PyMC and the hand-written sampler no longer agree: %s" % P)
w = N["wall"]
rep("the wall time is about 23 seconds per model on one core of a laptop", "the wall time on a laptop is about %d seconds per model within the full notebook run, and less when a fit runs alone" % round((w[0] + w[1]) / 2))

# 3. Section 4.1
rep("against 0.0038 and 0.0044", "against 0.0038 and 0.0043")

# 4. Figure 1 caption: what kind of constant S96 has
rep("For \\Mref{S96}, $K=\\E\\theta/\\Var\\theta$ under its lognormal law;", "For \\Mref{S96}, $K$ is the best linear constant $\\E\\theta/\\Var\\theta$ under its lognormal law;")

# 5. Figure 2 caption and the coverage sentences, from the simulated reference
C = N["coverage"]; rej = [m for m in C if not C[m]["retained"]]; ret = [m for m in C if C[m]["retained"]]; fu = N["further"]
item = lambda m: "%s (%d against %d--%d)" % (M(m), C[m]["cover"], C[m]["accept"][0], C[m]["accept"][1])
verdict = ("the test rejects " + join([item(m) for m in rej]) if rej else "the test rejects no forecast") + (" and retains " + join([item(m) for m in ret]) if ret else "")
recaption("fig:shrink",
    "\\textbf{Object.} Panel A: the estimated rate divided by the raw class rate, against six-year payroll, for the %d classes with at least one claim, one panel for each estimator; the pale rings repeat the baseline. "
    "Panel B: for each forecast, the test classes whose year-7 count lies above (filled) or below (open) its 90\\%% predictive interval. \\textbf{Rule.} In A, the distance from 1 measures the pull toward $\\mu$. "
    "In B, the number of classes covered is set against the 95\\%% range of the same number over 2{,}000 year-7 data sets drawn from the forecast itself, each from one joint draw of its parameters, "
    "so that neither the dependence between classes nor the discreteness of the counts is ignored; a number outside the range rejects calibration. "
    "\\takeaway{The baseline pulls a class further than \\Mref{M1} does in %d of the %d classes, than \\Mref{S96} in %d, than \\Mref{M2} in %d and than \\Mref{M3} in %d; %s.} \\figback{sec:est}{\\S5}"
    % (N["npos"], fu["M1"], N["npos"], fu["S96"], fu["M2"], fu["M3"], verdict))
rep("Nominal 90\\% coverage is 115.2 classes, with a binomial standard deviation of 3.4.", "The coverage that a calibrated forecast would attain is simulated from each forecast in \\figref{fig:shrink}B.")
rep("comes from a second script with its own random stream; since that script scores", "comes from a second pass with its own random stream; since that pass scores")
rep("Their coverage, at 112 and 117 classes, lies within one standard deviation of the nominal 115.2, whereas the Poisson hierarchies, at 107, fall 2.4 standard deviations short and the baseline, at 104, falls 3.3 short.",
    "Each forecast predicts a range for the number of classes that its own intervals cover, and because counts are discrete that range lies above the nominal 115.2 (\\figref{fig:shrink}B). "
    + ("The observed number lies inside the range for " + join([item(m) for m in ret]) if ret else "The observed number lies inside the range for no forecast")
    + (" and below it for " + join([item(m) for m in rej]) + "." if rej and all(C[m]["cover"] < C[m]["accept"][0] for m in rej) else " and outside it for " + join([item(m) for m in rej]) + "." if rej else "."))
old3 = "They gain 15 to 20 units of log score over the Poisson hierarchies, they attain nominal coverage, and they alone pass the test of calibration."
if ret == ["M2", "M3"]: rep(old3, "They gain 15 to 20 units of log score over the Poisson hierarchies, and they alone pass both the coverage test and the test of calibration.")
elif ret == ["M3"]: rep(old3, "They gain 15 to 20 units of log score over the Poisson hierarchies, and they alone pass the test of calibration; on the stricter coverage test of \\figref{fig:shrink}B only \\Mref{M3} passes, "
                              "\\Mref{M2} falling short of its range by %d." % (C["M2"]["accept"][0] - C["M2"]["cover"]))
else: stop("the coverage test now retains %s; the Q3 conclusion must be rewritten by hand" % ret)

# 6. Figure 3 caption: the bars that leave the band, from the notebook
T = N["pit"]; ordn = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "final"}
if T["M2"]["outside"] or T["M3"]["outside"] or min(T["M2"]["p"], T["M3"]["p"]) < .05 or not T["Baseline"]["outside"] or not T["M1"]["outside"] or max(T["Baseline"]["p"], T["M1"]["p"]) >= .05:
    stop("the calibration verdicts changed (%s); the Figure 3 caption must be rewritten by hand" % {m: (v["outside"], round(v["p"], 4)) for m, v in T.items()})
bars = lambda m: "the %s bar%s of %s (%s)" % (join([ordn[b] for b in T[m]["outside"]]), "s" if len(T[m]["outside"]) > 1 else "", M(m), join(["%.2f" % T[m]["heights"][b - 1] for b in T[m]["outside"]]))
pmax = math.ceil(max(T["Baseline"]["p"], T["M1"]["p"]) * 1000 - 1e-9) / 1000; s = bars("Baseline") + " and " + bars("M1"); s = s[0].upper() + s[1:]
rep("\\takeaway{The first and final bars of the baseline (1.53 and 2.02) and the final bar of \\Mref{M1} (1.98) leave the pale band, and both forecasts are rejected at $p\\le0.001$;",
    "\\takeaway{%s leave the pale band, and both forecasts are rejected at $p\\le%.3f$;" % (s, pmax))

# 7. Table 6 and the extensions paragraph
rep("\\Mref{M3} & $-330.9$ & 182 & 0.036", "\\Mref{M3}, refitted & $-330.9$ & 182 & 0.036")
rep("& 6649 & 0.148", "& 6649$^{\\dagger}$ & 0.148$^{\\dagger}$")
rep("Calib.~$p$: the test of \\figref{fig:pit}.}\\label{tab:ext}", "Calib.~$p$: the test of \\figref{fig:pit}. The first row refits \\Mref{M3} with the sampler of the extensions, so that it differs from \\tabref{tab:port} by simulation noise. "
    "$^{\\dagger}$Set by the prior on $\\kappa$ and not used; see (c).}\\label{tab:ext}")
rep("and assigns the cell probability 0.09.", "and assigns the cell probability 0.09, with a margin of 210.")

# 8. Section 6.2: the wider priors, now for M3 as well
S = N["sens"]
rep("When the hyperprior standard deviations of \\Mref{M2} are widened from 2 to 5, no class mean changes by more than 2.0\\% and the log score moves from $-335.3$ to $-335.2$.",
    "When the hyperprior standard deviations are widened from 2 to 5, no class mean changes by more than %s\\%% under \\Mref{M2} or %s\\%% under \\Mref{M3}, and the log scores move from $%.2f$ to $%.2f$ and from $%.2f$ to $%.2f$."
    % (pc(S["m2_change"]), pc(S["m3_change"]), S["m2_log"][0], S["m2_log"][1], S["m3_log"][0], S["m3_log"][1]))
if max(S["m2_change"], S["m3_change"]) > .05 or abs(S["m3_log"][1] - S["m3_log"][0]) > .5: stop("the wider priors now move the fit: %s" % S)

# 9. Section 7
rep("and the estimates $\\delta=0.43$ and $\\frac{1}{\\phi}=0.020$ both exclude zero.", "and, once the extreme cell is set aside, the estimates $\\delta=0.43$ and $\\frac{1}{\\phi}=0.020$ both exclude zero.")
rep("four to nine times more than the moment formula allows.", "four to nine times more than the moment formula allows under the Gamma hierarchies, and about %d times more under \\Mref{S96}." % round(N["K0"] / N["qs"][1]))
rep("leaves the test score unchanged (\\secref{sec:infl}).", "leaves the test score unchanged (\\secref{sec:eval}).")

if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v20.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v20.tex written (%d characters)" % len(tex))
print("    coverage test: " + verdict.replace("\\Mref{", "").replace("}", ""))
