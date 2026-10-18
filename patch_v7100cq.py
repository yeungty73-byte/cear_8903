#!/usr/bin/env python
r"""patch_v7100cq.py -- TeX v7.100cq (2026-10-18, CEAR v1.0.29): the one-class bootstrap fits enter the L1 panel and its Status.
E1 a staircase line for the heavy-only and light-only fits goes before the Status line; E2 the Status clause that waited on that check
is restated with its result. Idempotent; CRLF kept. Usage: python patch_v7100cq.py [selftest]"""
import re, sys
TEX = "hh_preliminary_analysis.tex"
ADD = r"""\dl{\textsc{Staircase} (one class at a time, same week-block weights). With heavy trucks alone, $\Pr(\beta_H>0\mid\text{data})=1.000$ pooled and at each receptor, $\beta_H=0.24\,[0.17,0.31]\times10^{15}$~molec\,cm$^{-2}$ pooled, $0.59$--$0.87$ of the joint coefficient; with cars alone the coefficient is also positive ($\Pr\ge0.9998$), because cars share the weekly cycle, and only the joint fit separates the two, in favour of the trucks $\Rightarrow$ the heavy-truck sign does not depend on holding cars fixed, so the verdict is class-robust.}{\repofile{met/l1_bb_r11_no2_v1.csv}}
"""
OLD = r"""the verdict becomes class-robust once a fit with heavy trucks alone returns $\Pr(\beta_H>0\mid\text{data})\ge0.95$ as well, and"""
NEW = r"""a fit with heavy trucks alone keeps that sign at every receptor, so the verdict is class-robust, and"""
CL = "% v7.100cq (2026-10-18, chat v1.0.29): L1 panel: one-class bootstrap fits written in (heavy-only keeps the sign everywhere, 0.59-0.87 of the joint size); Status: class-robust."
STATUS = "\\dl{\\textsc{Status.} For NO$_2$ the likelihood-free fit supports L1"
def apply(t):
    log = []
    if "(one class at a time" in t: log.append("E1: already")
    else:
        s = t.find(STATUS)
        if s < 0: log.append("SKIP E1: L1 Status line not found (run patch_v7100cp.py first)")
        else: t = t[:s] + ADD + t[s:]; log.append("E1 one-class staircase inserted before Status")
    if NEW in t: log.append("E2: already")
    elif t.count(OLD) == 1: t = t.replace(OLD, NEW); log.append("E2 Status restated: class-robust")
    else: log.append("SKIP E2: Status clause found %d times" % t.count(OLD))
    if "% v7.100cq" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = "% v7.100cp x\n\\dl{(Bayesian bootstrap) a}{b}\n" + STATUS + " at all three receptors and places the effect on combination trucks; " + OLD + " the Gaussian forms.}{c\\dqed}\n"
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert t.index("(Bayesian bootstrap)") < t.index("(one class at a time") < t.index(STATUS) and NEW in t and OLD not in t
    t2, _ = apply(t); assert t2 == t
    for blk in (ADD, NEW):
        prose = re.sub(r"\\(?:cite|hyperref|repofile)(?:\[[^]]*\])?\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", blk, flags=re.S)).lower()
        for w in ("register", "ledger", "carry", "carried", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
        assert blk.count("{") == blk.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    print("selftest ok: one-class staircase before Status, Status restated, idempotent, braces balanced, banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
