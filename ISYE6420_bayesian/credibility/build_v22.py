"""build_v22.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v22.tex from credibility_report_v21.tex. Text only; the notebook is not touched.
States what is and is not removed from the data: no cell with positive payroll leaves any reported posterior; deletion and truncation are diagnostics of the moment estimator;
the two-term variance finding of Section 2 is marked exploratory and tied to M4, which is fitted to all 767 cells."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v21.tex")
if not os.path.exists(src): stop("credibility_report_v21.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
def rep(old, new):
    global tex
    if tex.count(old) != 1: stop("expected 1 of %r, found %d" % (old[:70], tex.count(old)))
    tex = tex.replace(old, new)
for lab in ("\\label{tab:trim}", "\\label{tab:repl}", "\\label{sec:eval}", "\\Mdef{M4}"):
    if tex.count(lab) != 1: stop("%s not found exactly once" % lab)
rep("three classes (7, 18 and 128) report no payroll in any year,",
    "three classes (7, 18 and 128) report no payroll in any year and so contribute nothing to any likelihood (\\tabref{tab:repl} reproduces Klugman's figures on the same 130),")
rep("Because both variance terms differ from zero once the cell is set aside, I fit each one-parameter law in turn:",
    "Because both variance terms differ from zero once the cell is set aside, a finding that is exploratory here and that \\Mref{M4}, fitted to all 767 cells, confirms (\\secref{sec:eval}), I fit each one-parameter law in turn:")
rep("and neither test log score by as much as 0.6.",
    "and neither test log score by as much as 0.6. No cell with positive payroll is removed from any posterior that this report presents: the deletions of (a)--(c) and the truncation of \\tabref{tab:trim} "
    "are diagnostics of the moment estimator alone, and every hierarchy is fitted to all 767 cells.")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v22.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v22.tex written (%d characters)" % len(tex))
