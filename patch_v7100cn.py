#!/usr/bin/env python
r"""patch_v7100cn.py -- TeX v7.100cn (2026-10-18, CEAR v1.0.29): the L1 panel gains the third-form run and the likelihood-free comparator.
Two lines before the panel's Status line (earlier forms kept above); bibitem rubin1981 after banerjee2014; changelog. Idempotent; CRLF kept.
Usage: python patch_v7100cn.py [selftest]"""
import sys, re
TEX = "hh_preliminary_analysis.tex"
ADD = r"""\dl{\textsc{Staircase} (third form, Student-$t$ nugget with $\nu=4$, $4\times14{,}000$ iterations). The nugget down-weights $0.24\%$ of days ($0.79\%$ in the cool season) $\Rightarrow$ the data reject the heavy-tail account of the shortfall; coverage stays at $0.866$ (cool $0.860$, warm $0.955$), and ESS falls to $198$--$206$ on $\sigma$ and $A$ $\Rightarrow$ no verdict. The cool-season deficit is therefore correlated across days, not confined to single days: multi-day episodes whose variance the stationary $\sigma^2$ understates.}{\repofile{met/l1_joint3_no2_v1.csv}}
\dl{\textsc{Remedy} (likelihood-free comparator). The Bayesian bootstrap over week-blocks: $F\mid\text{data}=\sum_w\pi_w\delta_w$, $\pi\sim\mathrm{Dirichlet}(1,\dots,1)$, the limit of a Dirichlet-process prior; the estimand is the linear projection $\theta(F)=\arg\min_b\mathbb E_F[(y-x^\top b)^2]$, so no distribution is assumed for the excess, and each block of one week keeps its own serial dependence intact. Rule: FREIGHT-LINKED-BB $:\Leftrightarrow\Pr(\beta_H>0\mid\text{data})\ge0.95$; TRAFFIC-LINKED-BB on $\beta_H+\beta_L$.}{\cite{rubin1981}; \repofile{hh_l1_bb.py}}
"""
BIB = r"""\bibitem{rubin1981} D. B. Rubin, ``The Bayesian bootstrap,'' \emph{Ann. Statist.}, vol.~9, no.~1, pp.~130--134, 1981."""
CL = "% v7.100cn (2026-10-18, chat v1.0.29): L1 panel: third-form run (t nugget rejects the heavy-tail account; coverage still short; no verdict); Bayesian-bootstrap comparator set up; bibitem rubin1981."
STATUS = "\\dl{\\textsc{Status.} L1 still rests on the weekly contrast"
def apply(t):
    log = []
    if "(third form, Student" in t: log.append("L1 panel lines: already")
    else:
        k = t.find("{L1 joint model, first run"); s = t.find(STATUS, k) if k >= 0 else -1
        if s < 0: log.append("SKIP: L1 panel or its Status line not found")
        else: t = t[:s] + ADD + t[s:]; log.append("L1 panel: third-form staircase and Bayesian-bootstrap remedy inserted before Status")
    if "\\bibitem{rubin1981}" in t: log.append("bibitem rubin1981: already")
    else:
        b = t.find("\\bibitem{banerjee2014}"); b = t.find("\n", b) + 1 if b >= 0 else t.find("\\end{thebibliography}")
        if b <= 0: log.append("SKIP bibitem: no anchor")
        else: t = t[:b] + BIB + "\n" + t[b:]; log.append("bibitem rubin1981 added")
    if "% v7.100cn" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = "% v7.100cm x\n\\begin{derivation}{L1 joint model, first run: x}\n\\dl{(second form, joint fit) a}{b}\n" + STATUS + " of Fig.}{c}\n\\end{derivation}\n\\bibitem{banerjee2014} S.\n\\bibitem{z} Z.\n"
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert t.index("(second form") < t.index("(third form") < t.index(STATUS) and t.index("rubin1981} D.") < t.index("\\bibitem{z}")
    t2, _ = apply(t); assert t2 == t
    prose = re.sub(r"\\repofile\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", ADD, flags=re.S)).lower()
    for w in ("register", "ledger", "carry", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
    assert ADD.count("{") == ADD.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    print("selftest ok: two lines before Status after the second form; bibitem; idempotent; braces balanced; banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
