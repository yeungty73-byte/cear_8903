#!/usr/bin/env python
r"""patch_v7100cb.py (2026-10-17, CEAR v1.0.27 -> v7.100cb). (1) The two compile errors at l.920: \Dref inside a \caption is a fragile command
in a moving argument ("Argument of \@ydblarg has an extra }"); \Dax and \Dref become \DeclareRobustCommand, as \eqnref already is.
(2) fig:femrecon gets the house \judgement caption for the redrawn figure (hh_fig_femrecon.py v0.1: H_cal and H_sign with their bars), replacing
the caption text between \caption{ and \label{fig:femrecon} on that line. (3) Prints the one `surviv' left outside comments, with its line.
Idempotent. Usage: python patch_v7100cb.py [selftest]"""
import sys, re, hashlib
TEX = "hh_preliminary_analysis.tex"
OLD_MAC = r"\newcommand{\Dax}[1]{\hypertarget{ax:D#1}{\textcolor{daxiom}{\sffamily\bfseries D#1}}}\newcommand{\Dref}[1]{\hyperlink{ax:D#1}{\textcolor{daxiom}{\sffamily D#1}}}"
NEW_MAC = r"\DeclareRobustCommand{\Dax}[1]{\hypertarget{ax:D#1}{\textcolor{daxiom}{\sffamily\bfseries D#1}}}\DeclareRobustCommand{\Dref}[1]{\hyperlink{ax:D#1}{\textcolor{daxiom}{\sffamily D#1}}}"
CAP = (r"\caption{Two hypotheses on one record, each with the bar that decides it (\repofile{hh_fig_femrecon.py}; \repofile{met/aqs_fem_vs_receptors_v1.csv}; \repofile{met/hh_model_basis_sensitivity_v1.csv}; verdicts in \repofile{met/hh_femrecon_verdicts_v1.csv}). "
       r"(a) Window-mean excess over Tybee, post26 $-$ ctrl25, daily means on non-smoke common FEM hours, 95\,\% day-bootstrap; the band is the T640's own interval. (b) $\delta_s$ of \eqnref{eq:site} under $\xi=0$ (circle) and $\xi=a_{\mathrm{ty}}$ (square), 95\,\% CR1, corrected basis for the sensors; one connected pair per receptor. "
       r"\judgement{$\mathrm H_{\mathrm{cal}}$: a sensor's window excess agrees with the FEM's; bar, its interval meets the band. Observed: every receptor meets it, wv at the edge ($-1.33\,[-1.82,-0.87]$ against $[-0.97,0.68]$). "
       r"$\mathrm H_{\mathrm{sign}}$: $\operatorname{sign}\delta_s$ is the same under both $\xi$ and both intervals exclude zero; bar, solid pair. Observed: T640 and og solid ($-1.85\to-1.19$; $-1.13\to-0.65$); wv and hh hollow, one interval covering zero. "
       r"Object: the corrected basis and the regional term. Diagnostic: interval overlap in (a), paired exclusion of zero in (b). Status: the corrected basis is admissible at all four; $\delta_s$ is robust to $\xi$ at og and the T640 only; the placebo-date grid (\tabref{tab:placebo}) withholds the dating of either from $\tau$, so \stmtref{S4} stays withdrawn.} "
       r"\tabback{sec:s841}{8.4.1\ Correction basis and the regulatory receptor}}")
def apply(T):
    if "% v7.100cb" in T: return T, ["already applied"], []
    log, skip = [], []
    if OLD_MAC in T: T = T.replace(OLD_MAC, NEW_MAC); log.append("Dax/Dref -> DeclareRobustCommand")
    elif NEW_MAC in T: log.append("macros already robust")
    else: skip.append("macro line")
    L = T.split("\n"); h = [i for i, x in enumerate(L) if r"\label{fig:femrecon}" in x and r"\caption{" in x]
    if len(h) == 1:
        x = L[h[0]]; a = x.find(r"\caption{"); b = x.find(r"\label{fig:femrecon}")
        if 0 <= a < b: L[h[0]] = x[:a] + CAP + x[b:]; log.append("fig:femrecon caption replaced at L%d" % (h[0] + 1))
        else: skip.append("caption/label order")
    else: skip.append("fig:femrecon caption line (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100ca")]
    if h: L.insert(h[-1] + 1, "% v7.100cb (2026-10-17, chat v1.0.27): \\Dax/\\Dref made robust (the l.920 caption errors); fig:femrecon redrawn as a two-bar judgement (H_cal band, H_sign pairs) with the house \\judgement caption."); log.append("changelog")
    else: skip.append("changelog anchor")
    T = "\n".join(L)
    for i, x in enumerate(T.split("\n")):
        if "surviv" in x.lower() and not x.lstrip().startswith("%"): log.append("SURVIV at L%d: %s" % (i + 1, re.sub(r"\s+", " ", x)[:160]))
    return T, log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100ca x", OLD_MAC, r"\begin{figure*}[tp]\includegraphics[width=\textwidth]{fig_femrecon.pdf}\caption{old text \judgement{old}}\label{fig:femrecon}\end{figure*}", "a body line where nothing survives here"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and NEW_MAC in T and r"H_{\mathrm{cal}}" in T and "old text" not in T and any("SURVIV" in x for x in log), (skip, log)
    print("selftest ok: robust macros, caption replaced, changelog; surviv reporter works")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
