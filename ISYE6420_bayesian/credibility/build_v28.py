"""build_v28.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v28.tex from credibility_report_v27.tex.
Adds the reading of Figure 3: which panel is a U (dispersion) and which is tilted (centre), with the simulated reference for each, from fig_v20_numbers.json."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v27.tex")
if not os.path.exists(src): stop("credibility_report_v27.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
if "pit_shape" not in N: stop("fig_v20_numbers.json has no 'pit_shape' (run patch_v28.py and the notebook first)")
S = N["pit_shape"]; B, M1, M2, M3 = (S[k] for k in ("Baseline", "M1", "M2", "M3"))
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
pv = lambda p: "$p<0.001$" if round(p, 3) < .001 else "$p=%.3f$" % p if p < .0995 else "$p=%.2f$" % p
if not (B["ends_p"] < .05 and M1["ends_p"] < .05): stop("the end bars of the baseline or of M1 are no longer beyond their reference: %s" % S)
nb_u = [k for k in ("M2", "M3") if S[k]["ends_p"] < .05]; tilt = [k for k in ("M2", "M3") if S[k]["upper_p"] < .05]
ends = ("under \\Mref{M2} and \\Mref{M3} the ends fall to %.2f and %.2f (%s, %s), so that the dispersion parameter removes the U" % (M2["ends"], M3["ends"], pv(M2["ends_p"]), pv(M3["ends_p"]))) if not nb_u else \
       ("under \\Mref{M2} and \\Mref{M3} the ends fall to %.2f and %.2f, although %s still exceeds its reference (%s, %s)" % (M2["ends"], M3["ends"], " and ".join("\\Mref{%s}" % k for k in nb_u), pv(M2["ends_p"]), pv(M3["ends_p"])))
verdict = "which neither reference rejects" if not tilt else "which the reference rejects for " + " and ".join("\\Mref{%s}" % k for k in tilt)
rep("and none of their bars leaves that band.",
    "and none of their bars leaves that band.\n\n\\lead{Reading the bars.} The statistic says how far a histogram lies from flat and not in which way; since a U marks an underdispersed forecast, a hump an overdispersed one and a skew a biased centre "
    "\\cite[p.~1255]{czado2009}, I read each panel by two numbers, the two end bars together and the share of the transform above one half, each set against its mean over the same 2{,}000 data sets (about %.1f and %.2f) with the share of them at or above it. "
    "The baseline is a U, its ends summing to %.2f (%s); \\Mref{M1} is one arm of a U, %.2f at the lower end and %.2f at the upper (%s), which is the mark of a law too narrow for a year that ran high; %s. "
    "What remains is a tilt, %.2f and %.2f of the transform lying above one half (%s, %s), %s, and which points the way of the year-7 total, placed by every model below the 2{,}139 observed (\\tabref{tab:port}, \\Lref{i}): "
    "the spread is right and the year was high."
    % (M3["ends_ref"], M3["upper_ref"], B["ends"], pv(B["ends_p"]), M1["first"], M1["last"], pv(M1["ends_p"]), ends, M2["upper"], M3["upper"], pv(M2["upper_p"]), pv(M3["upper_p"]), verdict))
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v28.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v28.tex written (%d characters)" % len(tex)); print("    " + "; ".join("%s ends %.2f (p %.3f) upper %.3f (p %.3f)" % (k, v["ends"], v["ends_p"], v["upper"], v["upper_p"]) for k, v in S.items()))
