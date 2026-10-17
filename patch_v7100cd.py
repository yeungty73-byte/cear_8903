#!/usr/bin/env python
r"""patch_v7100cd.py -- TeX v7.100cd (2026-10-17, CEAR v1.0.28).
(1) Four captions rebuilt as Bayesian hypothesis tests ending in the house \judgement{}: fig:femrecon, fig:dosecone,
    fig:weekend, fig:neutralslice. Common rule (stated once in tab:programme): flat prior on each contrast, normal
    approximation to its block-bootstrap or CR1 sampling distribution; accept H1 iff Pr(H1|y) >= 0.95, reject iff <= 0.05,
    otherwise unresolved; B10 = Pr(H1|y) over Pr(H0|y) at prior odds 1. Joint hypotheses use the Frechet bound
    Pr(A and B | y) >= Pr(A|y) + Pr(B|y) - 1, which needs no dependence assumption.
(2) tab:programme inserted after \label{sec:purpose}: the five links of the thesis, each as a Bayesian estimand, its evidence
    anchor and its present standing. Located by \label; captions found by brace matching; idempotent; CRLF kept."""
import sys
TEX = "hh_preliminary_analysis.tex"
RULE = r"Rule of \tabref{tab:programme}: flat prior, $\Pr(H_1\mid y)\ge0.95$ accepts, $\le0.05$ rejects."
CAP = {
"fig:femrecon": r"""(a) Post26 $-$ ctrl25 window-mean excess over Tybee for the T640 FEM and the three receptors, FEM interval shaded; descriptive, no test. (b) Each series as the point $(\hat\delta_s\mid\xi=0,\ \hat\delta_s\mid\xi=a_{\mathrm{ty}})$ with its two 95\% CR1 intervals as a cross. $H_1$: $\delta_s<0$ under both regional terms; $H_0$: not $H_1$. """ + RULE + r""" Joint mass by the Fr\'echet bound $\Pr(H_1\mid y)\ge\Pr(\delta_s^{0}<0\mid y)+\Pr(\delta_s^{\mathrm{ty}}<0\mid y)-1$. \judgement{T640: $\Pr(H_1\mid y)\ge0.968$; og: $\ge0.983$ $\Rightarrow$ $H_1$ accepted at both (quadrant III). wv: $\ge0.763$; hh: $\ge0.237$, with $\Pr(\delta^{\mathrm{ty}}_{hh}<0\mid y)=0.49$ $\Rightarrow$ unresolved. Every point lies above the diagonal $\Rightarrow$ subtracting Tybee shrinks each $|\hat\delta_s|$; the sign holds where the posterior is concentrated, and nowhere does it reverse with credibility.} \tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}""",
"fig:dosecone": r"""Each receptor--station cell as the point $(T_1,T_2)$: $T_1$ the slope of excess on the standardised dilution-weighted dose, $T_2$ the upwind$-$downwind contrast; crosses are 3-day-block 95\% intervals; colour = receptor, shape = counted station; tint = unadjusted fit, full colour = wind speed and stability class partialled, gold ring = the bearing-cone verdict. $H_{\mathrm{dose}}$: $T_1>0\wedge T_2>0$; $H_{\mathrm{clock}}$: $T_1>0$ with $T_2$ unresolved. """ + RULE + r""" \judgement{$\Pr(T_1>0\mid y)\ge0.95$ only at og--Brampton ($0.997$), og--I-516 ($0.997$) and wv--I-516 ($0.977$), and there $\Pr(T_2>0\mid y)=0.09,\ 0.26,\ 0.25$ $\Rightarrow$ $H_{\mathrm{clock}}$ at those three cells, $H_{\mathrm{dose}}$ at none. At hh--I-516, $\Pr(T_2>0\mid y)=0.002$: the contrast points away from the road. $\Rightarrow$ counted traffic shares the receptors' daily clock; no cell shows the upwind--downwind asymmetry a road plume requires.} \tabback{sec:exact}{7.5\ Local computations}""",
"fig:weekend": r"""Weekday $-$ weekend excess over Tybee, $\tilde C_s$ (month and log-wind adjusted, full colour; raw contrast as tint), against distance to the nearest counted route; whiskers are whole-week bootstrap 95\% intervals; ticks in (b) are the minimum detectable contrast. Premise: heavy-truck volume on weekends is $0.12$--$0.22$ of weekday volume at the three counted stations, a reduction set by freight schedules, not by the atmosphere. $H_1$: $\tilde C_s>0$. """ + RULE + r""" \judgement{NO$_2$: $\Pr(\tilde C_s>0\mid y)>0.9999$ at wv, hh and og ($B_{10}>10^{4}$), with $\tilde C_s$ falling from $0.62$ (0.6~km) to $0.39\times10^{15}$~molec~cm$^{-2}$ (3.4~km) $\Rightarrow$ $H_1$ accepted: the weekly freight cycle reaches all three receptors in the steep-gradient tracer. PM$_{2.5}$: $\Pr(\tilde C_s>0\mid y)=0.66,\ 0.31,\ 0.88$ $\Rightarrow$ unresolved, while $\Pr(\tilde C_s<0.5~\mu\mathrm{g\,m^{-3}}\mid y)\ge0.99$ at all three $\Rightarrow$ any weekly road increment in PM$_{2.5}$ is small. Light-duty volume also falls on weekends; the Saturday $-$ Sunday contrast is the second equation that separates the classes.} \tabback{sec:exact}{7.5\ Local computations}""",
"fig:neutralslice": r"""Neutral-stability hours: decile means of excess over Tybee against deciles of the dose index $X$; bold = month-standardised deciles with 3-day-block intervals, faded = raw deciles. Two shapes compete: a step $\Delta$ (top decile against the rest; an indicator of a source sector) and a slope $\beta$ (excess rising with $X$; a dose). $H_{\mathrm{step}}$: $\Delta>0$; $H_{\mathrm{slope}}$: $\beta>0$. """ + RULE + r""" \judgement{wv: $\Pr(\beta>0\mid y)=0.999$, $\Pr(\Delta>0\mid y)=0.89$ $\Rightarrow$ $H_{\mathrm{slope}}$ accepted, $H_{\mathrm{step}}$ unresolved. og: $0.55$ and $0.71$; hh: $0.63$ and $0.84$ $\Rightarrow$ both unresolved at both. Month standardisation removes og's apparent step ($0.59\to0.14$). With Fig.~\ref{fig:dosecone}, wv's slope belongs to the shared daily clock: excess and dose index rise together through the day without the directional signature of a plume.} \tabback{sec:exact}{7.5\ Local computations}""",
}
PROG = r"""
\begin{table*}[tp]\centering\small
\caption{Programme of inference: five links, each a Bayesian estimand. Rule for every test in this report: flat prior on the contrast, normal approximation to its block-bootstrap or CR1 sampling distribution; $\Pr(H_1\mid y)\ge0.95$ accepts $H_1$, $\le0.05$ rejects it, otherwise unresolved; $B_{10}=\frac{\Pr(H_1\mid y)}{\Pr(H_0\mid y)}$ at prior odds 1, graded on the Kass--Raftery scale; joint hypotheses take the Fr\'echet lower bound. \tabback{sec:purpose}{0\ Purpose}}\label{tab:programme}
\begin{tabular}{@{}p{0.17\textwidth}p{0.27\textwidth}p{0.22\textwidth}p{0.28\textwidth}@{}}
\hline
Link & Bayesian estimand & Evidence & Standing \\ \hline
L1 Routes $\leftrightarrow$ receptor air (wind sector, storm and fog removal, line-source dilution, non-separable space--time covariance) & $\Pr(T_1>0\wedge T_2>0\mid y)$ per cell; $\Pr(\tilde C_s>0\mid y)$ per tracer; dynamic model averaging over traffic regressors & Fig.~\ref{fig:dosecone}, Fig.~\ref{fig:weekend}, \tabref{tab:covfit}, \tabref{tab:coincidetest} & PM$_{2.5}$: no plume detectable at 0.6--3.4~km. NO$_2$: weekly freight cycle, $\Pr>0.9999$ at all three receptors. \\
L2 Traffic invariance at the connectors & $B_{10}$ of the multiregression dynamic model with against without a level shift at $\tau$ & Fig.~\ref{fig:mdmbf}, Fig.~\ref{fig:networkprofile}, \tabref{tab:openings} & On record; to be restated as $B_{10}$ with this rule. \\
L3 Route and appointment choice explaining L2 & Hierarchical multinomial logit of route choice on carrier gain $(\Delta t,\Delta\sigma)$, random effect by carrier & carrier-gain derivation panel; \tabref{tab:pending} & Formulated, not estimated: needs route-level truck speeds and gate times. \\
L4 HOLC grade $\to$ exposure $\to$ health in the four communities & BYM2 areal model with spatial+ deconfounding; posterior of the grade contrast & \tabref{tab:health}; perimeters by street & Descriptive only; awaiting street-level perimeters. \\
L5 Municipal measures with joint gain for carriers, drivers, residents & Measure $m$ admissible $:\Longleftrightarrow \Pr(\Delta U_g(m)>0\ \forall g\mid y)\ge0.95$ (Bayesian decision rule) & \tabref{tab:measures}, \tabref{tab:remedy} & No measure admissible while \stmtref{S4} is open; L1's NO$_2$ result points to timing measures (gate hours, appointments). \\ \hline
\end{tabular}
\end{table*}
"""
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    raise ValueError("unbalanced braces")
def env_of(t, label):
    k = t.find(r"\label{%s}" % label)
    if k < 0: return None
    b = max(t.rfind(r"\begin{figure}", 0, k), t.rfind(r"\begin{figure*}", 0, k))
    star = t.startswith(r"\begin{figure*}", b); end_tok = r"\end{figure*}" if star else r"\end{figure}"
    return b, t.find(end_tok, k) + len(end_tok)
