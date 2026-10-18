#!/usr/bin/env python
"""patch_v7100cv.py (2026-10-18, CEAR v1.0.30 -> v7.100cv). Three edits and two directive-15 justifications. Idempotent; CRLF kept.
E1 dr:grade goal line: TL flagged 'State once the rule ... give the same word the same meaning' as machine prose; rebuilt as a purpose
   clause with its consequence. E2 dr:grade Status: 'in plain terms' removed. E3 tab:metricaudit row 3 and takeaway restated on the file
   of record (aggaudit_metrics_stdout_v1.txt, 18 stations): 'all 12' -> '17 of 18', '22 of 66' -> '38 of 153', '12 stations' -> '18 stations'.
J1 microtype 'Unable to apply patch footnote on input line 206': the document has no footnote macro for microtype to patch; no output
   effect; left as is. J2 'Overfull \\vbox (3.0047pt too high) has occurred while \\output is active', p. 53: a table* page 3 pt over the text
   height, below one line of leading; left as is until the float order of \\S8 is fixed."""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
E = [(r"\dgoal{State once the rule that turns evidence into a verdict, so that a statistician, a planner, a carrier and a resident give the same word the same meaning.}",
      r"\dgoal{Fix the thresholds that convert a posterior probability, or a Bayes factor, into one of three verdicts, so that every test in this document is graded by one rule and a statistician, a planner, a carrier and a resident attach one meaning to each verdict.}"),
     (r"\dl{\textsc{Status.} Where each question of the study stands, in plain terms and with the route to its evidence, is set out in the guide for readers;",
      r"\dl{\textsc{Status.} Where each question of the study stands, with the route to its evidence, is set out in the guide for readers;"),
     ("heavy-vehicle counts per weekday at twelve TADA stations (2024-01 to 2026-09)", "heavy-vehicle counts per weekday at eighteen TADA stations (2024-01 to 2026-10)"),
     ("higher in the warm half-year at every station, with the amplitude differing between 22 of 66 station pairs", "higher in the warm half-year at 17 of 18 stations, with the amplitude differing between 38 of 153 station pairs"),
     (r"heavy per weekday, 12 stations & normal at 9, long-tailed at 051-1113 & negative at all 12: contradicted at 8, unresolved at 4;", r"heavy per weekday, 18 stations & normal family at all 18; long-tailed at 051-1113 & negative at 17 of 18: contradicted at 8, unresolved at 10;"),
     ("22 of 66 pairs interaction present & 19 of 36 site-years admissible", "38 of 153 pairs interaction present & 23 of 51 site-years admissible"),
     ("rising at 051-0700, 051-1113, 051-0129, 051-0649, 051-0509; falling at 029-0103, 029-0189, 051-0138", "rising at 051-0700, 051-1113, 051-0129, 051-0649, 051-0509; falling at 029-0103, 029-0189, 051-0138, 051-9216, 051-9828, 179-0018"),
     (r"Heavy counts: $\Delta_s<0$ at every station, 8 graded; 22 of 66 pairs with interaction; 19 of 36 site-years admissible;", r"Heavy counts: $\Delta_s<0$ at 17 of 18 stations, 8 graded; 38 of 153 pairs with interaction; 23 of 51 site-years admissible;")]
CL = "% v7.100cv (2026-10-18, chat v1.0.30): dr:grade goal and Status rebuilt (machine prose removed); tab:metricaudit restated on the 18-station file of record. Directive 15: microtype footnote-patch warning at L206 has no output effect (no footnote macro present); 3 pt overfull vbox on the table* page 53 is below one line of leading; both left as is."
def apply(T):
    if "% v7.100cv" in T: return T, ["already applied"]
    log = []
    for o, n in E:
        c = T.count(o); T = T.replace(o, n); log.append(("E %d x: " % c if c else "SKIP (anchor absent): ") + o[:50])
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
    if h: L.insert(h[-1] + 1, CL); log.append("changelog")
    return "\n".join(L), log
def selftest():
    fx = "% v7.100cu x\n" + "\n".join(o for o, _ in E) + "\n"; T, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    T2, _ = apply(T); assert T2 == T and all(n in T for _, n in E) and "stated once" not in T.lower() and "state once" not in T.lower()
    import re; body = "\n".join(n for _, n in E); assert not re.search(r"\b(register|close|ledger|carry|say|matter|name|read|plain terms)\b", re.sub(r"\\[a-zA-Z]+", " ", body), re.I)
    print("selftest ok: 8 anchors replaced, banned tokens absent, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log = apply(T)
    print("before", hashlib.sha256(T.encode()).hexdigest()[:12]); [print("  " + x) for x in log]; print("after", hashlib.sha256(T2.encode()).hexdigest()[:12])
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
