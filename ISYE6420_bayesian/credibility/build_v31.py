"""build_v31.py -- run inside ISYE6420_bayesian/credibility. Builds credibility_report_v31.tex from credibility_report_v30.tex. Text only; no number changes.
(1) One word for one thing: a "bin" is one of the J equal intervals of the transform, indexed q, and the "bar" is what Figure 3 draws over it, of height H_q (h stays the leverage of Section 2,
    b the coefficients of extension (b), and the interval marks of Figure 1 are no longer called bars).
(2) Sentences of 4.1, 6 and 7 compounded more tightly, with every figure and citation kept. (3) Font shrink 40 -> 46 thousandths."""
import io, os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
def stop(msg): sys.exit("ABORT, nothing written: " + msg)
src = os.path.join(d, "credibility_report_v30.tex")
if not os.path.exists(src): stop("credibility_report_v30.tex not found")
tex = io.open(src, encoding="utf-8").read().replace("\r\n", "\n"); n0 = len(tex)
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
def region(a, b, f):
    global tex
    if tex.count(a) != 1: stop("expected 1 of %r, found %d" % (a[:70], tex.count(a)))
    i = tex.find(a); j = tex.find(b, i)
    if j < 0: stop("end of region %r not found" % b[:70])
    tex = tex[:i] + f(tex[i:j]) + tex[j:]
nums = lambda s: sorted(re.findall(r"\d+(?:\{,\}\d+)*(?:\.\d+)?", s))
def same_numbers(a, b, new):
    i = tex.find(a); j = tex.find(b, i)
    if i < 0 or j < 0: stop("span %r not found" % a[:60])
    old = tex[i:j + len(b)]
    if set(nums(old)) - set(nums(new)) - {"10", "9"}: stop("rewrite of %r would drop the numbers %s" % (a[:40], sorted(set(nums(old)) - set(nums(new)))))
    for c in set(re.findall(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}", old)) - set(re.findall(r"\\cite(?:\[[^\]]*\])?\{[^}]*\}", new)): stop("rewrite of %r would drop %s" % (a[:40], c))
    span(a, b, new)

# ---- (3) microtype
rep("stretch=15,shrink=40}\n% tighter", "stretch=15,shrink=46}\n% tighter")

# ---- (2) Section 4.1
same_numbers("\\lead{What the deletion measures.}", "persistent signal of class 89.",
    "\\lead{What the deletion measures.} No cell with positive payroll is removed from any posterior in this report: the deletions of (a)--(c) and the truncation of \\tabref{tab:trim} measure, in Cook's sense, "
    "the influence of an observation upon an estimate \\cite[p.~15]{cook1977}, here the moment estimate alone, and every hierarchy is fitted to all 767 cells, because to drop the cell would require what Klugman asks of an outlier, "
    "``a logical explanation'' \\cite[p.~137]{klugman1992}, which a source that withholds the state and the years cannot supply. The influence is a factor of 2.3 in $\\hat K$ against 3\\% in the \\Mref{M3} constant because $\\hat\\sigma^2$ sums squared deviations, "
    "so that the weight of a cell grows without bound as the square of its deviation, whereas a negative binomial log-density is linear in a large count. "
    "K\\\"unsch identified the mechanism, excess claims that ``inflate the variance of the claims within a contract and thus lead to a small credibility factor'' \\cite[p.~33]{kunsch1992}, "
    "and B\\\"uhlmann and Gisler trace it to the quadratic loss from which $\\sigma^2$ is built \\cite[\\S5.1]{bg2005}.\n\n"
    "\\lead{What the lost weight costs.} Outliers, write Gisler and Reinhard, ``cause a substantial reduction of the credibility weights'', so that risks without them are ``smoothed too much towards the overall mean'' \\cite[p.~119]{gr1993}, "
    "where I take ``too much'' to mean more than the withheld year rewards: with $K$ free in \\eqnref{eq:cred}, the year-7 error (\\Mref{OMPS}) rises without interruption from 12.44 at $K=35$ through 12.81 at 76, 13.18 at Klugman's 111 "
    "and 13.71 once the cell is capped (\\tabref{tab:trim}) to 15.55 at 313.6, and the year-7 rates lie 10\\% further from $\\mu$ than the baseline predicts, against 5\\% at $K=76$.\n\n"
    "\\lead{Where the constant decides.} The 2.7 between the baseline and $K=76$ lies where credibility has work to do: when exposure is large or small "
    "``the credibility factor will be one or zero, regardless of how the problem is approached'', so that the ``interesting cases'' are the classes ``a long way from the middle'' with ``a moderate exposure'' \\cite[p.~134]{klugman1992}, "
    "and here only 18 of the 128 test classes are quoted a year-7 count that the two constants set a claim or more apart, which carry 2.5 of the 2.7 and in 13 of which $K=76$ is the closer. "
    "Class 89 is the extreme of that kind: its rate lay between 0.27 and 0.62 in each of six years, about 11 times $\\mu$, which is the persistent difference that a class rate exists to price, "
    "yet the baseline grants its history a weight of 0.66 where $K=76$ grants 0.89, and it alone supplies 2.2 of the 2.7 (12.26 against 11.76 without it). "
    "Class 125 is its opposite, for it shows a single excursion on a six-year payroll of 86, and it is that excursion which, through $\\hat\\sigma^2$, fixes the weight that the moment formula allows to the persistent signal of class 89.")

