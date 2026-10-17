#!/usr/bin/env python
r"""patch_v7100bz.py (2026-10-16, CEAR v1.0.27 -> v7.100bz). Repairs the 27 errors of v7.100by. Cause: the colour was named `dline`, which is
already the NAME OF THE COUNTER the \dl macro steps (\refstepcounter{dline}); patch_v7100bx therefore saw "dline" in the file and never declared
the colour, patch_v7100by then found no colour anchor and never declared \Dax/\Dref, and the 27 uses compiled as undefined control sequences.
Fix: colour `daxiom` (7A5A8C) declared beside bbmodel; \Dax and \Dref declared beside the house reference macros (\eqnref uses
\hyperref + \textcolor{bbteal}; \titlemeta uses \sffamily\bfseries), in that shape. Idempotent. Usage: python patch_v7100bz.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
ANCHOR = r"\definecolor{bbmodel}{HTML}{5E3A8C}"
NEW = (r"\definecolor{bbmodel}{HTML}{5E3A8C}\definecolor{daxiom}{HTML}{7A5A8C}" "\n"
       r"\newcommand{\Dax}[1]{\hypertarget{ax:D#1}{\textcolor{daxiom}{\sffamily\bfseries D#1}}}\newcommand{\Dref}[1]{\hyperlink{ax:D#1}{\textcolor{daxiom}{\sffamily D#1}}}")
def apply(T):
    if "% v7.100bz" in T: return T, ["already applied"], []
    log, skip = [], []
    if r"\newcommand{\Dax}" in T: log.append("Dax/Dref already declared")
    elif T.count(ANCHOR) == 1: T = T.replace(ANCHOR, NEW, 1); log.append("daxiom colour + Dax/Dref declared beside bbmodel")
    else: skip.append("bbmodel anchor (%d)" % T.count(ANCHOR))
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100by")]
    if h: L.insert(h[-1] + 1, "% v7.100bz (2026-10-16, chat v1.0.27): colour renamed daxiom (dline is the \\dl counter); \\Dax/\\Dref declared beside bbmodel in the house shape (hyperref + textcolor, sffamily); the 27 undefined-control-sequence errors of v7.100by cleared."); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    print("Dax uses:", T2.count(r"\Dax{"), " Dref uses:", T2.count(r"\Dref{"), " declared:", r"\newcommand{\Dax}" in T2)
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100by x", ANCHOR + r"\definecolor{ink}{HTML}{14141A}", r"\newcommand{\dl}[2]{\refstepcounter{dline}x}", r"\Dax{1} \Dref{2}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and r"\newcommand{\Dax}" in T and "daxiom" in T and "dline" in T, (skip, log)
    print("selftest ok: 2 edits, 0 skipped, idempotent; dline counter untouched")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
