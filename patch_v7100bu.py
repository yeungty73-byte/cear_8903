#!/usr/bin/env python
"""patch_v7100bu.py (2026-10-16, CEAR v1.0.27 -> v7.100bu). Writes the weighted D2 run (traffic_dose_stdout_v1.txt) into the line-source panel
under the rule of METHOD_NOTES DM s.3, adds fig:dosecone (dose vs cone, complementary pair) with its back-link, and pre-registers the
wind-speed-adjusted rerun (METHOD_NOTES DO). Idempotent. Usage: python patch_v7100bu.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
STATUS_PRE = r"\dl{\textsc{Status.} Weight implemented and verified against the paper's own checks"
STATUS = (r"\dl{\textsc{Status} (run of 2026-10-16, 17{,}218~h, 3-day blocks, $B=300$; Fig.~\ref{fig:dosecone}). Port-free cells: wv--Louisville $T_1=-0.051\,[-0.094,-0.001]$, $T_2=+0.342\,[0.129,0.573]$; hh--Louisville $T_1=0.024\,[-0.063,0.123]$, $T_2=-0.096\,[-0.752,0.454]$. "
          r"By the rule, $T_1\not>0$ at both $\Rightarrow$ \textsc{none}: the refutation stands, now against the dilution-weighted dose rather than the cone. Contrast with the cone: wv rises from \textsc{none} to \textsc{timing-only} at I-516 ($T_1=0.160\,[0.034,0.271]$) and Brampton ($0.107\,[0.021,0.187]$); og keeps \textsc{timing-only} at both routes; hh stays \textsc{none} throughout. "
          r"Caveat recorded before the next run: $w\propto 1/U$, so $\tilde X$ inherits the wind-speed signal that also moves local PM$_{2.5}$; $T_1$ is therefore not yet a clean dose slope, and the one cell whose $T_2$ excludes zero (wv--Louisville) has a negative $T_1$, the pattern a wind-speed confound would produce. The adjusted rerun is pre-registered in METHOD\_NOTES DO.}{\repofile{traffic_dose_stdout_v1.txt}; \repofile{met/hh_traffic_dose_verdict_v1.csv}\dqed}")
FIG = r"""\begin{figure*}[tp]\centering\includegraphics[width=\textwidth]{fig_dose_cone.pdf}
\caption{The foundation test twice, old method beside new. (a) Slope of receptor excess on the standardised dilution-weighted dose $\tilde X=\sum_r H_r w_{sr}$, 3-day calendar blocks, 95\,\%; verdicts under METHOD\_NOTES DM~\S3 at right. (b) The direction test two ways for the same cell: navy, dose version, $\beta_H(\text{upper-tercile }w)-\beta_H(\text{lower-tercile }w)$; amber, cone version (v0.2, $k=3$), $\beta(\text{upwind cone})-\beta(\text{downwind cone})$. Grey marks hh, whose record is 984~h. \takeaway{Weighting by dilution moves wv from none to timing-only at I-516 and Brampton and leaves both port-free Louisville cells at none; the single direction contrast that excludes zero (wv--Louisville, dose version) sits beside a negative dose slope, which is what a wind-speed confound through $w\propto1/U$ would produce. Judgement: refutation stands; the adjusted rerun decides whether the wv contrast survives.} \tabback{sec:s75}{7.5\ Foundation}}\label{fig:dosecone}\end{figure*}"""
CL = "% v7.100bu (2026-10-16, chat v1.0.27): weighted D2 run written into the line-source panel Status (port-free cells none; wv to timing-only at I-516 and Brampton; refutation stands); fig:dosecone (dose vs cone, navy/amber complementary pair, back-linked); wind-speed confound of w ~ 1/U recorded and the adjusted rerun pre-registered (DO)."
def apply(T):
    if "% v7.100bu" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    h = [i for i, x in enumerate(L) if x.startswith(STATUS_PRE)]
    if len(h) == 1:
        L[h[0]] = STATUS; log.append("line-source status at L%d" % (h[0] + 1))
        j = next((k for k in range(h[0], min(h[0] + 4, len(L))) if L[k].startswith(r"\end{derivation}")), None)
        if j is not None: L.insert(j + 1, FIG); log.append("fig:dosecone after L%d" % (j + 1))
        else: skip.append("panel end for figure")
    else: skip.append("line-source status anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bt")]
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
    fx = "\n".join(["% v7.100bt x", STATUS_PRE + " ...}{x}", r"\end{derivation}", "text"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and len(log) == 3 and "fig:dosecone" in T, (skip, log)
    print("selftest ok: 3 edits, 0 skipped, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
