"""build_v29.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v29.tex from credibility_report_v28.tex. Text only; no number changes.
(1) Running head: every page now names the first section or subsection that begins on it, or else the one that continues (sections used to blank the head).
(2) Prose: the passages added since v24 are recomposed into whole sentences (no verbless lists, no participial tails, no spliced clauses); the argument of 4.1(c) leaves the result box
    and is set out as three headed paragraphs, and what was said twice is said once."""
import io, json, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v28.tex")
if not os.path.exists(src): stop("credibility_report_v28.tex not found")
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

# ---- (1) running head
rep("\\AtBeginDocument{\\color{ink}}", "\\AtBeginDocument{\\color{ink}}\n\\renewcommand{\\sectionmark}[1]{\\markright{\\thesection\\ #1}}\\renewcommand{\\subsectionmark}[1]{\\markright{\\thesubsection\\ #1}}")
tex, n = re.subn(r"(\\section\{[^}]*\}\\label\{[^}]*\})\\markright\{[^}]*\}", r"\1", tex)
if n != 7: stop("expected 7 section marks, found %d" % n)

# ---- (2) prose
span("Following Klugman, years 1--6 form the training set", "and two more (4 and 54) report none in year 7.",
    "Following Klugman, I fit to years 1--6 and withhold year 7. Because classes 7, 18 and 128 report no payroll in any year and so contribute nothing to any likelihood, the training set holds 767 class-years in 130 classes, "
    "which is the count that Klugman reaches by summing ``over the 130 (of 133) classes for which $P_i>0$'' \\cite[pp.~125--126]{klugman1992} and Scollnik by omitting ``those cases with zero exposure'' \\cite[p.~142]{scollnik1996}; "
    "and because classes 4 and 54 report none in year 7, the test set holds $N=128$ classes, which reported 2{,}139 claims on a payroll of 89{,}337.")

span("\\textbf{(c) Deleting one cell.}", "offers none.\n\\end{resultbox}",
    "\\textbf{(c) Deleting one cell.} Class 125 contributes 56\\% of the sum behind $\\hat\\sigma^2$, nearly all of it in year 6; without that single class-year, $\\hat\\sigma^2$ falls to 0.0873 and $\\hat K$ to 135.6, "
    "whereas the hierarchies scarcely respond to the same deletion: $\\phi$ moves from 21.9 to 23.0 and the \\Mref{M3} constant from 75.8 to 73.6 $[51.8,100.4]$, and neither test log score moves by as much as 0.6.\n\\end{resultbox}\n"
    "\\lead{A diagnostic, not an exclusion.} No cell with positive payroll is removed from any posterior that this report presents: the deletions of (a)--(c) and the truncation of \\tabref{tab:trim} measure, in Cook's sense, "
    "the influence of an observation upon an estimate \\cite[p.~15]{cook1977}, which is here the moment estimate alone, and every hierarchy is fitted to all 767 cells, because to drop the cell would require what Klugman asks of an outlier, "
    "``a logical explanation'' \\cite[p.~137]{klugman1992}, and a source that withholds the state and the years offers none. The influence is a factor of 2.3 in $\\hat K$ against 3\\% in the \\Mref{M3} constant because $\\hat\\sigma^2$ is a sum of squared deviations, "
    "in which the weight of a cell grows with the square of its deviation and without bound, whereas the same cell enters a negative binomial likelihood through a log-density that is linear in a large count. "
    "K\\\"unsch identified the mechanism when he wrote that excess claims ``inflate the variance of the claims within a contract and thus lead to a small credibility factor'' \\cite[p.~33]{kunsch1992}, "
    "and B\\\"uhlmann and Gisler trace it to the quadratic loss from which $\\sigma^2$ is built \\cite[\\S5.1]{bg2005}.\n\n"
    "\\lead{What the lost weight costs.} Gisler and Reinhard describe the cost: outliers ``cause a substantial reduction of the credibility weights'', so that risks without them are ``smoothed too much towards the overall mean'' \\cite[p.~119]{gr1993}, "
    "and I take ``too much'' to mean more than the withheld year rewards. With $K$ left free in \\eqnref{eq:cred}, the year-7 error (\\Mref{OMPS}) rises without interruption from 12.44 at $K=35$ through 12.81 at 76, 13.18 at Klugman's 111 "
    "and 13.71 once the cell is capped (\\tabref{tab:trim}) to 15.55 at 313.6, and the year-7 rates lie 10\\% further from $\\mu$ than the baseline predicts, against 5\\% at $K=76$.\n\n"
    "\\lead{Where the constant decides.} The 2.7 that separates the baseline from $K=76$ lies where credibility has work to do. Klugman observes that when exposure is large or small "
    "``the credibility factor will be one or zero, regardless of how the problem is approached'', so that the ``interesting cases'' are the classes ``a long way from the middle'' with ``a moderate exposure'' \\cite[p.~134]{klugman1992}; "
    "and on these data only 18 of the 128 test classes are quoted a year-7 count that the two constants set a claim or more apart, which together carry 2.5 of the 2.7 and in 13 of which $K=76$ is the closer. "
    "Class 89 is the extreme of that kind, and class 125 is its opposite. The rate of class 89 lay between 0.27 and 0.62 in each of six years, about 11 times $\\mu$, which is the persistent difference that a class rate exists to price; "
    "yet the baseline grants its history a weight of 0.66 where $K=76$ grants 0.89, and the class alone supplies 2.2 of the 2.7 (without it the two errors are 12.26 and 11.76). "
    "Class 125, by contrast, shows a single excursion on a six-year payroll of 86, and it is that excursion which, through $\\hat\\sigma^2$, fixes the weight that the moment formula allows to the persistent signal of class 89.")
