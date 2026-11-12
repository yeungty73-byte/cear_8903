"""build_v21.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v21.tex from credibility_report_v20.tex. No sentence of the body is removed.
Layout: the six one-column tables may float ([!htb] in place of [H]), so that a table that does not fit no longer leaves its column short; the separations around floats are reduced.
Restored from v18: the median |log ratio| of each estimator (Figure 2 caption) and the logarithmic axis (Figure 1 caption)."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
tex = io.open(os.path.join(d, "credibility_report_v20.tex"), encoding="utf-8").read().replace("\r\n", "\n")
p = os.path.join(d, "fig_v20_numbers.json")
if not os.path.exists(p): stop("fig_v20_numbers.json not found")
N = json.load(open(p)); m = N["med_pull"]
def rep(old, new, n=1):
    global tex
    if tex.count(old) != n: stop("expected %d of %r, found %d" % (n, old[:70], tex.count(old)))
    tex = tex.replace(old, new)
rep("\\begin{table}[H]", "\\begin{table}[!htb]", 6)
rep("\\begin{document}\\onecolumn", "\\setlength{\\textfloatsep}{8pt plus 2pt minus 2pt}\\setlength{\\dbltextfloatsep}{8pt plus 2pt minus 2pt}\\setlength{\\floatsep}{6pt plus 2pt minus 2pt}"
    "\\setlength{\\dblfloatsep}{6pt plus 2pt minus 2pt}\\setlength{\\intextsep}{6pt plus 2pt minus 2pt}\n\\begin{document}\\onecolumn")
rep("\\textbf{Object.} Densities of $K$: the moment", "\\textbf{Object.} Densities of $K$ on a logarithmic axis: the moment")
f = N["further"]; old = "than \\Mref{M2} in %d and than \\Mref{M3} in %d; the test rejects" % (f["M2"], f["M3"])
rep(old, "than \\Mref{M2} in %d and than \\Mref{M3} in %d (median $|\\log\\text{ratio}|$ %.3f against %.3f, %.3f, %.3f and %.3f); the test rejects"
    % (f["M2"], f["M3"], m["Baseline"], m["M1"], m["S96"], m["M2"], m["M3"]))
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v21.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v21.tex written (%d characters)" % len(tex))
