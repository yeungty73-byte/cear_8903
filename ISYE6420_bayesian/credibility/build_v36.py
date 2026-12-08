"""build_v36.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v36.tex from credibility_report_v35.tex. Text only.
(1) Wall time of a fit taken from the latest notebook run. (2) Table 8: the share of class 89 stated as a share, so that it agrees with the printed row.
(3) Figure 1 caption: the diamond of the first row lies over that row's median ring."""
import io, json, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v35.tex")
if not os.path.exists(src): stop("credibility_report_v35.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
w = sorted(N["wall"]); lo, hi = 5 * int(w[0] // 5), 5 * int(-(-w[1] // 5))
rep("is about 35 seconds per model within the full notebook run", "is %d to %d seconds per model within the full notebook run" % (lo, hi))
C = N["classes"]; sh = C["high_diff89"] / C["high_diff"]; m = re.search(r"class 89 accounts for (\d+) of the (\d+) claims by which the two differ there", tex)
if not m or not .15 < sh < .25: stop("the class 89 clause of Table 8 was not found, or its share is no longer about a fifth (%.2f)" % sh)
tex = tex.replace(m.group(0), "class 89 accounts for about a fifth of the claims by which the two differ there")
rep("the diamond marks the estimate on the data,", "the diamond marks the estimate on the data and lies over the median ring of its row,")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v36.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v36.tex written (%d characters); wall time %.1f and %.1f s printed as %d to %d; class 89 share %.2f" % (len(tex), w[0], w[1], lo, hi, sh))
