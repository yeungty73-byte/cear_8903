#!/usr/bin/env python
r"""patch_v7100ck.py -- TeX v7.100ck (2026-10-17, CEAR v1.0.29): screen parity across tracers in Sec. 8.
Inserts tab:parity and its derivation panel immediately after the derivation panel that follows tab:aggaudit; adds bibitem gneiting2002
if absent; appends a changelog line after the last '% v7.100' comment. Located by label and environment; idempotent; CRLF kept.
Usage: python patch_v7100ck.py [selftest]"""
import sys, re
TEX = "hh_preliminary_analysis.tex"
TAB = r"""\begin{table*}[tp]\centering\scriptsize\caption{Screen parity: the distribution, season, dependence and space--time screens that the PM$_{2.5}$ anomaly passed in \S5, applied unchanged to hourly SO$_2$ and to daily heavy-truck counts (FHWA classes 8--13) at the three counted stations, with the trend of the daily anomaly and its approximate posterior. \textsc{Comparison.} PM$_{2.5}$ at hh and SO$_2$ at 1002 reproduce the dependence lengths of \tabref{tab:acf} and of the aggregation panel, so the screen is calibrated before it is trusted on the trucks. \textsc{Rule.} $\Pr(b<0\mid y)\ge0.95\Rightarrow$ decline, $\le0.05\Rightarrow$ rise, otherwise unresolved; a year enters a trend only when every month holds $\ge75\%$ of its days. \judgement{Heavy volume rises at 510129 with $\Pr(b<0\mid y)=0.001$ while it falls at 510107 with $\Pr(b<0\mid y)>0.999$, and the weekday cycle explains 0.70--0.86 of truck variance at all three stations $\Rightarrow$ freight is reallocated between routes, not removed, which is the invariance that L2 and L3 must explain.} \tabback{sec:admissible}{8\ What the Evidence Lets Us Say}}\label{tab:parity}
\stripesx\setlength\tabcolsep{3pt}\begin{tabular}{@{}llrrlrrrll@{}}\toprule
\headrow tracer & site & $n$ & skew (log) & fit & $\eta^2_{\mathrm{month}}$ & $\eta^2_{\mathrm{sub}}$ & $L^\ast$ & slope $b$ [95\%] & $\Pr(b<0\mid y)$\\\midrule
PM$_{2.5}$, h & hh & 8{,}245 & 2.55 ($-1.52$) & gamma & 0.147 & 0.006 & 55~h & --- & ---\\
 & og & 20{,}130 & 3.16 ($-1.26$) & gamma & 0.059 & 0.014 & 79~h & $-0.35$ [$-0.93$, $0.23$] & 0.88\\
 & wv & 18{,}062 & 2.73 ($-1.50$) & gamma & 0.057 & 0.012 & 83~h & $-0.74$ [$-1.27$, $-0.21$] & 0.997\\
 & ty & 20{,}403 & 5.56 ($-0.59$) & lognormal & 0.054 & 0.011 & 78~h & $-0.22$ [$-0.73$, $0.30$] & 0.80\\
SO$_2$, h & 1002 & 22{,}383 & 9.81 ($-0.37$) & lognormal & 0.032 & 0.024 & 33~h & $-0.60$ [$-0.71$, $-0.49$] & $>0.999$\\
 & 0021 & 22{,}438 & 5.84 ($-0.65$) & gamma & 0.047 & 0.029 & $>240$~h & $-0.52$ [$-0.58$, $-0.47$]$^{\dagger}$ & $>0.999^{\dagger}$\\
heavy, d & 510107 & 993 & $-0.45$ & normal & 0.043 & 0.775 & 21~d & $-15.0$ [$-24.1$, $-9.1$] & $>0.999$\\
 & 510129 & 956 & $-0.73$ & normal & 0.007 & 0.864 & 3~d & $+134.9$ [$44.8$, $217.6$] & 0.001\\
 & 510649 & 982 & $-0.19$ & normal & 0.024 & 0.703 & 10~d & $-2.3$ [$-11.4$, $7.8$] & 0.68\\\bottomrule
\multicolumn{10}{@{}p{.96\textwidth}@{}}{Units of $b$: $\mu$g\,m$^{-3}$, ppb and vehicles\,d$^{-1}$ per year. $\eta^2_{\mathrm{sub}}$: hour-of-day share (hourly tracers), day-of-week share (counts). $L^\ast$: first lag with $\rho<0.1$; the interval resamples blocks of $\lceil\frac{L^\ast}{24}\rceil$ days. $\Pr(b<0\mid y)$: normal approximation to the block-bootstrap distribution under a flat prior. $^{\dagger}$0021: $L^\ast$ exceeds the 240~h search and 24\% of hours are $\le0$, so its 3-day blocks are too short and the row is descriptive. hh has fewer than 400 days, so no trend.}\end{tabular}\end{table*}
\begin{derivation}{Screen parity: which unit, block and likelihood each tracer admits}
\dgoal{Fix, for SO$_2$ and counted trucks as for PM$_{2.5}$, the unit a figure may summarise to, the block every interval must resample, and the likelihood every model may assume.}
\dl{\textsc{Stage.} $a_{s,t}:=y_{s,t}-\bar y_{s,c(t)}$ with $c(t)$ the month$\times$hour cell (month$\times$weekday for counts); $L^\ast_s:=\min\{u:\rho_s(u)<0.1\}$; $\kappa_{ss'}(u):=\frac{C_{ss'}(u)\,C_{ss}(0)}{C_{ss'}(0)\,C_{ss}(u)}$, equal to 1 for every $u$ iff separable.}{\tabref{tab:acf}; \tabref{tab:sep}}
\dl{\textsc{Oath} (calibration). A screen is trusted on a new tracer only after it returns the known answer on the reference: $L^\ast_{\mathrm{hh}}=55$~h $\in[48,61]$ and $L^\ast_{1002}=33$~h against 32~h. At og, wv and ty, $L^\ast=78$--$83$~h exceeds 61~h $\Rightarrow$ the PM$_{2.5}$ block becomes $\lceil\frac{83}{24}\rceil=4$~d.}{\tabref{tab:parity}; \cite{kunsch1989}}
\dl{\textsc{Note} (consequence of the 4-day block). Weekly blocks of Fig.~\ref{fig:weekend} ($7\ge4$) stand; in \tabref{tab:aggaudit} only $k=5$ meets the block, and its $\Delta$ and $\beta$ equal those at $k=1,3$ $\Rightarrow$ no verdict changes.}{\tabref{tab:aggaudit}}
\dl{\textsc{Oath} (likelihood). PM$_{2.5}$: skew $2.5$--$5.6$, and the logarithm over-corrects to $-1.3$--$-1.5$ $\Rightarrow$ gamma, not log-normal; SO$_2$ at 1002: skew $9.8\to-0.37$ $\Rightarrow$ log scale admissible; SO$_2$ at 0021: 24\% of hours $\le0$ $\Rightarrow$ detection-limit censoring, so neither scale is admissible without a censored likelihood; heavy counts: $|\mathrm{skew}|\le0.8$ $\Rightarrow$ Gaussian admissible.}{\tabref{tab:parity}}
\dl{\textsc{Oath} (season against week). $\eta^2_{\mathrm{month}}\le0.15$ for every tracer, whereas the weekday share of truck variance is $0.70$--$0.86$ $\Rightarrow$ the weekly cycle is the dominant, atmosphere-independent lever on freight volume, which licenses the weekend contrast of Fig.~\ref{fig:weekend}.}{\tabref{tab:parity}}
\dl{\textsc{Oath} (space--time). PM$_{2.5}$: $\max_u|\kappa-1|=0.14$--$0.58$ in 6 of 6 pairs $\Rightarrow$ non-separable; the lead--lag gap $|\kappa(u)-\kappa(-u)|=0.07$--$0.17$ at 1--6~h exceeds 0.10 in 5 of 6 pairs $\Rightarrow$ the covariance is not fully symmetric at the hour, as under prevailing-wind transport. SO$_2$: $\rho_{0021,1002}(0)=0.04$ $\Rightarrow$ $\kappa$ undefined and no shared regional field; SO$_2$ enters as point-source episodes.}{\tabref{tab:sep}; \cite{gneiting2002}}
\dl{\textsc{Rule} (carried into the joint model of L1). The fully symmetric Gneiting residual is admitted at the daily scale iff the daily lead--lag gap is $\le0.10$; otherwise its interaction parameter is reported as a range, not a finding.}{\cite{gneiting2002}, eq.~5}
\dl{\textsc{Oath} (year). No sensor-year and no SO$_2$ year has every month at $\ge75\%$ of its days (best: 1002 in 2025 at 74.2\%) $\Rightarrow$ no annual point is admissible, and every trend in \tabref{tab:parity} is the slope of daily anomalies.}{\tabref{tab:aggaudit}}
\dl{\textsc{Staircase.} $\Pr(b<0\mid y)$: wv $0.997$ (decline), og $0.88$ and ty $0.80$ (unresolved); SO$_2$ at 1002 $>0.999$ (decline); trucks $>0.999$ at 510107 (decline), $0.001$ at 510129 (rise), $0.68$ at 510649 (unresolved).}{\tabref{tab:parity}}
\dl{\textsc{Status.} Trucks diverge between counted routes while the weekly cycle holds at all three $\Rightarrow$ reallocation, not removal; the wv decline is not yet a neighbourhood contrast, because the background ty declines too and the contrast $b_{\mathrm{wv}}-b_{\mathrm{ty}}$ needs one joint bootstrap.}{L2, L3 of \tabref{tab:programme}\dqed}
\end{derivation}"""
BIB = r"""\bibitem{gneiting2002} T. Gneiting, ``Nonseparable, stationary covariance functions for space--time data,'' \emph{J. Amer. Stat. Assoc.}, vol.~97, no.~458, pp.~590--600, 2002."""
CL = "% v7.100ck (2026-10-17, chat v1.0.29): tab:parity and the screen-parity panel after the aggregation panel: PM2.5 block raised to 4 d (L* 78-83 h at og, wv, ty), likelihood per tracer, weekly share of truck variance, hourly full-symmetry failure carried into the L1 rule, truck trends diverge by route; bibitem gneiting2002."
def apply(t):
    log = []
    if "\\label{tab:parity}" in t: log.append("tab:parity: already")
    else:
        k = t.find("\\label{tab:aggaudit}"); e = t.find("\\end{derivation}", k) if k >= 0 else -1
        if k < 0 or e < 0: log.append("SKIP tab:parity: tab:aggaudit or its panel not found")
        else:
            e += len("\\end{derivation}"); t = t[:e] + "\n" + TAB + t[e:]; log.append("tab:parity + panel inserted after the aggregation panel")
    if "\\bibitem{gneiting2002}" in t: log.append("bibitem gneiting2002: already")
    else:
        b = t.find("\\bibitem{cameron2011}")
        b = t.find("\n", b) + 1 if b >= 0 else t.find("\\end{thebibliography}")
        if b <= 0: log.append("SKIP bibitem: no anchor")
        else: t = t[:b] + BIB + "\n" + t[b:]; log.append("bibitem gneiting2002 added")
    if "% v7.100ck" in t: log.append("changelog: already")
    else:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
        else: log.append("SKIP changelog anchor")
    return t, log
def selftest():
    fx = "% v7.100cj x\n\\begin{table*}\\caption{a}\\label{tab:aggaudit}\\end{table*}\n\\begin{derivation}{A}\n\\dl{x}{y}\n\\end{derivation}\nnext\n\\bibitem{cameron2011} A.\n\\bibitem{z} Z.\n"
    t, log = apply(fx); assert not any("SKIP" in m for m in log), log
    lab = t.index("\\label{tab:parity}")
    assert t.index("\\end{derivation}") < lab < t.index("next") and t.count("\\begin{derivation}") == 2, log
    assert t.index("gneiting2002} T.") < t.index("\\bibitem{z}")
    t2, log2 = apply(t); assert t2 == t, log2
    prose = re.sub(r"\$.*?\$", " ", TAB, flags=re.S).lower()
    for w in ("register", "ledger", "carry", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
    assert TAB.count("{") == TAB.count("}"), "brace balance"
    assert not re.search(r"[A-Za-z]/[A-Za-z]", prose), "slash outside arithmetic"
    print("selftest ok: table + panel after the aggregation panel, bibitem, changelog; idempotent; braces balanced; banned tokens and prose slashes absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