span("K\\\"unsch identified the mechanism when he wrote that excess claims ``inflate the variance of the claims within a contract and thus lead to a small credibility factor'' \\cite[p.~33]{kunsch1992}, and B\\\"uhlmann and Gisler trace it to the quadratic loss from which $\\sigma^2$ is built \\cite[\\S5.1]{bg2005}. The remedy that they and Gisler and Reinhard propose",
     "The remedy that they and Gisler and Reinhard propose", "The remedy that B\\\"uhlmann and Gisler, and Gisler and Reinhard, propose")
if tex.count("K\\\"unsch identified the mechanism") != 1: stop("the K\\\"unsch sentence should now occur once")

rep("bars are 95\\% intervals, rings medians, the diamond the estimate on the data, and the triangle Klugman's posterior constant of 111.34",
    "bars mark 95\\% intervals, rings mark medians, the diamond marks the estimate on the data, and the triangle marks Klugman's posterior constant of 111.34")
rep("and because counts are discrete, whence the ``ambiguities in specifying prediction intervals'' \\cite[\\S2.3]{czado2009}, that range lies above the nominal 115.2 (\\figref{fig:shrink}B).",
    "and because counts are discrete that range lies above the nominal 115.2 (\\figref{fig:shrink}B), which is an instance of the ``ambiguities in specifying prediction intervals'' that Czado, Gneiting and Held find in forecasts of counts \\cite[\\S2.3]{czado2009}.")

pv = lambda p: "$p<0.001$" if round(p, 3) < .001 else "$p=%.3f$" % p if p < .0995 else "$p=%.2f$" % p
B, M1, M2, M3 = (S[k] for k in ("Baseline", "M1", "M2", "M3"))
if not (B["ends_p"] < .05 and M1["ends_p"] < .05 and M2["ends_p"] >= .05 and M3["ends_p"] >= .05 and M2["upper_p"] >= .05 and M3["upper_p"] >= .05 and M2["upper"] > .5 and M3["upper"] > .5):
    stop("the reading of Figure 3 has changed and the paragraph must be rewritten: %s" % S)
