#!/usr/bin/env python
r"""patch_v7100bd.py -- TeX v7.100bd (2026-10-15, chat v1.0.25).  (1) 8.3: the sector test's result after the sentence that promised it
(anchor: `its result is the next sentence here').  (2) Ban batch 2, from the live dump (met/tex_banlist_dump_v1.part1.md): exact-substring
recompositions of the `read', `carry', `name', `close' and `closes' instances whose purpose is not the instrument sense; each applied only
if its exact text occurs once (or the stated count), otherwise reported and skipped.  Domain uses are left standing by design: `closed form'
(mathematics), `closed at night' (stomata), `mill closed' and `closed 2012' (events), `open/closed' crossing status, bibitem titles, and the
\newcommand comment.  (3) changelog.  Usage: python patch_v7100bd.py [selftest]"""
import re, sys, hashlib, os
S83 = (r" The test returned what was written down: at og the exposed hours sit $0.59\,(0.16,\,1.09)\,\mu$g\,m$^{-3}$ above the unexposed "
       r"tenth and the slope within the exposed hours is $0.02\,(-0.30,\,0.32)$ per decade of $X$, so the og relation is an indicator of "
       r"whether the two roads are upwind and not a dose from them; at wv the within-exposed slope is $0.51\,(0.20,\,0.81)$ per decade and "
       r"the relation is a dose; at hh neither interval excludes zero on 984 hours (met/hh\_bridge\_neutral\_sector\_v1.csv). For og this "
       r"is the sector finding of \stmtref{S7} and \stmtref{S13} restated in the kernel's own variables, and it settles the question this "
       r"panel opened---the counted-road dose is not the og mover, on any scale---without touching \stmtref{S4}, whose open term is the "
       r"connector-side dose no counter observes.")
SUBS = [
 (r"[read with \S#2]", r"[see \S#2]", 1),
 (r"Guide for readers: read by intent", r"Guide for readers: a route by intent", 1),
 (r"\textbf{read, in this order}", r"\textbf{follow, in this order}", 1),
 (r"Read the number this way:", r"Take the number this way:", 1),
 (r"defines the quantity read on them:", r"defines the quantity measured on them:", 1),
 (r"so that every later contrast is read on a stated universe", r"so that every later contrast rests on a stated universe", 1),
 (r"humid-climate under-read of the national correction", r"humid-climate under-report of the national correction", 1),
 (r"(the humid-climate under-read of \tabref{tab:cal})", r"(the humid-climate under-report of \tabref{tab:cal})", 1),
 (r"and they are reported, not read.", r"and they are reported, not interpreted.", 1),
 (r"are restated when \repofile{met/aqs_fem_vs_receptors_v1.csv} is read.", r"are restated once \repofile{met/aqs_fem_vs_receptors_v1.csv} enters the design.", 1),
 (r"that read this table stand in", r"that interpret this table stand in", 1),
 (r"\tabref{tab:pgclass} read near zero because", r"\tabref{tab:pgclass} sit near zero because", 1),
 (r"in post26 those cells read $-0.84$ and $-0.43$", r"in post26 those cells are $-0.84$ and $-0.43$", 1),
 (r"read as an implied emission factor", r"expressed as an implied emission factor", 1),
 (r"are read inside the SO$_2$ regimes, not across them", r"are compared inside the SO$_2$ regimes, not across them", 1),
 (r"\goalbar{Read what the counted heavy-vehicle dose did", r"\goalbar{Trace what the counted heavy-vehicle dose did", 1),
 (r"are set aside from the reading;", r"are set aside from the comparison;", 1),
 (r"The dose is read by calendar month", r"The dose is tabulated by calendar month", 1),
 (r"(Brampton--Louisville, ctrl25, read;", r"(Brampton--Louisville, ctrl25, done;", 1),
 (r"is read only after $p_{05}$ is subtracted", r"is computed only after $p_{05}$ is subtracted", 1),
 (r"$\Rightarrow$ not read;", r"$\Rightarrow$ not admitted;", 1),
 (r"before any change is read,", r"before any change is admitted,", 1),
 (r"has been read for it.", r"has been consulted for it.", 1),
 (r"The analyser reads its plume against a canopy sink", r"The analyser sees its plume through a canopy sink", 1),
 (r"the chapter closes on the kernel in one line", r"the chapter ends on the kernel in one line", 1),
 (r"$\Rightarrow$ refit closes $\approx0.1$ of the gap", r"$\Rightarrow$ refit recovers $\approx0.1$ of the gap", 1),
 (r"are white and close to $\mathcal N(0,1)$", r"are white and near $\mathcal N(0,1)$", 1),
 (r"Louisville Road, the street the residents name, carries one twentieth", r"Louisville Road, the residents' own street, bears one twentieth", 1),
 (r"The streets the residents name bore fewer trucks", r"The residents' own streets bore fewer trucks", 1),
 (r"not the coefficients, carry the misfit.", r"not the coefficients, hold the misfit.", 1),
 (r"with the spread carried, is the practice", r"with the spread retained, is the practice", 1),
 (r"attributed to a named, dated source", r"attributed to an identified, dated source", 1),
 (r"to a named, dated stack shutdown", r"to an identified, dated stack shutdown", 1),
 (r"is \modref{M4} under another name.", r"is \modref{M4} restated.", 1),
 (r"code & long name & meaning", r"code & long form & meaning", 1),
]
CHANGE = r"% v7.100bd (2026-10-15, chat v1.0.25): 8.3 sector-test result (og indicator, wv dose, hh neither); ban batch 2 from the live dump: 35 exact-substring recompositions of read/carry/name/close outside their domain uses."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def main(path):
    t = open(path, encoding="utf-8").read(); print("before", len(t.split("\n")), md5(t)); n_ok = n_skip = 0
    A = "its result is the next sentence here"
    if A in t and "The test returned what was written down" not in t:
        i = t.find(A); j = t.find(").", i); j = (j + 2) if j > 0 else t.find(".", i) + 1; t = t[:j] + S83 + t[j:]; print("8.3 sector sentence inserted")
    else: print(f"8.3: anchor count {t.count(A)}, present={'The test returned' in t} -- skipped")
    for old, new, k in SUBS:
        c = t.count(old)
        if c == k: t = t.replace(old, new); n_ok += 1
        else: n_skip += 1; print(f"skipped (count {c} != {k}): {old[:60]}")
    print(f"ban batch 2: {n_ok} applied, {n_skip} skipped")
    L = t.split("\n"); cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
    if cl and CHANGE not in L: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100bc x", r"pre-registered in METHOD\_NOTES CS and its result is the next sentence here (met/a.csv, met/b.csv). Next.",
                    r"Read the number this way: x. \goalbar{Read what the counted heavy-vehicle dose did}{y} and they are reported, not read. are white and close to $\mathcal N(0,1)$ end"])
    p = "_bd_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); main(p); os.remove(p)
    assert "met/b.csv). The test returned" in u and "Take the number" in u and "Trace what" in u and "not interpreted." in u and "near $\\mathcal N" in u, u
    rx = re.compile(r"\b(read|reads|reading|ledger|carry|carries|close|closes|matter|name|names|say)\b", re.I)
    assert not rx.search(S83) and not any(rx.search(nw) for _, nw, _ in SUBS), "banned token in a replacement"
    print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