def set_caption(t, label, cap):
    r = env_of(t, label)
    if r is None: return t, f"SKIP {label}: label not found"
    b, e = r; env = t[b:e]
    if cap[:80] in env: return t, f"{label}: already"
    c = env.find(r"\caption{")
    if c < 0: return t, f"SKIP {label}: no caption"
    o = c + len(r"\caption"); z = match_brace(env, o); tail = env[z + 1:]
    lab = r"\label{%s}" % label; new = env[:o] + "{" + cap + "}" + ("" if lab in tail else lab) + tail
    return t[:b] + new + t[e:], f"{label}: caption replaced"
def insert_programme(t):
    if r"\label{tab:programme}" in t: return t, "tab:programme: already"
    k = t.find(r"\label{sec:purpose}")
    if k < 0: return t, "SKIP tab:programme: sec:purpose not found"
    e = t.find("\n", k) + 1; return t[:e] + PROG + t[e:], "tab:programme inserted after sec:purpose"
def apply(t):
    log = []
    for lab, cap in CAP.items():
        t, m = set_caption(t, lab, cap); log.append(m)
    t, m = insert_programme(t); log.append(m); return t, log
def selftest():
    fx = ("\\section*{0 --- Purpose}\\label{sec:purpose}\nbody\n"
          + "".join("\\begin{figure*}[tp]\\includegraphics{x.pdf}\\caption{old {n} \\judgement{old}}\\label{%s}\\end{figure*}\n" % l for l in CAP))
    t, log = apply(fx); assert all(("replaced" in m) or ("inserted" in m) for m in log), log
    assert all(t.count("\\label{%s}" % l) == 1 for l in CAP) and t.count("\\judgement{") == 4 and "/" not in "".join(CAP.values())
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    print("selftest ok: 4 Bayesian captions with \\judgement, tab:programme after sec:purpose, no slash, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
