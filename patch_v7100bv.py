#!/usr/bin/env python
"""patch_v7100bv.py (2026-10-16, CEAR v1.0.27 -> v7.100bv). (1) Writes the adjusted weighted-D2 run (traffic_dose_stdout_v2.txt) into the
line-source panel Status under METHOD_NOTES DO s.4; (2) clears the overfull hbox at TeX line 961 by splitting Oath 1 (the coordinate
definitions move to their own line); (3) changelog. Idempotent. Usage: python patch_v7100bv.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
OATH_PRE = r"\dl{\textsc{Oath} 1 (Gaussian crosswind)."
OATH_NEW = (r"\dl{\textsc{Oath} 1 (Gaussian crosswind). $dC = q\,dY_s\,[\pi U\sigma_y(x_r)\sigma_z(x_r)]^{-1}\exp\{-y_r^2/2\sigma_y^2(x_r)\}$.}{\cite[Eq.~2]{venkatram2006}}" + "\n" +
            r"\dl{\textsc{Oath} 1$'$ (frame). $x_r=X_r\cos\theta-(Y_r-Y_s)\sin\theta$; $y_r=(Y_r-Y_s)\cos\theta+X_r\sin\theta$; only $x_r>0$ contributes.}{\cite[Eq.~1]{venkatram2006}}")
STATUS_PRE = r"\dl{\textsc{Status} (run of 2026-10-16, 17{,}218~h"
STATUS = (r"\dl{\textsc{Status} (two runs of 2026-10-16, 17{,}218~h, 3-day blocks, $B=300$; weight v0.2 with meander, Fig.~\ref{fig:dosecone}). Let $T_1',T_2'$ be the dose slope and the high-$w$ minus low-$w$ contrast after excess, $\tilde X$ and $H$ are residualised on $\log U$ and class, the contrast formed within wind-speed terciles (METHOD\_NOTES DO~\S4). "
          r"Port-free cells: wv--Louisville $T_1'=-0.051\,[-0.092,-0.004]$, $T_2'=0.07\,[-0.18,0.32]$ (unadjusted $T_2=0.34\,[0.13,0.57]$); hh--Louisville $T_1'=0.031\,[-0.061,0.123]$, $T_2'=0.39\,[-0.14,0.82]$. Both \textsc{none}: the refutation stands, and the one contrast that had excluded zero collapses once wind speed is held fixed, which is the confound signature predicted before the run. "
          r"Routed cells: wv--Brampton falls from \textsc{timing-only} to \textsc{none} ($T_1'=0.058\,[-0.022,0.134]$); wv--I-516 keeps \textsc{timing-only} at the edge ($T_1'=0.110\,[0.001,0.224]$); og keeps \textsc{timing-only} at both routes; hh--I-516 shows a negative contrast ($T_2'=-0.38\,[-0.63,-0.12]$), the opposite of a plume. "
          r"Judgement: $\neg(T_1'>0\wedge T_2'>0)$ at every port-free cell $\Rightarrow$ the counted-road dose does not reach the receptors as dispersion; what survives is a shared daily rhythm at og and, weakly, at wv--I-516.}{\repofile{traffic_dose_stdout_v2.txt}; \repofile{met/hh_traffic_dose_verdict_v2.csv}\dqed}")
CL = "% v7.100bv (2026-10-16, chat v1.0.27): adjusted weighted-D2 run written in (port-free cells none after log U and class residualisation; wv-Louisville contrast collapses 0.34 -> 0.07; wv-Brampton to none; hh-I-516 negative contrast); Oath 1 split to clear the 16 pt overfull hbox at L961; D-line colour declared in METHOD_NOTES DQ (ttpurple 7A5A8C)."
def apply(T):
    if "% v7.100bv" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    h = [i for i, x in enumerate(L) if x.startswith(OATH_PRE)]
    if len(h) == 1 and "1$'$" not in L[h[0]]: L[h[0]] = OATH_NEW; log.append("Oath 1 split at L%d" % (h[0] + 1))
    else: skip.append("Oath 1 anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith(STATUS_PRE)]
    if len(h) == 1: L[h[0]] = STATUS; log.append("line-source status at L%d" % (h[0] + 1))
    else: skip.append("status anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bu")]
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
    fx = "\n".join(["% v7.100bu x", OATH_PRE + " old}{x}", STATUS_PRE + ", ...}{x}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and len(log) == 3 and T.count("\\dl{") == 3, (skip, log)
    print("selftest ok: 3 edits, 0 skipped, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
