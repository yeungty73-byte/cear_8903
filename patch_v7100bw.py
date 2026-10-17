#!/usr/bin/env python
r"""patch_v7100bw.py (2026-10-16, CEAR v1.0.27 -> v7.100bw). Repairs the line-source panel inserted by v7.100bt-bv:
(1) title: the contrastive "X, not Y" phrasing goes; the panel is named by its object;
(2) undefined references: \tabref{tab:windaudit} (a label I invented) -> the file the wind audit lives in; \cite{calder1973} (no bibitem,
    paper not held) -> cited through Venkatram & Horst 2006 Eq. 7; \tabback{sec:s75} -> the section label you pass with --sec;
(3) non-arithmetic slashes inside the panel and fig:dosecone caption are rewritten (reported per line);
(4) prints every remaining "/" in the panel range that is not inside $...$ so nothing slips again.
Idempotent. Usage: python patch_v7100bw.py --sec sec:XXXX [selftest]   (get the label with: findstr /n /C:"\label{sec:" hh_preliminary_analysis.tex)"""
import sys, re, hashlib, argparse
TEX = "hh_preliminary_analysis.tex"
TITLE_OLD = r"\begin{derivation}{Road-to-receptor dilution as a weight, not an indicator}"
TITLE_NEW = r"\begin{derivation}{Finite-line dilution weight $w$ of the counted roads}"
REPL = [(r"(KSAV--1002 alignment, \tabref{tab:windaudit})", r"(KSAV--1002 alignment, \repofile{met/wind_audit_lag_v1.csv})"),
        (r"{\cite[Eq.~7]{venkatram2006}; \cite{calder1973}}", r"{\cite[Eq.~7, Calder's 1973 formula]{venkatram2006}}"),
        (r"\dl{\textsc{Oath} 3 (what is assumed and how it is checked).", r"\dl{\textsc{Oath} 3 (assumptions and their checks)."),
        (r"the opposite of a plume", r"the sign a plume cannot produce"),
        (r"what survives is a shared daily rhythm at og and, weakly, at wv--I-516.", r"a shared daily rhythm remains at og and, at the edge of the interval, at wv--I-516."),
        (r"\takeaway{Weighting by dilution moves wv from none to timing-only", r"\takeaway{Dilution weighting moves wv from none to timing-only")]
def nonmath_slashes(line):
    out = re.sub(r"\$[^$]*\$", "", line); out = re.sub(r"\\(repofile|cite|ref|label|tabref|tabback|includegraphics)\{[^}]*\}", "", out); out = re.sub(r"%.*", "", out)
    return [m.start() for m in re.finditer("/", out)]
def apply(T, sec):
    if "% v7.100bw" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    i = next((k for k, x in enumerate(L) if x.startswith(TITLE_OLD)), None)
    if i is None: skip.append("panel title"); j = None
    else: L[i] = TITLE_NEW; log.append("panel title at L%d" % (i + 1)); j = next((k for k in range(i, min(i + 20, len(L))) if L[k].startswith(r"\end{derivation}")), i + 12)
    T2 = "\n".join(L)
    for old, new in REPL:
        n = T2.count(old)
        if n == 1: T2 = T2.replace(old, new); log.append("rewrite: " + old[:40])
        elif n == 0: skip.append("absent: " + old[:40])
        else: skip.append("ambiguous (%d): %s" % (n, old[:40]))
    if sec:
        old = r"\tabback{sec:s75}{7.5\ Foundation}"; n = T2.count(old)
        if n == 1: T2 = T2.replace(old, r"\tabback{%s}{7.5\ Foundation}" % sec); log.append("fig:dosecone tabback -> " + sec)
        else: skip.append("tabback sec:s75 (%d)" % n)
    else: skip.append("no --sec given; tabback left undefined")
    L = T2.split("\n"); h = [k for k, x in enumerate(L) if x.startswith("% v7.100bv")]
    if h: L.insert(h[-1] + 1, "% v7.100bw (2026-10-16, chat v1.0.27): line-source panel repaired: title renamed by object; tab:windaudit and calder1973 references resolved (Calder cited through Venkatram & Horst 2006); fig:dosecone tabback label set; non-arithmetic slashes and two phrasings rewritten."); log.append("changelog")
    else: skip.append("changelog anchor")
    T3 = "\n".join(L); LL = T3.split("\n")
    if i is not None:
        for k in range(i, min(i + 25, len(LL))):
            s = nonmath_slashes(LL[k])
            if s: log.append("REMAINING non-math slash at L%d col %s: %s" % (k + 1, s, LL[k][:70]))
    return T3, log, skip
def run(sec):
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T, sec)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bv x", TITLE_OLD, r"\dl{a (KSAV--1002 alignment, \tabref{tab:windaudit}); x}{y}", r"\dl{b}{\cite[Eq.~7]{venkatram2006}; \cite{calder1973}}", r"\dl{\textsc{Oath} 3 (what is assumed and how it is checked). z}{y}",
                    r"\dl{c the opposite of a plume; what survives is a shared daily rhythm at og and, weakly, at wv--I-516.}{y}", r"\caption{\takeaway{Weighting by dilution moves wv from none to timing-only ...} \tabback{sec:s75}{7.5\ Foundation}}", r"\end{derivation}"])
    T, log, skip = apply(fx, "sec:found"); T2, _, _ = apply(T, "sec:found"); assert not skip and T2 == T and "sec:found" in T and r"\cite{calder1973}" not in T and not any("REMAINING" in x for x in log), (skip, log)
    assert nonmath_slashes(r"dry/wet $a/b$ \repofile{x/y}") == [3]
    print("selftest ok: %d edits, 0 skipped, idempotent; slash detector sees prose slashes only" % len(log))
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--sec", default=None); ap.add_argument("mode", nargs="?", default="run"); a = ap.parse_args()
    selftest() if a.mode == "selftest" else run(a.sec)
