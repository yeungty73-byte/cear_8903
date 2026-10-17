#!/usr/bin/env python
r"""patch_v7100cl.py -- TeX v7.100cl (2026-10-17, CEAR v1.0.29).
E1 L1 panel: derivation panel on the first L1 joint-model run, inserted after the panel that follows tab:parity.
E2 empty link (log: 'Suppressing empty link' at the tab:coincidetest caption): sections are unnumbered, so \S\ref{sec:exact} expands to an
   empty link; inside that caption it becomes \hyperref[sec:exact]{\S7.5}, the number its own back-link already gives.
E3 residual version labels at old L1152 '(v0.1) implements' and old L1827 'is a v0.1 default' (hh_tex_hygiene residual list).
E4 bibitem banerjee2014 if absent; changelog. Idempotent; CRLF kept; SKIP lines name what was not found. Usage: python patch_v7100cl.py [selftest]"""
import sys, re
TEX = "hh_preliminary_analysis.tex"
PANEL = r"""\begin{derivation}{L1 joint model, first run: the checks fail, so no verdict is drawn}
\dgoal{Fit one likelihood in which counted trucks enter through the line-source dilution weight and the residual carries a non-separable space--time covariance, and draw a verdict only if the model passes its own checks.}
\dl{\textsc{Stage.} $\tilde y_{s,d}=a_s+\gamma_{m(d)}+\kappa\log U_d+\beta_H\tilde H_{s,d}+\beta_L\tilde L_{s,d}+\eta_{s,d}+\varepsilon_{s,d}$, with $\tilde H_{s,d}=\sum_r\bar w_{s,r,d}H_{r,d}$ (FHWA 8--13) and $\tilde L$ likewise (FHWA 1--3); $\eta\sim\mathrm{GP}(0,C)$, $C(h,u)=\frac{\sigma^2}{\psi(u)}\exp\bigl(-\frac{c\,h}{\psi(u)^{b/2}}\bigr)$, $\psi(u)=A|u|^{2\alpha}+1$; $b=0$ separable, $b=1$ fully non-separable.}{\cite{gneiting2002}, eq.~14; \cite{banerjee2014}}
\dl{\textsc{Oath} (validity). With $d=2$ the exponent of $\psi$ is $1\ge\frac{bd}{2}=b$ for every $b\in[0,1]$ and $\alpha\in(0,1]$ $\Rightarrow$ $C$ is positive definite, and its purely spatial and purely temporal parts do not depend on $b$.}{\cite{gneiting2002}, Thm.~2}
\dl{\textsc{Rule} (fixed before the run). Gates: G1 three centroids, G2 three weight codes, G3 $\ge100$ receptor-days (else stop); G4 $\mathrm{VIF}(H,L)<10$ (else one-class fits only); G5 $|\mathrm{skew}|\le1$, G6 daily lead--lag gap $\le0.10$, G7 half-mean shift $\le0.5$~sd (else flag). Checks: $\hat R\le1.01$, $\mathrm{ESS}\ge400$, held-out-week coverage of the 95\% interval in $[0.90,0.98]$. Verdict FREIGHT-LINKED $:\Leftrightarrow$ checks pass $\wedge\ \Pr(\beta_H>0\mid y)\ge0.95$, in the joint and the heavy-only fit alike.}{\tabref{tab:programme}}
\dl{\textsc{Note} (gates, NO$_2$, 1{,}014 receptor-days). G1--G4 pass ($\mathrm{VIF}=2.48$--$2.50$); G6 passes at $0.066$, so the hourly asymmetry of \tabref{tab:parity} ($0.07$--$0.17$) averages out within the day, consistent with intra-cluster transit under one hour (\tabref{tab:geo}); G7 passes ($0.22$--$0.41$~sd); G5 flags skew $1.15$--$1.32$ at all three receptors.}{\tabref{tab:parity}; \tabref{tab:geo}}
\dl{\textsc{Staircase} (checks, joint, heavy-only and light-only fits, $4\times6{,}000$ iterations each). Coverage $0.76$ in all three fits, below $0.90$; minimum ESS $93$--$126$ (on $\sigma$), below $400$; maximum $\hat R$ $1.04$--$1.07$, above $1.01$ $\Rightarrow$ every fit fails, and by the rule its posterior for $\beta_H$ is not interpreted.}{\repofile{met/l1_classes_no2_v1.csv}}
\dl{\textsc{Remedy} (one change per failure, the first form kept beside the second). ESS: sample $\log(\sigma^2c)$ in place of $\log c$, since with three receptors only the product $\sigma^2c$ is well identified; skew: a Yeo--Johnson transform fitted on the training rows, monotone so that the sign of $\beta_H$ keeps its meaning; coverage: a seasonal nugget (April--September against October--March) and leave-one-week-out coverage by season, so that a shortfall can be located.}{\cite[\S6.1.1]{banerjee2014}; \repofile{hh_l1_joint_v2.py}}
\dl{\textsc{Status.} L1 still rests on the weekly contrast of Fig.~\ref{fig:weekend} and the class regression; the joint model contributes no verdict until its second form passes the same checks.}{L1 of \tabref{tab:programme}\dqed}
\end{derivation}"""
BIB = r"""\bibitem{banerjee2014} S. Banerjee, B. P. Carlin and A. E. Gelfand, \emph{Hierarchical Modeling and Analysis for Spatial Data}, 2nd ed. Boca Raton: CRC Press, 2014."""
CL = "% v7.100cl (2026-10-17, chat v1.0.29): L1 joint-model panel after the screen-parity panel (gates, failed checks, no verdict, remedy); empty link in the dispersion-test caption fixed (section reference to an unnumbered section given its number as link text); two residual version labels removed; bibitem banerjee2014 if absent."
def apply(t):
    log = []
    if "{L1 joint model, first run" in t: log.append("E1 L1 panel: already")
    else:
        k = t.find("\\label{tab:parity}"); e = t.find("\\end{derivation}", k) if k >= 0 else -1
        if e < 0: log.append("SKIP E1: tab:parity panel not found (run patch_v7100ck.py first)")
        else: e += len("\\end{derivation}"); t = t[:e] + "\n" + PANEL + t[e:]; log.append("E1 L1 panel inserted after the screen-parity panel")
    k = t.find("\\label{tab:coincidetest}")
    if k < 0: log.append("SKIP E2: tab:coincidetest not found")
    else:
        b = t.rfind("\\caption{", 0, k); seg = t[b:k]
        if "\\S\\ref{sec:exact}" in seg: t = t[:b] + seg.replace("\\S\\ref{sec:exact}", "\\hyperref[sec:exact]{\\S7.5}") + t[k:]; log.append("E2 empty link fixed in tab:coincidetest caption")
        else: log.append("E2: already (no \\S\\ref{sec:exact} in that caption)")
    n0 = len(t); t = re.sub(r"\s*\(v0\.1\)\s*implements", " implements", t); t = t.replace("is a v0.1 default", "is a fixed default")
    log.append("E3 residual version labels: %s" % ("edited" if len(t) != n0 else "none found"))
    if "\\bibitem{banerjee2014}" in t: log.append("E4 bibitem banerjee2014: already")
    else:
        b = t.find("\\bibitem{gneiting2002}"); b = t.find("\n", b) + 1 if b >= 0 else t.find("\\end{thebibliography}")
        if b <= 0: log.append("SKIP E4: no bib anchor")
        else: t = t[:b] + BIB + "\n" + t[b:]; log.append("E4 bibitem banerjee2014 added")
    if "% v7.100cl" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = ("% v7.100ck x\n\\begin{table*}\\label{tab:parity}\\end{table*}\n\\begin{derivation}{P}\n\\end{derivation}\nNEXT\n"
          "\\begin{table*}\\caption{The test (\\textsc{Rule} line, \\S\\ref{sec:exact}). x \\tabback{sec:exact}{7.5}}\\label{tab:coincidetest}\\end{table*}\n"
          "lookup:   (v0.1) implements the RLINE form; the stable branch is a v0.1 default.\n\\bibitem{gneiting2002} T.\n\\bibitem{z} Z.\n")
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert t.index("{L1 joint model") < t.index("NEXT") and "\\hyperref[sec:exact]{\\S7.5}" in t and "\\S\\ref{sec:exact}" not in t
    assert "v0.1" not in t.split("% v7.100cl")[0].split("\n", 1)[1] and t.index("banerjee2014} S.") < t.index("\\bibitem{z}")
    t2, _ = apply(t); assert t2 == t
    prose = re.sub(r"\\repofile\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", PANEL, flags=re.S)).lower()
    for w in ("register", "ledger", "carry", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
    assert PANEL.count("{") == PANEL.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    print("selftest ok: L1 panel after the parity panel, empty link given text, residual version labels gone, bibitem; idempotent; braces balanced; banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
