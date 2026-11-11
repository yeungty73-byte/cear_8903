"""build_v7.py -- run inside ISYE6420_bayesian/credibility (or pass the folder as the first argument).
1. credibility_ds2_figs.py: removes the appended test stub, keeps one hh_style audit block, syntax-checks the result.
2. credibility_report_v7.tex: built from credibility_report_v5.tex with anchored edits (Cost display; citations for the variance regression, posterior
   predictive checks, split R-hat, bootstrap and jackknife, the composed sampler, Meyers 1984, and Buhlmann-Straub 1970 read at source; five new references).
Nothing is written unless every check passes. Safe to run more than once."""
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
B = "\\bibitem"
pairs = [
("the sampler performs\n\\begin{equation}\\label{eq:time}\n4\\,T\\,C\\,n+C\\,n=147{,}267{,}068\\ \\ \\text{cell-likelihood evaluations per model},\n\\end{equation}\na count that",
 "the number of cell-likelihood evaluations per model is\n\\begin{equation}\\label{eq:time}\nN_{\\mathrm{eval}}=4\\,T\\,C\\,n+C\\,n=147{,}267{,}068,\n\\end{equation}\na count that"),
("has intercept $\\delta$ and slope $\\frac{1}{\\phi}$; the intervals below come from",
 "has intercept $\\delta$ and slope $\\frac{1}{\\phi}$. Taken singly, the two terms are the auxiliary regressions that Cameron and Trivedi propose as tests against the NB1 and NB2 alternatives \\cite[eqs.~(3.40), (3.41)]{ct2013}; I fit them jointly and correct the squared residual for leverage. The intervals below come from"),
("\\S3.4 (overdispersion tests), p.~89.", "\\S3.4.1, eqs.~(3.40) and (3.41), pp.~89--91."),
("Each of those analyses judged prediction by a point error alone.",
 "Meyers had earlier applied the B\\\"uhlmann--Straub formula to 319 workers' compensation classes, fitting three years and testing on a fourth \\cite{meyers1984}. Each of those analyses judged prediction by a point error alone."),
("each step therefore leaves the posterior fixed, and so does their composition:",
 "each step therefore leaves the posterior fixed, and so does their composition, which Robert calls a hybrid sampler \\cite[\\S6.3, p.~315]{robert2007}:"),
("\\emph{Checked (c).} The largest split $\\hat R$ over the 133 parameters is 1.005",
 "\\emph{Checked (c).} The largest split $\\hat R$ \\cite[\\S11.4]{bda3} over the 133 parameters is 1.005"),
("The bootstrap interval for $\\hat K$ is $(111, 1086)$ and the jackknife interval is $(54, 1815)$.",
 "The bootstrap percentile interval for $\\hat K$ is $(111, 1086)$ \\cite[\\S13.3]{et1993} and the jackknife interval is $(54, 1815)$ \\cite[\\S11.2]{et1993}."),
("For each model I drew 1{,}000 replicate training sets from the posterior",
 "Following Gelman, Meng and Stern \\cite{gms1996}, \\cite[\\S6.3]{bda3}, I drew for each model 1{,}000 replicate training sets from the posterior"),
("assume that the within piece equals $\\frac{\\sigma^2}{P_{ij}}$, from which",
 "assume that the within piece equals $\\frac{\\sigma^2}{P_{ij}}$ \\cite[assumption (ii), p.~114]{bs1970}, from which"),
("70, 111--133, 1970. Consulted through \\cite{bg2005}.",
 "70, 111--133, 1970. Model assumptions (i) and (ii), p.~114. \\url{https://doi.org/10.5169/seals-967024}"),
(B + "{frees2001}", B + "{et1993} B. Efron and R. J. Tibshirani, \\emph{An Introduction to the Bootstrap}. Chapman \\& Hall, 1993. \\S11.2 (jackknife), p.~141; \\S13.3 (percentile interval), p.~170.\n" + B + "{frees2001}"),
(B + "{gr1993}", B + "{bda3} A. Gelman, J. B. Carlin, H. S. Stern, D. B. Dunson, A. Vehtari and D. B. Rubin, \\emph{Bayesian Data Analysis}, 3rd ed. CRC Press, 2013; electronic edition with corrections to 20 February 2025. \\S6.3 (posterior predictive checking), p.~143; \\S11.4 (assessing convergence), p.~281.\n"
  + B + "{gms1996} A. Gelman, X.-L. Meng and H. Stern, ``Posterior predictive assessment of model fitness via realized discrepancies,'' \\emph{Statistica Sinica}, 6, 733--807, 1996.\n" + B + "{gr1993}"),
(B + "{norberg}", B + "{meyers1984} G. G. Meyers, ``Empirical Bayesian credibility for workers' compensation classification ratemaking,'' \\emph{Proceedings of the Casualty Actuarial Society}, 71, 96--121, 1984. Test on a fourth year, pp.~110--111.\n" + B + "{norberg}"),
(B + "{rs1976}", B + "{robert2007} C. P. Robert, \\emph{The Bayesian Choice: From Decision-Theoretic Foundations to Computational Implementation}, 2nd ed. Springer, 2007. \\S6.3, p.~315.\n" + B + "{rs1976}")]
for old, new in pairs:
    if tex.count(old) != 1: stop("report: anchor found %d times: %r" % (tex.count(old), old[:60]))
    tex = tex.replace(old, new)
if tex.count("{") != tex.count("}"): stop("report: braces unbalanced after edits")
io.open(os.path.join(d, "credibility_ds2_figs.py"), "w", encoding="utf-8", newline="\n").write(py)
io.open(os.path.join(d, "credibility_report_v7.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_ds2_figs.py repaired (%d lines); credibility_report_v7.tex written (%d characters, %d references)" % (py.count("\n"), len(tex), tex.count(B + "{")))
