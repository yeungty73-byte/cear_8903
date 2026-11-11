"""patch_v6.py -- run inside ISYE6420_bayesian/credibility. Writes credibility_report_v6.tex from v5 (one overfull display fixed) and
rewrites credibility_ds2_figs.py as v2 (short figure text, typeset math, PDF output only). Aborts without writing if any anchor is not found exactly once."""
import io, sys
def load(p): return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")
def apply(txt, pairs, name):
    for old, new in pairs:
        if txt.count(old) != 1: sys.exit("ABORT %s: anchor found %d times: %r" % (name, txt.count(old), old[:70]))
        txt = txt.replace(old, new)
    return txt
tex = apply(load("credibility_report_v5.tex"), [(
"the sampler performs\n\\begin{equation}\\label{eq:time}\n4\\,T\\,C\\,n+C\\,n=147{,}267{,}068\\ \\ \\text{cell-likelihood evaluations per model},\n\\end{equation}\na count that",
"the number of cell-likelihood evaluations per model is\n\\begin{equation}\\label{eq:time}\nN_{\\mathrm{eval}}=4\\,T\\,C\\,n+C\\,n=147{,}267{,}068,\n\\end{equation}\na count that")], "tex")
py = apply(load("credibility_ds2_figs.py"), [
('"""credibility_ds2_figs.py v1 --', '"""credibility_ds2_figs.py v2 --'),
('a_.set_title(nm);', 'a_.set_title(nm.split()[0]);'),
('a_.set_xticks([0, .5, 1]); a_.text(.5, .04, "chi-square(9) = %.1f, p = %.3f" % (chi, pv), transform=a_.transAxes, ha="center")',
 'a_.set_xticks([0, .5, 1]); a_.set_xticklabels(["0", "0.5", "1"]); a_.text(.04, .96, r"$\\chi^2_9=%.1f$" % chi + "\\n" + r"$p=%.3f$" % pv, transform=a_.transAxes, ha="left", va="top", linespacing=1.25)'),
('ax[0].set_ylim(0, 2.3)', 'ax[0].set_ylim(0, 2.45)'),
('; fig.savefig(out + "/fig_pit_test.png")', ''),
('; fig.savefig(out + "/fig_K_bootstrap.png")', ''),
('label=["Moment K, class 125 absent (%d resamples)" % (~has).sum(), "Moment K, class 125 present (%d)" % has.sum()]', 'label=["Class 125 absent", "Class 125 present"]'),
('("M1 posterior of K", K1, RUST, .93), ("M3 posterior of K", K3, NAVY, .80)', '("M1", K1, RUST, .93), ("M3", K3, NAVY, .80)'),
('"Moment K, 95% bootstrap"', 'r"Moment $\\hat{K}$"'),
('ax.set_xlabel("Credibility constant K (log scale)")', 'ax.set_xlabel(r"$K$")')], "figs")
py += """
try:
    import os; sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))); import hh_style
    rows = hh_style.audit([out + "/fig_pit_test.pdf", out + "/fig_K_bootstrap.pdf"]); print("hh_style audit:", "clean" if not any(hh_style.flagged(r) for r in rows) else "FLAGGED")
except Exception as ex: print("hh_style audit not run:", ex)
"""
io.open("credibility_report_v6.tex", "w", encoding="utf-8", newline="\n").write(tex); io.open("credibility_ds2_figs.py", "w", encoding="utf-8", newline="\n").write(py)
print("wrote credibility_report_v6.tex and credibility_ds2_figs.py v2")
