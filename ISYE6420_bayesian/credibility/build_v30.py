"""build_v30.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v30.tex from credibility_report_v29.tex. Text only; no number changes.
(1) The reading of Figure 3 (what a U, a hump and a skew mean, and the two numbers that measure them) moves into the caption of Figure 3; the paragraph in the text keeps only the inference.
(2) The remaining "X, not Y" and "X and not Y" contrasts are rewritten as stated relations."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v29.tex")
if not os.path.exists(src): stop("credibility_report_v29.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
S = json.load(open(os.path.join(d, "fig_v20_numbers.json"))).get("pit_shape") or stop("fig_v20_numbers.json has no 'pit_shape'")
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
def span(a, b, new):
    global tex
    if tex.count(a) != 1: stop("expected 1 of %r, found %d" % (a[:70], tex.count(a)))
    i = tex.find(a); j = tex.find(b, i)
    if j < 0: stop("end of span %r not found" % b[:70])
    tex = tex[:i] + new + tex[j + len(b):]
pv = lambda p: "$p<0.001$" if round(p, 3) < .001 else "$p=%.3f$" % p if p < .0995 else "$p=%.2f$" % p
B, M1, M2, M3 = (S[k] for k in ("Baseline", "M1", "M2", "M3"))
if not (B["ends_p"] < .05 and M1["ends_p"] < .05 and M2["ends_p"] >= .05 and M3["ends_p"] >= .05 and M2["upper_p"] >= .05 and M3["upper_p"] >= .05 and M2["upper"] > .5 and M3["upper"] > .5):
    stop("the reading of Figure 3 has changed and the text must be rewritten: %s" % S)

# ---- (1) Figure 3: the caption reads the bars, the text draws the inference
rep("falls below 0.05. \\takeaway{The fifth and final bars of the baseline",
    "falls below 0.05. \\textbf{Shape.} A U marks an underdispersed forecast, a hump an overdispersed one, and a skew a biased centre \\cite[p.~1255]{czado2009}; the sum of the two end bars measures the first two, "
    "the share of the transform above one half measures the third, and over the same 2{,}000 data sets the two average about %.1f and %.2f. \\takeaway{The fifth and final bars of the baseline" % (M3["ends_ref"], M3["upper_ref"]))
rep("so that the dispersion parameter converts a rejected forecast into an accepted one.}",
    "so that the dispersion parameter converts a rejected forecast into an accepted one. In shape, the end bars of the baseline sum to %.2f (%s), those of \\Mref{M1} stand at %.2f and %.2f (%s), and those of \\Mref{M2} and \\Mref{M3} sum to %.2f and %.2f (%s and %s), "
    "under which %.2f and %.2f of the transform lie above one half (%s and %s).}"
    % (B["ends"], pv(B["ends_p"]), M1["first"], M1["last"], pv(M1["ends_p"]), M2["ends"], M3["ends"], pv(M2["ends_p"]), pv(M3["ends_p"]), M2["upper"], M3["upper"], pv(M2["upper_p"]), pv(M3["upper_p"])))
span("\\lead{Reading the bars.}", "the level of one high year.",
    "\\lead{Reading the bars.} Because $X^2$ measures the distance of a histogram from flat without regard to its direction, the caption of \\figref{fig:pit} measures the direction as well, and three conclusions follow from it. "
    "The histogram of the baseline is a U, so that the baseline is underdispersed; that of \\Mref{M1} keeps only the upper arm of the U, which is what a law that is too narrow shows in a year that ran high; "
    "and under \\Mref{M2} and \\Mref{M3} the U is gone, so that the dispersion parameter has removed it. What remains under both is a tilt toward the upper half, which neither reference rejects "
    "and whose direction agrees with the year-7 total, which every model places below the 2{,}139 observed (\\tabref{tab:port}, \\Lref{i}). "
    "I conclude that the negative binomial hierarchies have the spread right, and that what they missed is the level of one high year.")

# ---- (2) contrasts
rep("\\lead{A diagnostic, not an exclusion.}", "\\lead{What the deletion measures.}")
rep("consistent with year 7, not to be the true law", "consistent with year 7, which falls short of showing it to be the true law")
rep("which weights by counts and not by ratios", "which weights by counts where the Pearson sum weights by ratios")
rep("is about 5, and not 9.", "is about 5, where the chi-square reference would put it at 9.")
rep("The portfolio results are in claim counts and not in money.", "The portfolio results are in claim counts, because the data record no claim amounts.")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
left = [s for s in (", not ", " and not ") if s in tex.replace("and not used", "")]
io.open(os.path.join(d, "credibility_report_v30.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v30.tex written (%d characters); contrasts still present: %s" % (len(tex), left or "none"))