span("\\lead{A test of calibration.}", "the spread is right and the year was high.",
    "\\lead{A test of calibration.} If a forecast is calibrated, its probability integral transform is uniform, and each of the $J$ bars of its histogram has expected height 1. I use $J=10$ equally spaced bars: "
    "Czado, Gneiting and Held, who proposed the non-randomised histogram, state that ``principled guidelines \\ldots\\ remain to be developed'' and that ``$J=10$ or $J=20$ are typical choices'' \\cite[p.~1255]{czado2009}, "
    "and with the $N=128$ test classes of \\secref{sec:data} ten bars expect $E_b=\\frac{N}{J}=12.8$ classes each, where twenty would expect 6.4. The distance of a histogram from flat is the Pearson statistic "
    "$X^2=\\sum_b\\frac{(O_b-E_b)^2}{E_b}=\\frac{N}{J}\\sum_b(h_b-1)^2$, in which $O_b=E_bh_b$ is the number of classes that bar $b$ of \\figref{fig:pit} holds at height $h_b$. "
    "Its sampling distribution is not chi-square on nine degrees of freedom, because the non-randomised transform spreads a single observation over several bars and because the classes share the posterior draw of the hyperparameters, "
    "and that reference would be too lenient. I therefore obtain the exact reference by drawing 2{,}000 year-7 data sets from each forecast itself and recomputing the histogram on every draw, "
    "which gives the posterior predictive $p$-value of Gelman, Meng and Stern \\cite[eq.~(5), p.~738]{gms1996} and under which the mean of $X^2$ is about 5, and not 9. "
    "On that reference the baseline is rejected ($X^2=23.6$, $p<0.001$), and so is \\Mref{M1} ($17.3$, $p=0.001$), in each case with the final bar outside the simultaneous band of \\figref{fig:pit}; "
    "\\Mref{M2} and \\Mref{M3} are not rejected ($6.0$, $p=0.36$; $7.7$, $p=0.20$), and none of their bars leaves that band.\n\n"
    "\\lead{Reading the bars.} Because $X^2$ measures how far a histogram lies from flat and not in which direction, and because the direction is the diagnosis "
    "(a U marks an underdispersed forecast, a hump an overdispersed one, and a skew a biased centre \\cite[p.~1255]{czado2009}), I summarise each panel by two numbers, the sum of its two end bars and the share of the transform that lies above one half, "
    "and I refer each number to the same 2{,}000 data sets, over which the two average about %.1f and %.2f and from which $p$ is the share of data sets at or above the observed value. "
    "The end bars of the baseline sum to %.2f (%s), so that its histogram is a U. Those of \\Mref{M1} stand at %.2f and %.2f (%s), so that only the upper arm of the U is present, which is what a law that is too narrow shows in a year that ran high. "
    "Under \\Mref{M2} and \\Mref{M3} the sums fall to %.2f and %.2f (%s and %s), and the dispersion parameter has therefore removed the U. What remains under both is a tilt, since %.2f and %.2f of the transform lie above one half; "
    "neither reference rejects it (%s and %s), and its direction agrees with the year-7 total, which every model places below the 2{,}139 observed (\\tabref{tab:port}, \\Lref{i}). "
    "I conclude that the negative binomial hierarchies have the spread right, and that what they missed is the level of one high year."
    % (M3["ends_ref"], M3["upper_ref"], B["ends"], pv(B["ends_p"]), M1["first"], M1["last"], pv(M1["ends_p"]), M2["ends"], M3["ends"], pv(M2["ends_p"]), pv(M3["ends_p"]), M2["upper"], M3["upper"], pv(M2["upper_p"]), pv(M3["upper_p"])))

rep("Margin: 99.5th percentile of the portfolio total minus its mean. Tail pr.: probability of a total of at least the 2{,}139 observed. Calib.~$p$: the test of \\figref{fig:pit}.",
    "The margin is the 99.5th percentile of the portfolio total less its mean, the tail probability is that of a total of at least the 2{,}139 observed, and the calibration $p$ is that of the test of \\figref{fig:pit}.")
rep("(b) Larger classes have lower rates, $a_1=-0.34$ $[-0.54,-0.15]$, whereas the shape does not depend on payroll, $b_1=0.12$ $[-0.20,0.40]$; the test score is unchanged.",
    "(b) Larger classes have lower rates ($a_1=-0.34$ $[-0.54,-0.15]$), whereas the shape does not depend on payroll ($b_1=0.12$ $[-0.20,0.40]$), and the test score is unchanged.")
rep("(d) The dispersion does differ by class: $\\omega=0.98$ $[0.61,1.42]$, or $0.68$ $[0.35,1.00]$ under half-normal$(0.25)$, so that four-fifths of the classes have $\\delta_i$ between 0.38 and 1.14, with little relation to payroll (correlation of $\\log\\delta_i$ with $x_i$, 0.16).",
    "(d) The dispersion does differ by class, for $\\omega=0.98$ $[0.61,1.42]$ (and $0.68$ $[0.35,1.00]$ under half-normal$(0.25)$), so that four-fifths of the classes have $\\delta_i$ between 0.38 and 1.14; but it bears little relation to payroll, since the correlation of $\\log\\delta_i$ with $x_i$ is 0.16.")
rep("only \\Mref{M3} passes, \\Mref{M2} falling short of its range by 2.", "only \\Mref{M3} passes, for \\Mref{M2} falls short of its range by 2.")
rep("four to nine times more than the moment formula allows under the Gamma hierarchies, a difference that is decided in the 18 classes of moderate exposure and distant rate (\\secref{sec:infl}), and about 17 times more under \\Mref{S96}.",
    "four to nine times more than the moment formula allows under the Gamma hierarchies and about 17 times more under \\Mref{S96}, and the difference is decided in the 18 classes of moderate exposure and distant rate (\\secref{sec:infl}).")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v29.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v29.tex written (%d characters)" % len(tex))
