#!/usr/bin/env python
"""patch_v7100cu.py (2026-10-18, CEAR v1.0.30 -> v7.100cu): directive 15 trace of the four LaTeX warnings at input lines 1317, 1325, 1327,
1330 (page 26, near tab:metricaudit). All four lines belong to the block v7.100ct inserted, and each contains \\S\\ref{sec:grade}; no label
sec:grade exists -- the grading panel is \\label{dr:grade} and is cited throughout as \\hyperref[dr:grade]{the grading rule}
(patch_v7100co). Cause: undefined reference. Remedy: replace every \\S\\ref{sec:grade} with the hyperref form. The remaining lines of the
trace -- microtype at preamble line 206 and the page-level boxes on pp. 53 and 57 -- are untouched here and still need their log text.
Idempotent; CRLF kept."""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"; OLD = r"\S\ref{sec:grade}"; NEW = r"\hyperref[dr:grade]{the grading rule}"
CL = "% v7.100cu (2026-10-18, chat v1.0.30): directive 15 -- four undefined references sec:grade in the v7.100ct block rerouted to dr:grade (hyperref form of v7.100co)."
def apply(T):
    n = T.count(OLD); T = T.replace(OLD, NEW); log = ["%d references sec:grade -> dr:grade" % n]
    if "% v7.100cu" not in T and n:
        L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); T = "\n".join(L); log.append("changelog")
    return T, log
def selftest():
    fx = "% v7.100ct x\nrule of \\S\\ref{sec:grade}; and \\S\\ref{sec:grade} again\n"; T, log = apply(fx); T2, _ = apply(T)
    assert "sec:grade" not in T and T.count(NEW) == 2 and T2 == T and "% v7.100cu" in T; print("selftest ok: 2 rerouted, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log = apply(T)
    print("before", hashlib.sha256(T.encode()).hexdigest()[:12]); [print("  " + x) for x in log]; print("after", hashlib.sha256(T2.encode()).hexdigest()[:12])
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