# ---- (1)+(2) Section 6: bins, bars, and the test
same_numbers("\\lead{A test of calibration.}", "none of their bars leaves that band.",
    "\\lead{A test of calibration.} If a forecast is calibrated, its probability integral transform is uniform, so that its histogram over $J$ equal bins of $[0,1]$ has expected height 1 in every bin. "
    "I take $J=10$: Czado, Gneiting and Held, who proposed the non-randomised histogram, state that ``principled guidelines \\ldots\\ remain to be developed'' and that ``$J=10$ or $J=20$ are typical choices'' \\cite[p.~1255]{czado2009}, "
    "and with the $N=128$ test classes of \\secref{sec:data} ten bins expect $E_q=\\frac{N}{J}=12.8$ classes each where twenty would expect 6.4. The distance of the histogram from flat is the Pearson statistic "
    "$X^2=\\sum_q\\frac{(O_q-E_q)^2}{E_q}=\\frac{N}{J}\\sum_q(H_q-1)^2$, in which bin $q$ holds $O_q=E_qH_q$ classes and \\figref{fig:pit} draws it as a bar of height $H_q$. "
    "The reference for $X^2$ is not chi-square on nine degrees of freedom, which would be too lenient, because the non-randomised transform spreads one observation over several bins and the classes share the posterior draw of the hyperparameters; "
    "I therefore draw 2{,}000 year-7 data sets from each forecast itself and recompute the histogram on each, which gives the posterior predictive $p$-value of Gelman, Meng and Stern \\cite[eq.~(5), p.~738]{gms1996} "
    "and a mean of $X^2$ of about 5 where chi-square would put 9. On that reference the baseline is rejected ($X^2=23.6$, $p<0.001$), and so is \\Mref{M1} ($17.3$, $p=0.001$), each with its final bin outside the simultaneous band of \\figref{fig:pit}; "
    "\\Mref{M2} and \\Mref{M3} are not rejected ($6.0$, $p=0.36$; $7.7$, $p=0.20$), and every bin of theirs lies inside that band.")
same_numbers("\\lead{Reading the bars.}", "the level of one high year.",
    "\\lead{Reading the histogram.} Because $X^2$ measures the distance from flat without regard to direction, the caption of \\figref{fig:pit} measures the direction as well. "
    "The histogram of the baseline is a U, so that the baseline is underdispersed; that of \\Mref{M1} keeps only the upper arm of the U, which is what too narrow a law shows in a year that ran high; "
    "and under \\Mref{M2} and \\Mref{M3} the U is gone, so that the dispersion parameter has removed it. What remains under both is a tilt toward the upper half, which neither reference rejects "
    "and whose direction agrees with the year-7 total, which every model places below the 2{,}139 observed (\\tabref{tab:port}, \\Lref{i}): "
    "the negative binomial hierarchies have the spread right, and what they missed is the level of one high year.")
def cap(s):
    for a, b in (("Behind each bar, the dark band", "Behind the bar of each bin, the dark band"), ("A hatched bar lies outside the pale band.", "A hatched bar marks a bin outside the pale band."),
                 ("histograms for year 7 \\cite{czado2009}", "histograms for year 7 over ten equal bins of $[0,1]$ \\cite{czado2009}")):
        if s.count(a) != 1: stop("caption of Figure 3: expected 1 of %r" % a)
        s = s.replace(a, b)
    keep = s.count("bar of each bin") + s.count("A hatched bar")
    s = re.sub(r"(?<![\\A-Za-z])bar(s?)\b(?! of each bin| marks a bin)", r"bin\1", s)
    if len(re.findall(r"(?<![\\A-Za-z])bars?\b", s)) != keep: stop("caption of Figure 3: a bar was left unnamed")
    return s
region("\\caption{\\textbf{Object.} Non-randomised", "\\label{fig:pit}", cap)
rep("bars mark 95\\% intervals,", "line segments mark 95\\% intervals,")
left = re.findall(r".{40}(?<![\\A-Za-z])bars?\b.{30}", tex.replace("\n", " "))
left = [s for s in left if "bar of each bin" not in s and "hatched bar" not in s and "as a bar of height" not in s]
if left or re.search(r"[OEhH]_b|\\sum_b|bin \$b\$|bar \$b\$", tex): stop("an unnamed bar or the index b survives: %s" % left)

# ---- (2) Section 7
rep("once the extreme cell is set aside, the estimates", "once it is set aside the estimates")
rep("; it is the scoring of the whole distribution that changes the ranking.", ", and only the scoring of the whole distribution changes the ranking.")
rep("The opening question asked how much weight a class's own history deserves, and the answer on these data is four to nine times more than", "On these data a class's own history deserves four to nine times more weight than")
span("and a forecast that passes is thereby shown", "the true law", "so that a pass establishes consistency with year 7 and leaves the truth of the law open")
if tex.count("{") != tex.count("}"): stop("braces unbalanced after edits")
io.open(os.path.join(d, "credibility_report_v31.tex"), "w", encoding="utf-8", newline="\n").write(tex)
print("OK: credibility_report_v31.tex written (%d characters, %d fewer than v30)" % (len(tex), n0 - len(tex)))
