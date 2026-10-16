#!/usr/bin/env python
"""patch_v7100bm.py (2026-10-16, CEAR v1.0.25 -> v7.100bm): two lines in the foundation panel, the three-method agreement. Idempotent."""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
R = {'NEWL': '\\dl{\\textsc{Staircase} (transport, contrast). Back-trajectories through the hourly wind onto the route polylines of I-516 and Brampton Road, 3-day blocks: no cell passes the arrival contrast, the air that met the road leaving the receptor no more responsive to traffic than the air that missed it; at wv--I-516, the best-placed cell (21\\% of hours arrived, median travel 5~min), the contrast is $+0.019\\ [-0.249,\\ 0.267]$.}{\\repofile{hh_transport_coincidence.py}; \\repofile{transport_coincidence_k3_stdout_v2.txt}}\n\\dl{\\textsc{Staircase} (model averaging, daily unit). Among Kalman-filter models with no traffic, same-hour traffic, transport-aligned traffic and both, the no-traffic model holds the largest weight ($0.49$--$0.65$) and the highest evidence at all six receptor--station cells on I-516 and Brampton Road.}{\\cite{lihoimokyuen2023}; \\repofile{hh_dbma_exposure.py}; \\repofile{met/hh_dbma_exposure_v1.csv}}', 'ST': '\\dl{\\textsc{Status.} Refuted at the counted stations, by the rule fixed before the run.', 'OLDREF': '{12, 15, 19\\dqed}', 'NEWREF': '{12, 15, 19, 21, 22\\dqed}', 'CL': '% v7.100bm (2026-10-16, chat v1.0.25): foundation panel gains the transport-arrival contrast and the daily-unit Kalman model average as lines 21-22; three methods (cone, transport, model average) agree on I-516 and Brampton Road; Louisville Road rows withheld (the polyline used for 510649 lay 1.5 km from the road).'}
def apply(T):
    if "% v7.100bm" in T: return T, ["already applied -- nothing done"], []
    L = T.split("\n"); log, skip = [], []
    h = [i for i, x in enumerate(L) if x.startswith(R["ST"])]
    if len(h) == 1 and L[h[0]].count(R["OLDREF"]) == 1:
        L[h[0]] = L[h[0]].replace(R["OLDREF"], R["NEWREF"]); L.insert(h[0], R["NEWL"]); log.append("foundation lines 21-22 before L%d; status cites them" % (h[0] + 1))
    else: skip.append("foundation status anchor (%d)" % len(h))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bl")]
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
    fx = "\n".join(["% v7.100bl x", "\\dl{a}{b}", R["ST"] + " x}" + R["OLDREF"]])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and "21, 22" in T and T.index("transport, contrast") < T.index(R["ST"]); print("selftest ok: %d edits" % len(log))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
