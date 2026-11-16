"""build_v32.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v32.tex from credibility_report_v31.tex, after patch_v32.py and the notebook have redrawn Figure 3.
(1) Figure 3 prints its three tests in each panel; its caption defines them; the text keeps the formulation and the decision, in one paragraph where there were two.
(2) Two sentences rebuilt with the condition leading (the floor on delta_i; Q2)."""
import io, json, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v31.tex")
if not os.path.exists(src): stop("credibility_report_v31.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n"); n0 = len(tex)
N = json.load(open(os.path.join(d, "fig_v20_numbers.json")))
if N.get("pit_drawn") != "v32": stop("Figure 3 has not been redrawn (run patch_v32.py and the notebook first)")
S, X = N["pit_shape"], N["pit"]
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
ok = (all(X[k]["p"] < .05 and S[k]["ends_p"] < .05 for k in ("Baseline", "M1")) and all(X[k]["p"] >= .05 and S[k]["ends_p"] >= .05 and S[k]["upper_p"] >= .05 and S[k]["upper"] > .5 and not X[k]["outside"] for k in ("M2", "M3"))
      and S["M1"]["last"] > S["M1"]["first"])
if not ok: stop("the reading of Figure 3 has changed and the text must be rewritten: %s | %s" % (S, {k: (v["x2"], v["p"], v["outside"]) for k, v in X.items()}))

span("\\lead{Reading the histogram.}", "the level of one high year.", "")
span("\\lead{A test of calibration.}", "every bin of theirs lies inside that band.",
    "\\lead{A test of calibration.} If a forecast is calibrated, its probability integral transform $u$ is uniform, so that its histogram over $J$ equal bins of $[0,1]$ has expected height 1 in every bin. "
    "I take $J=10$: Czado, Gneiting and Held, who proposed the non-randomised histogram, state that ``principled guidelines \\ldots\\ remain to be developed'' and that ``$J=10$ or $J=20$ are typical choices'' \\cite[p.~1255]{czado2009}, "
    "and with the $N=128$ test classes of \\secref{sec:data} ten bins expect $E_q=\\frac{N}{J}=12.8$ classes each where twenty would expect 6.4. The distance of the histogram from flat is the Pearson statistic "
    "$X^2=\\sum_q\\frac{(O_q-E_q)^2}{E_q}=\\frac{N}{J}\\sum_q(H_q-1)^2$, in which bin $q$ holds $O_q=E_qH_q$ classes and \\figref{fig:pit} draws it as a bar of height $H_q$; "
    "and because that distance is blind to direction, I add the two statistics of shape that the caption of \\figref{fig:pit} defines. "
    "Only by simulation is the reference for any of the three exact, since the non-randomised transform spreads one observation over several bins and the classes share the posterior draw of the hyperparameters, "
    "so that the chi-square law on nine degrees of freedom would be too lenient (its mean is 9, the simulated mean of $X^2$ about 5); I therefore draw 2{,}000 year-7 data sets from each forecast itself and recompute the histogram on each, "
    "which gives the posterior predictive $p$-value of Gelman, Meng and Stern \\cite[eq.~(5), p.~738]{gms1996}. "
    "On that reference \\figref{fig:pit} rejects the baseline, whose histogram is a U, and \\Mref{M1}, which keeps the upper arm of the U as too narrow a law must in a year that ran high; "
    "and it retains \\Mref{M2} and \\Mref{M3}, under which the dispersion parameter has removed the U and left a tilt that neither reference rejects and that points the way of the year-7 total, "
    "which every model places below the 2{,}139 observed (\\tabref{tab:port}, \\Lref{i}). I hold, accordingly, that the negative binomial hierarchies have the spread right and missed only the level of one high year.")
span("\\textbf{Shape.}", " \\figback{sec:eval}{\\S6}}\\label{fig:pit}",
    "\\textbf{Printed.} Above each panel stand $X^2$; the sum $H_1+H_{10}$ of the two end bars, which a U (underdispersion) raises above %.1f and a hump (overdispersion) lowers; and the share $P(u>\\frac{1}{2})$ of the transform above one half, "
    "which a biased centre moves from %.2f \\cite[p.~1255]{czado2009}. Each carries its $p$, the share of the 2{,}000 data sets at or above it, in crimson when $p<0.05$. "
    "\\takeaway{The baseline is a U and \\Mref{M1} its upper arm, and each is rejected on $X^2$ and on its end bars; \\Mref{M2} and \\Mref{M3} keep every bin inside the pale band and tilt upward without rejection, "
    "so that the dispersion parameter converts a rejected forecast into an accepted one.} \\figback{sec:eval}{\\S6}}\\label{fig:pit}" % (S["M3"]["ends_ref"], S["M3"]["upper_ref"]))
rep("or when the printed $p$, which is the share of simulated data sets whose $X^2$ is at least the observed one, falls below 0.05.", "or when the $p$ of $X^2$ falls below 0.05.")
rep("The sampler floors $\\delta_i$ at $10^{-6}$, below which the count is Poisson to working precision and the log-density loses its accuracy; without the floor the chains did not converge.",
    "Only with $\\delta_i$ floored at $10^{-6}$ did the chains converge, since below it the count is Poisson to working precision and the log-density loses its accuracy.")
rep("and, once it is set aside the estimates", "and once it is set aside the estimates")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v32.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v32.tex written (%d characters, %d fewer than v31)" % (len(tex), n0 - len(tex)))
