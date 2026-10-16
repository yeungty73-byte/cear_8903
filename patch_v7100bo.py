#!/usr/bin/env python
"""patch_v7100bo.py (2026-10-16, CEAR v1.0.25 -> v7.100bo). Idempotent; each edit reports or skips."""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
R = {'NS_O': 'until the line-source cone test fixed in \\repofile{literature/METHOD_NOTES_v1_add_DA.md} decides it;', 'NS_N': 'and the route-line transport test of the foundation panel confirms the assignment (wv--I-516: 21\\% of hours arrived, arrival contrast $+0.019\\ [-0.249,\\ 0.267]$);', 'CAP_O': "wv's has the shape of a dose, but the cone test of \\tabref{tab:coincidetest} finds no upwind excess at wv, so the shape is not yet a road dose;", 'CAP_N': "wv's has the shape of a dose, but neither the cone test of \\tabref{tab:coincidetest} nor the route-line transport test finds an upwind or arrival excess at wv, so the shape is not a road dose;", 'ST': '\\dl{\\textsc{Status.} Refuted at the counted stations, by the rule fixed before the run.', 'REF_O': '{12, 15, 19, 21, 22\\dqed}', 'REF_N': '{12, 15, 19, 21, 22, 23\\dqed}', 'L23': '\\dl{\\textsc{Note} (range, quantified). Under pre-sunrise stable conditions a freeway plume decays as $e^{-K_x x}$ with $K_x=1.4$--$3.3\\times10^{-3}$~m$^{-1}$, against $2.0\\times10^{-2}$~m$^{-1}$ by day, and its PM$_{2.5}$ peak stands $2.2$--$5.9~\\mu$g\\,m$^{-3}$ above background; at the route distances of wv (600~m), hh (1.04~km) and og (3.4~km) the night increment is at most $2.5$, $1.4$ and $0.05~\\mu$g\\,m$^{-3}$ for freeway-scale traffic, and the day increment is below $10^{-4}~\\mu$g\\,m$^{-3}$ at all three $\\Rightarrow$ og is outside the physical range of any counted route, and wv and hh are inside it only at night.}{\\cite[Eq.~5, Table~4]{choi2012}; \\cite{hu2009}}', 'BIBA': '\\bibitem{karner2010}', 'BIB': "\\bibitem{choi2012} W. Choi, M. He, V. Barbesant, K. H. Kozawa, S. Mara, A. M. Winer and S. E. Paulson, ``Prevalence of wide area impacts downwind of freeways under pre-sunrise stable atmospheric conditions,'' \\emph{Atmos. Environ.}, vol.~62, pp.~318--327, 2012.\n\\bibitem{hu2009} S. Hu, S. Fruin, K. Kozawa, S. Mara, S. E. Paulson and A. M. Winer, ``A wide area of air pollutant impact downwind of a freeway during pre-sunrise hours,'' \\emph{Atmos. Environ.}, vol.~43, no.~16, pp.~2541--2549, 2009.", 'CL': '% v7.100bo (2026-10-16, chat v1.0.25): foundation line 23 quantifies the range axiom from Choi et al. 2012 and Hu et al. 2009 (night and day decay constants, PM2.5 peak increment; og outside the physical range, wv and hh inside only at night); neutral-slice status and fig:neutralslice caption close the wv question on the route-line transport test; bibitems choi2012, hu2009.'}
def apply(T):
    if "% v7.100bo" in T: return T, ["already applied -- nothing done"], []
    log, skip = [], []
    for o, n, tag in (("NS_O", "NS_N", "neutral-slice wv status closed"), ("CAP_O", "CAP_N", "fig:neutralslice caption")):
        c = T.count(R[o])
        if c == 1: T = T.replace(R[o], R[n]); log.append(tag)
        else: skip.append("%s (%d)" % (tag, c))
    L = T.split("\n")
    h = [i for i, x in enumerate(L) if x.startswith(R["ST"])]
    if len(h) == 1 and L[h[0]].count(R["REF_O"]) == 1: L[h[0]] = L[h[0]].replace(R["REF_O"], R["REF_N"]); L.insert(h[0], R["L23"]); log.append("foundation line 23 before L%d" % (h[0] + 1))
    else: skip.append("foundation status (%d)" % len(h))
    if not any(x.startswith("\\bibitem{choi2012}") for x in L):
        h = [i for i, x in enumerate(L) if x.startswith(R["BIBA"])]
        if len(h) == 1: L.insert(h[0] + 1, R["BIB"]); log.append("bibitems choi2012, hu2009")
        else: skip.append("bib anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bn")]
    if h: L.insert(h[-1] + 1, R["CL"]); log.append("changelog")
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
    fx = "\n".join(["% v7.100bn x", "a " + R["NS_O"] + " b", "c " + R["CAP_O"] + " d", R["ST"] + " x}" + R["REF_O"], R["BIBA"] + " A. A. Karner."])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and "choi2012} W." in T and "22, 23" in T; print("selftest ok: %d edits" % len(log))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
