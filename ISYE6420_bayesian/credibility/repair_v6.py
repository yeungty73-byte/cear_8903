"""repair_v6.py -- run inside ISYE6420_bayesian/credibility (or pass the folder as the first argument).
1. credibility_ds2_figs.py: cuts off the test stub that was appended after the last real line, keeps one hh_style audit block, and syntax-checks the result.
2. credibility_report_v6.tex: rebuilt from credibility_report_v5.tex with three anchored edits (Cost display; Cameron-Trivedi citation for the variance regression; its reference pin).
Nothing is written unless every check passes."""
import io, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
load = lambda n: io.open(os.path.join(d, n), encoding="utf-8").read().replace("\r\n", "\n")
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
py = load("credibility_ds2_figs.py"); mark = '"""credibility_ds2_figs.py v2 -- x"""'
if py.count(mark) == 1: py = py[:py.index(mark)]
elif py.count(mark) > 1: stop("stub marker found %d times" % py.count(mark))
cut = py.find("\ntry:\n    import os; sys.path.insert(0,")
if cut != -1: py = py[:cut]
py = py.rstrip("\n") + "\n"
if not py.startswith('"""credibility_ds2_figs.py v2 --') or not py.rstrip().endswith(".mean()))"): stop("figure script does not have the expected first and last lines")
for need in (r'r"$\chi^2_9=%.1f$"', 'fig.savefig(out + "/fig_K_bootstrap.pdf")', "def fit(kind"):
    if py.count(need) != 1: stop("figure script: %r found %d times" % (need, py.count(need)))
if ".png" in py: stop("figure script still writes a PNG")
py += """try:
    import os; sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))); import hh_style
    rows = hh_style.audit([out + "/fig_pit_test.pdf", out + "/fig_K_bootstrap.pdf"]); print("hh_style audit:", "clean" if not any(hh_style.flagged(r) for r in rows) else "FLAGGED")
except Exception as ex: print("hh_style audit not run:", ex)
"""
try: compile(py, "credibility_ds2_figs.py", "exec")
except SyntaxError as ex: stop("figure script syntax error: %s" % ex)
tex = load("credibility_report_v5.tex")
if len(tex) < 50000 or not tex.lstrip().startswith("\\documentclass") or tex.count("\\end{document}") != 1: stop("credibility_report_v5.tex is not the full v5 source (%d characters)" % len(tex))
pairs = [(
"the sampler performs\n\\begin{equation}\\label{eq:time}\n4\\,T\\,C\\,n+C\\,n=147{,}267{,}068\\ \\ \\text{cell-likelihood evaluations per model},\n\\end{equation}\na count that",
"the number of cell-likelihood evaluations per model is\n\\begin{equation}\\label{eq:time}\nN_{\\mathrm{eval}}=4\\,T\\,C\\,n+C\\,n=147{,}267{,}068,\n\\end{equation}\na count that"),
("has intercept $\\delta$ and slope $\\frac{1}{\\phi}$; the intervals below come from",
 "has intercept $\\delta$ and slope $\\frac{1}{\\phi}$. Taken singly, the two terms are the auxiliary regressions that Cameron and Trivedi propose as tests against the NB1 and NB2 alternatives \\cite[eqs.~(3.40), (3.41)]{ct2013}; I fit them jointly and correct the squared residual for leverage. The intervals below come from"),
("\\S3.4 (overdispersion tests), p.~89.", "\\S3.4.1, eqs.~(3.40) and (3.41), pp.~89--91.")]
for old, new in pairs:
    if tex.count(old) != 1: stop("report: anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
io.open(os.path.join(d, "credibility_ds2_figs.py"), "w", encoding="utf-8", newline="\n").write(py)
io.open(os.path.join(d, "credibility_report_v6.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_ds2_figs.py repaired (%d lines); credibility_report_v6.tex written (%d characters)" % (py.count("\n"), len(tex)))
