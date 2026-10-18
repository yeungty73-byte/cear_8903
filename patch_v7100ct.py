#!/usr/bin/env python
"""patch_v7100ct.py (2026-10-18, CEAR v1.0.30 -> v7.100ct): tab:metricaudit and the SO2 / heavy-count admissibility panel, placed after the
aggregation-admissibility panel (tab:aggaudit). Source: hh_aggaudit_metrics.py v0.1 on met/so2_monthly_0021_1002_v1.csv and
met/tada_heavy_monthly_v1.csv (native run 2026-10-18; the TL run regenerates aggaudit_metrics_stdout_v1.txt). Idempotent."""
import sys, hashlib, re
TEX = "hh_preliminary_analysis.tex"
TAB = r"""\begin{table*}[tp]\centering\scriptsize\caption{Admissibility audit of the two series the screens of \S5 had not reached: hourly SO$_2$ at receptors 0021 and 1002 (monthly means, 2017-01 to 2026-08) and heavy-vehicle counts per weekday at twelve TADA stations (2024-01 to 2026-09). Premise: the PM$_{2.5}$ record was admitted to the day and refused the year on the strength of its seasonality and its site$\times$season interaction (\tabref{tab:aggaudit}); the same four checks are applied here, with the rule of \S\ref{sec:grade}. \takeaway{SO$_2$ is seasonal at both receptors (cool minus warm $+0.55$ and $+0.29$~ppb) and its seasonal contrast does not differ between them ($\Pr=0.88$), so the two SO$_2$ sites may be pooled within season; heavy counts run the other way, higher in the warm half-year at every station, with the amplitude differing between 22 of 66 station pairs, so counts pool across stations only after the station-specific season is removed. The heavy share is rising at the two highest-share corridors, 051-0700 ($+1.4$ points per year) and 051-1113 ($+2.4$), both at $\Pr=1.000$.} \tabback{sec:s84}{8.4\ Receptor measurement and calibration}}\label{tab:metricaudit}
\stripesx\setlength\tabcolsep{3pt}\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.17\textwidth}>{\raggedright\arraybackslash}p{.14\textwidth}>{\raggedright\arraybackslash}p{.20\textwidth}>{\raggedright\arraybackslash}p{.17\textwidth}>{\raggedright\arraybackslash}p{.12\textwidth}>{\raggedright\arraybackslash}p{.14\textwidth}@{}}\toprule
\headrow series & M1 distribution & M2 cool $-$ warm, $\Pr(>0)$ & M3 site$\times$season & M4 annual means & standing\\\midrule
SO$_2$ 0021, monthly mean & normal; skew 0.31 & $+0.55$~ppb $[0.28,\,0.83]$, 1.000, supported & against 1002: $+0.26$ $[-0.17,\,0.70]$, 0.879, unresolved & 9 of 10 site-years admissible; 2026 quarter-incomplete & seasonal; poolable with 1002 within season\\
SO$_2$ 1002, monthly mean & log-normal; skew 1.29, $p_{99}$ to 48~ppb & $+0.29$~ppb $[-0.05,\,0.62]$, 0.953, supported & same pair & 9 of 10 & seasonal at the threshold; episodic\\
heavy per weekday, 12 stations & normal at 9, long-tailed at 051-1113 & negative at all 12: contradicted at 8, unresolved at 4; e.g. 051-0700 $-232$ $[-486,\,14]$, 0.033 & 22 of 66 pairs interaction present & 19 of 36 site-years admissible & warm-season excess; station-specific amplitude\\
heavy share, trend per year & --- & --- & --- & months with $<15$ weekdays excluded & rising at 051-0700, 051-1113, 051-0129, 051-0649, 051-0509; falling at 029-0103, 029-0189, 051-0138\\\bottomrule\end{tabular}\end{table*}
\begin{derivation}{Admissibility of the SO$_2$ and heavy-count series}
\dgoal{Extend the four checks that admitted PM$_{2.5}$ to the day (\tabref{tab:aggaudit}) to SO$_2$ and to heavy counts, and grade each by the rule of \S\ref{sec:grade}.}
\dl{\textsc{Stage.} Monthly means $y_{s,m}$ for site $s$ and month $m$; season $c(m)\in\{\text{cool},\text{warm}\}$ with cool $=$ Oct--Mar. Flat-prior posteriors: a mean is Student-$t$, a contrast is the difference of two such draws, a slope is conjugate normal; 4000 draws.}{\repofile{hh_aggaudit_metrics.py}}
\dl{\textsc{Rule} M2. $\Delta_s=\mu_{s,\text{cool}}-\mu_{s,\text{warm}}$; seasonal when $\Pr(\Delta_s>0)\ge0.95$ or $\le0.05$.}{\S\ref{sec:grade}}
\dl{\textsc{Rule} M3. $\Delta_s-\Delta_{s'}$; interaction present when its posterior is graded in either direction, and then no pooling across sites before the season is removed.}{\textsc{Oath} 3 of \tabref{tab:aggaudit}}
\dl{\textsc{Rule} M4. A site-year admits an annual mean only when each quarter holds $\ge2$ months; its shift is the annual mean minus the mean of quarter means.}{\textsc{Oath} 2}
\dl{\textsc{Rule} M6. Heavy share on years since 2024-01, months with $<15$ counted weekdays excluded; $\Pr(\text{slope}>0)$.}{\S\ref{sec:grade}}
\dl{\textsc{Staircase.} SO$_2$: $\Pr(\Delta_{0021}>0)=1.000$, $\Pr(\Delta_{1002}>0)=0.953$, $\Pr(\Delta_{0021}-\Delta_{1002}>0)=0.879$; 18 of 20 site-years admissible, maximal shift among them $<0.001$~ppb. Heavy counts: $\Delta_s<0$ at every station, 8 graded; 22 of 66 pairs with interaction; 19 of 36 site-years admissible; PC1 of standardised counts holds 0.40 of the variance (Descriptive).}{\tabref{tab:metricaudit}}
\dl{\textsc{Status.} SO$_2$ is seasonal and separable across its two receptors, the inverse of the PM$_{2.5}$ finding, so its two sites pool within season and its annual means stand for the 18 complete site-years; heavy counts are seasonal with a station-specific amplitude, so every cross-station contrast in \S8 is to be formed after the station$\times$season term is removed, and the heavy share rises at the two port corridors at $\Pr=1.000$.}{M2, M3, M4, M6\dqed}
\end{derivation}"""
CL = "% v7.100ct (2026-10-18, chat v1.0.30): tab:metricaudit and the SO2 / heavy-count admissibility panel after the aggregation-admissibility panel; SO2 seasonal and separable across 0021 and 1002, heavy counts seasonal with station-specific amplitude, heavy share rising at 051-0700 and 051-1113 (hh_aggaudit_metrics.py v0.1)."
BAN = re.compile(r"\b(register|close|ledger|carr(y|ies|ied)|say|says|matter|matters|name|names|read|reads)\b", re.I)
def apply(T):
    if "% v7.100ct" in T: return T, ["already applied -- nothing done"], []
    L = T.split("\n"); log, skip = [], []
    a = [i for i, x in enumerate(L) if "\\label{tab:aggaudit}" in x]
    if len(a) == 1:
        e = [i for i in range(a[0], len(L)) if L[i].strip() == "\\end{derivation}"]
        if e: L.insert(e[0] + 1, TAB); log.append("tab:metricaudit + panel after L%d" % (e[0] + 1))
        else: skip.append("no \\end{derivation} after tab:aggaudit")
    else: skip.append("tab:aggaudit anchor (%d)" % len(a))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
    if h: L.insert(h[-1] + 1, CL); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8")
    T2, log, skip = apply(T); print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    body = re.sub(r"\\[a-zA-Z]+", " ", TAB); hits = sorted({m.group(0).lower() for m in BAN.finditer(body)}); assert not hits, hits
    assert TAB.count("{") == TAB.count("}"), "braces"
    fx = "\n".join(["% v7.100cr x", "\\caption{x}\\label{tab:aggaudit}", "\\begin{derivation}{A}", "\\dl{a}{b}", "\\end{derivation}", "\\section{next}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and "tab:metricaudit" in T and T.split("\n")[6].startswith("\\begin{table*}")
    print("selftest ok: banned tokens absent, braces balanced, inserted after the aggaudit panel, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
