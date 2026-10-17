#!/usr/bin/env python
"""patch_v7100bt.py (2026-10-16, CEAR v1.0.27 -> v7.100bt). Adds the finite-line-source dilution weight as a SIGNPOST derivation panel after the
foundation panel (reading of Venkatram & Horst 2006, READING_NOTES DE), with bibitems venkatram2006 and calder1973. The panel states the
assumptions the weight needs and the validity range the paper tested, and sets the rule for the weighted rerun before it runs. Idempotent.
Usage: python patch_v7100bt.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
ANCHOR = r"\dl{\textsc{Status.} Refuted at the counted stations under the rule set in advance"
PANEL = r"""\begin{derivation}{Road-to-receptor dilution as a weight, not an indicator}
\dgoal{Replace the bearing cone of eq:cone by the Gaussian finite-line-source dilution $w$ of each counted road at each receptor and hour, so that the exposure $\tilde X_{s,t}=\sum_{\text{segments } j} q_{j,t}\,w_{sj}(\theta_t,U_t,\text{class}_t)$ is a dose with units, and the D2 test conditions on it.}
\dl{\textsc{Stage.} Road segment $j$ from $Y_1$ to $Y_2$ on the $Y$-axis; receptor at $(X_r,Y_r)$ with $X_r>0$; wind of speed $U$ at angle $\theta$ to the road normal; emission $q$ per unit length; source and receptor at ground level.}{\cite[Fig.~1]{venkatram2006}}
\dl{\textsc{Oath} 1 (Gaussian crosswind). $dC = q\,dY_s\,[\pi U\sigma_y(x_r)\sigma_z(x_r)]^{-1}\exp\{-y_r^2/2\sigma_y^2(x_r)\}$, with $x_r=X_r\cos\theta-(Y_r-Y_s)\sin\theta$, $y_r=(Y_r-Y_s)\cos\theta+X_r\sin\theta$.}{\cite[Eqs.~1--2]{venkatram2006}}
\dl{\textsc{Oath} 2 (spreads). $\sigma_y,\sigma_z$ are the Briggs urban curves of the hour's Pasquill class; neutral: $\sigma_z=0.14x(1+0.0003x)^{-1/2}$, $\sigma_y=0.16x(1+0.0004x)^{-1/2}$.}{\cite[Eq.~12]{venkatram2006}}
\dl{\textsc{Note} (Calder). For an infinite line, $C=\sqrt{2/\pi}\,q/(U\cos\theta\,\sigma_z(X_r/\cos\theta))$: the normal wind component falls as $\cos\theta$ while $\sigma_z$ grows with the oblique distance, so near the road $C$ is almost independent of $\theta$. The cone test discarded exactly the near-parallel hours this says still deliver the plume.}{\cite[Eq.~7]{venkatram2006}; \cite{calder1973}}
\dl{\textsc{Note} (HV). With $\sigma_z$ at $X_r/\cos\theta$ and $\sigma_y$ at the end-point distances, $C=q\,|\operatorname{erf}t_1-\operatorname{erf}t_2|/(\sqrt{2\pi}\,U\cos\theta\,\sigma_z)$, $t_i=y_r(Y_i)/\sqrt2\sigma_y(x_r(Y_i))$, with $t_i=\pm\infty$ for any end downwind of the receptor. Error $<1\%$ for $|\theta|\le 60^\circ$ at $0.01$--$0.5L$; the Calder--Esplin form over-predicts by a factor $3$ at $60^\circ$ and has no downwind-segment rule.}{\cite[Eqs.~10--11, Figs.~2--5]{venkatram2006}; \repofile{hh_linesource_weight.py} selftest}
\dl{\textsc{Pigeonholes.} Our receptors sit at $1$--$6$~km from the routes: $X_r/L\ge1$ for 1-km segments, outside the paper's tested $0.01$--$1L$. The weight therefore uses the exact integral on segments $\le250$~m, with HV reported beside it; segments whose end is downwind contribute nothing.}{\repofile{met/route_lines_by_station_v2.jsonl}}
\dl{\textsc{Oath} 3 (what is assumed and how it is checked). Steady wind within the hour (KSAV--1002 alignment, \tabref{tab:windaudit}); no removal over the trip (conversion and deposition both $<6\%$, 8.4.5); class from the hour's Pasquill estimate (\tabref{tab:screen}). A violated hour is dropped, not imputed.}{assumption register v4}
\dl{\textsc{Rule} (set before the run). Refit D2 with $\tilde X_{s,t}$ in place of the cone indicator at 3-day blocks: if $\Pr(\beta_{\tilde X}>0)>0.95$ at either port-free cell and the upwind--downwind contrast now excludes zero, the foundation moves from \emph{refuted} to \emph{established as a dose}; if neither, the refutation stands with the better test on record; a positive $\beta_{\tilde X}$ with no direction contrast is again timing only.}{METHOD\_NOTES DM}
\dl{\textsc{Status.} Weight implemented and verified against the paper's own checks (Calder insensitivity, HV within $1\%$ to $60^\circ$, Calder--Esplin over-prediction, downwind exclusion). Not yet run on the hourly record.}{\repofile{hh_linesource_weight.py}\dqed}
\end{derivation}"""
BIB = r"""\bibitem{venkatram2006} A. Venkatram and T. W. Horst, ``Approximating dispersion from a finite line source,'' \emph{Atmos. Environ.}, vol.~40, no.~13, pp.~2401--2408, 2006.
\bibitem{calder1973} K. L. Calder, ``On estimating air pollution concentrations from a highway in an oblique wind,'' \emph{Atmos. Environ.}, vol.~7, no.~9, pp.~863--868, 1973."""
CL = "% v7.100bt (2026-10-16, chat v1.0.27): finite-line-source dilution weight panel after the foundation panel (Venkatram & Horst 2006 read from text: Eqs. 1, 7, 10-12; HV within 1% to 60 deg; cone test discarded near-parallel hours Calder says deliver the plume); rule for the weighted D2 rerun set before the run; bibitems venkatram2006, calder1973."
def apply(T):
    if "% v7.100bt" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    h = [i for i, x in enumerate(L) if x.startswith(ANCHOR)]
    if len(h) == 1:
        j = next((k for k in range(h[0], min(h[0] + 6, len(L))) if L[k].startswith(r"\end{derivation}")), None)
        if j is None: skip.append("end of foundation panel not within 5 lines")
        else: L.insert(j + 1, PANEL); log.append("line-source panel after L%d" % (j + 1))
    else: skip.append("foundation status anchor (%d)" % len(h))
    if not any(x.startswith(r"\bibitem{venkatram2006}") for x in L):
        h = [i for i, x in enumerate(L) if x.startswith(r"\bibitem{cameron2011}")]
        if len(h) == 1: L.insert(h[0] + 1, BIB); log.append("bibitems venkatram2006, calder1973")
        else: skip.append("bib anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bs")]
    if h: L.insert(h[-1] + 1, CL); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bs x", ANCHOR + " ...}{x}", r"\end{derivation}", "text", r"\bibitem{cameron2011} A."])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and len(log) == 3 and T.count(r"\end{derivation}") == 2 and "calder1973}" in T, (skip, log)
    print("selftest ok: 3 edits, 0 skipped, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
