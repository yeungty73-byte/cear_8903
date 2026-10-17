#!/usr/bin/env python
"""patch_v7100bs.py (2026-10-16, CEAR v1.0.27 -> v7.100bs). Clears the two v7.100bq Overleaf messages and shortens what caused them.
(1) Overfull hbox 56 pt at lines 1247-1258 = tab:aggaudit: the two R3 cells I wrote into `c' columns cannot break; they become one word each,
    with the detail already in the remedy column. (2) Overfull vbox 59.7 pt in output = the Staircase line of the aggregation-admissibility
    panel grew to ~10 lines and the tcolorbox cannot split; the westside sentence moves out of it into the fig:westside caption (which is
    also shortened) and the flags table. Also: fig:westside caption gains the v0.5 marker key. Idempotent. Usage: python patch_v7100bs.py [selftest]"""
import sys, hashlib, re
TEX = "hh_preliminary_analysis.tex"
R3_NS_OLD = r"& day & yes (3-day) & n/a & fails ($\chi^2$ 310--569) & redrawn v0.3"
R3_NS_NEW = r"& day & yes & n/a & fails & $\chi^2$(decile$\times$month) 310--569; redrawn v0.4"
R3_WS_OLD = r"& day & n/a & n/a & checked, 1999--2026 & six series-years"
R3_WS_NEW = r"& day & n/a & n/a & checked & 1999--2026 daily pull: six series-years"
STAIR_WS_RE = re.compile(r" Westside, on the full 1999--2026 daily pull \(83 site-years at \$\\ge50\$ days\):.*?in at least one quarter\.")
STAIR_WS_NEW = r" Westside: see the caption of Fig.~\ref{fig:westside} and \repofile{met/hh_westside_year_flags_v1.csv}."
WS_RE = re.compile(r"\\takeaway\{QUARTER AUDIT \(full daily pull, 1999--2026\):.*?\} ")
WS_NEW = (r"\takeaway{QUARTER AUDIT (1999--2026 daily pull): hollow markers are hard flags (0091 1999 and 2019; 1002 T640 2017, 2023 splice 236$\to$636, 2026; 1002 FRM 2026); "
          r"half-tone markers are years with one quarter under 75\,\% of the sampling schedule; solid markers have four quarters at schedule. Rules and counts in \repofile{met/hh_westside_year_flags_v1.csv}.} ")
CL = "% v7.100bs (2026-10-16, chat v1.0.27): overfull hbox (tab:aggaudit R3 cells shortened) and overfull vbox (Staircase westside sentence moved to the fig:westside caption, which is shortened and keyed to the v0.5 markers) cleared."
def apply(T):
    if "% v7.100bs" in T: return T, ["already applied"], []
    log, skip = [], []
    for name, old, new in (("tab:aggaudit R3 neutralslice", R3_NS_OLD, R3_NS_NEW), ("tab:aggaudit R3 westside", R3_WS_OLD, R3_WS_NEW)):
        n = T.count(old)
        if n == 1: T = T.replace(old, new); log.append(name)
        else: skip.append("%s (%d)" % (name, n))
    for name, rx, new in (("staircase westside sentence", STAIR_WS_RE, STAIR_WS_NEW), ("fig:westside caption", WS_RE, WS_NEW)):
        T2, k = rx.subn(lambda m: new, T)
        if k == 1: T = T2; log.append(name)
        else: skip.append("%s (%d)" % (name, k))
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100br")]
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
    fx = "\n".join(["% v7.100br x", "row " + R3_NS_OLD + r" x\\", "row " + R3_WS_OLD + r" y\\",
                    r"\dl{\textsc{Staircase.} A. Westside, on the full 1999--2026 daily pull (83 site-years at $\ge50$ days): of the 49 drawn series-years, six fail ... in at least one quarter.}{x}",
                    r"\caption{W. \takeaway{QUARTER AUDIT (full daily pull, 1999--2026): hard flags at ... one quarter.} \tabback{a}{b}}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and len(log) == 5 and "hollow markers" in T, (skip, log)
    print("selftest ok: 5 edits, 0 skipped, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
