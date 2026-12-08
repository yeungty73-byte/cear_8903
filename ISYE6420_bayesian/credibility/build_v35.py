"""build_v35.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v35.tex from credibility_report_v34.tex. Text and float placement only; the notebook is not rerun.
(1) Three conclusions qualified: the insurer's implication is stated in exposure (the constants differ four- to ninefold, the weights do not); Table 8 is read after scaling to the observed total;
    the year-7 error is least near K = 4, which Section 4.1 now states. (2) Effective sample sizes added for M3 and for the PyMC refit. (3) Figures 1 and 3 are issued nearer the text that discusses them."""
import io, json, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v34.tex")
if not os.path.exists(src): stop("credibility_report_v34.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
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
def move(start, before):
    global tex
    if tex.count(start) != 1 or tex.count(before) != 1: stop("float %r or its new place %r not found once" % (start[-30:], before[:40]))
    i = tex.find(start); j = tex.find("\\end{figure*}\n", i) + len("\\end{figure*}\n"); blk = tex[i:j]; tex = tex[:i] + tex[j:]
    k = tex.find(before); tex = tex[:k] + blk + tex[k:]
c = lambda n: ("%d" % round(n)).join(["", ""]) if n < 1000 else ("%d{,}%03d" % divmod(int(round(n)), 1000))

# ---- (1a) the insurer: exposure, and the weight of class 89
T, C = N["toomuch"], N["classes"]; r3, r1 = T["K"]["moment"] / T["K"]["M3"], T["K"]["moment"] / T["K"]["M1"]
if not (3.5 < r3 < 4.5 and 8.5 < r1 < 9.5): stop("the ratios of the constants are no longer four and nine: %.2f, %.2f" % (r3, r1))
span("On these data a class's own history deserves", "under \\Mref{S96}, and the difference is decided",
     "On these data a class's own history earns half the weight at a quarter to a ninth of the payroll that the moment formula demands under the Gamma hierarchies, and at about a seventeenth under \\Mref{S96}; "
     "the weight itself changes less, from %.2f to %.2f for class 89, and the difference is decided" % (C["Z89"][0], C["Z89"][1]))

# ---- (1b) Table 8 read at the observed level
rows = [re.search(lab + r" & (\d+) & (\d+) & [^&]* & (\d+)\\\\", tex) for lab in (r"Low \(43 classes\)", r"Middle \(42\)", r"High \(43\)")]
if not all(rows): stop("the rows of Table 8 were not found")
m3, bl, ob = ([float(r.group(g)) for r in rows] for g in (1, 2, 3)); f3, fb = sum(ob) / sum(m3), sum(ob) / sum(bl)
if not (abs(m3[0] * f3 - ob[0]) < abs(bl[0] * fb - ob[0]) and abs(m3[2] * f3 - ob[2]) < abs(bl[2] * fb - ob[2])): stop("after scaling, M3 is no longer the nearer in the low and high thirds")
rep("the two differ there (\\secref{sec:infl}).}",
    "the two differ there (\\secref{sec:infl}). Since year 7 ran %.0f\\%% above every model, the columns compare only after scaling to the %s observed, whereupon \\Mref{M3} expects %.0f, %.0f and %.0f and the baseline %.0f, %.0f and %.0f.}"
    % (100 * (f3 - 1), c(sum(ob)), *[v * f3 for v in m3], *[v * fb for v in bl]))

# ---- (1c) where the year-7 error is least
if not (T["K_best"] < T["K"]["M1"] and T["err_best"] < T["err"]["M1"]): stop("the year-7 error is no longer least below the M1 constant")
rep("against 5\\% at $K=76$.", "against 5\\%% at $K=76$. The error is least near $K=%.0f$ (%.2f), below every constant that a model implies, so that one year's point error would shrink less still (\\Lref{viii}); I rely on the ordering of the constants alone." % (T["K_best"], T["err_best"]))

# ---- (2) effective sample sizes
e2, e3 = N["ess"]["M2"], N["ess"]["M3"]; old = "are %s, %s and %s (the fit of" % tuple(c(v) for v in e2)
rep(old, "are %s, %s and %s, and for $\\mu$, $\\alpha$ and $\\delta$ in \\Mref{M3} %s, %s and %s (the fit of" % (*[c(v) for v in e2], *[c(v) for v in e3]))
i = tex.find("no divergent transition, largest $\\hat R$"); j = tex.find(")", i)
if i < 0 or j < 0 or j - i > 80: stop("the PyMC diagnostics were not found")
tex = tex[:j] + ", smallest effective sample size %s" % c(N["pymc"]["ess"]) + tex[j:]

# ---- (3) floats nearer their text
move("\\begin{figure*}[!t]\\centering\n\\includegraphics[width=.96\\textwidth]{fig_K_bootstrap.pdf}", "\\subsection{How well determined is the moment estimate?}")
move("\\begin{figure*}[!t]\\centering\n\\includegraphics[width=.96\\textwidth]{fig_pit_test.pdf}", "\\lead{A test of calibration.}")
if tex.count("{") != tex.count("}") or tex.count("\\begin{figure*}") != tex.count("\\end{figure*}"): stop("braces or figures unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v35.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v35.tex written (%d characters)" % len(tex))
print("    Table 8 scaled: M3 %s, baseline %s, observed %s" % ([round(v * f3) for v in m3], [round(v * fb) for v in bl], [round(v) for v in ob]))
