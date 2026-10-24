r"""patch_v7100az.py -- CEAR TeX v7.100ay -> v7.100az (2026-10-15, chat v1.0.24). (1) the Network-shift dlw's se clause -> stationary bootstrap, cited;
(2) bibitem politisromano1994 after kennedyohagan2001 (or stull2015 if absent). Each step skips with a report if its anchor is not unique. Refuses to run twice."""
import hashlib, sys
F = "hh_preliminary_analysis.tex"
A = 'sampling variance inflated by $\\frac{1+\\rho}{1-\\rho}$ with pooled weekly $\\rho=0.14$'
N = 'sampling variance by the stationary bootstrap of \\cite{politisromano1994} (geometric blocks of mean three weeks, circular; the AR(1) inflation of the first run under-covered at lag 2 in 19 of 61 station-windows)'
BIB = "\\bibitem{politisromano1994} D. N. Politis and J. P. Romano, ``The stationary bootstrap,'' \\emph{J. Amer. Statist. Assoc.}, vol.~89, no.~428, pp.~1303--1313, 1994."
CH = "% v7.100az (2026-10-15, chat v1.0.24): Network-shift dlw se clause -> stationary bootstrap (Politis-Romano 1994) after the lag-2 finding of hh_network_shift v0.1.3; bibitem politisromano1994."
def main():
    t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
    if "v7.100az (2026-10-15" in t: sys.exit("already present -- nothing done")
    c = t.count(A); print("  se clause anchor x%d%s" % (c, "" if c == 1 else " -- skipped (the dlw has been rewritten; paste findstr /N /C:\"Network shift\" hh_preliminary_analysis.tex)")); t = t.replace(A, N) if c == 1 else t
    L = t.split("\n")
    if "bibitem{politisromano1994}" not in t:
        ib = [i for i, l in enumerate(L) if l.lstrip().startswith("\\bibitem{kennedyohagan2001}")] or [i for i, l in enumerate(L) if l.lstrip().startswith("\\bibitem{stull2015}")]
        if len(ib) == 1: L.insert(ib[0] + 1, BIB); print("  bibitem inserted")
        else: print("  bibitem anchor not found -- add by hand")
    ich = max(i for i, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CH); t = "\n".join(L)
    open(F, "w", encoding="utf-8", newline="\n").write(t); print("after: ", len(t), hashlib.sha1(t.encode()).hexdigest()[:12], "| changelog after L%d" % (ich + 1))
def selftest():
    global F; F = "_fx_az.tex"; open(F, "w", encoding="utf-8", newline="\n").write("\n".join(["% v7.100ay: z", "x " + A + " y", "\\bibitem{kennedyohagan2001} K", "end"])); main(); s = open(F, encoding="utf-8").read()
    assert N in s and "bibitem{politisromano1994}" in s; import os; os.remove(F); print("selftest ok")
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
