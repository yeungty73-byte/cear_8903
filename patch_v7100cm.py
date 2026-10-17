#!/usr/bin/env python
r"""patch_v7100cm.py -- TeX v7.100cm (2026-10-17, CEAR v1.0.29): the L1 panel gains the second-form run and the third-form remedy.
Three lines go in before the panel's Status line (first form kept above them: new beside old). Located by the panel title; idempotent; CRLF kept.
Usage: python patch_v7100cm.py [selftest]"""
import sys, re
TEX = "hh_preliminary_analysis.tex"
ADD = r"""\dl{\textsc{Staircase} (second form, joint fit, $4\times10{,}000$ iterations, 13 held-out weeks). Mixing now passes: ESS $459$--$592$ for every parameter, $\hat R\le1.013$ ($\sigma$ and $A$ at $1.013$, the rest $\le1.009$); coverage $0.873$, below $0.90$, and by season $0.868$ (October--March) against $0.959$ (April--September), with the warm-season nugget $0.12$ of the cool one $\Rightarrow$ the shortfall is a cool-season tail, not a mixing fault, and no verdict is drawn.}{\repofile{met/l1_joint2_no2_v1.csv}}
\dl{\textsc{Note} (why the transform did not help). The fitted Yeo--Johnson power is $0.988$, and skew moves only from $1.51$ to $1.21$ $\Rightarrow$ no power of a Gaussian reproduces the excess; Gaussian days are mixed with episodic positive days, the pattern expected if shallow stable boundary layers in the cool season trap NO$_2$ near the surface.}{\cite{gneiting2002}, \S4; \repofile{l1_joint2_no2_stdout_v1.txt}}
\dl{\textsc{Remedy} (third form). A Student-$t$ nugget, $\varepsilon_i\mid\omega_i\sim N\bigl(0,\frac{\tau^2_{\mathrm{season}}}{\omega_i}\bigr)$, $\omega_i\sim\mathrm{Gamma}\bigl(\frac{\nu}{2},\frac{\nu}{2}\bigr)$, $\nu=4$ fixed before the run, so that an episodic day widens its own interval instead of every interval; and, because the two standardised classes share the weekly cycle, the joint estimand TRAFFIC-LINKED $:\Leftrightarrow$ checks pass $\wedge\ \Pr(\beta_H+\beta_L>0\mid y)\ge0.95$ stands beside FREIGHT-LINKED.}{\repofile{hh_l1_joint_v3.py}}
"""
CL = "% v7.100cm (2026-10-17, chat v1.0.29): L1 panel extended: second-form run (mixing passes, cool-season coverage fails, no verdict), why the power transform did not help, third-form remedy (t nugget, joint traffic estimand)."
STATUS = "\\dl{\\textsc{Status.} L1 still rests on the weekly contrast"
def apply(t):
    log = []
    if "(second form, joint fit" in t: log.append("L1 panel lines: already")
    else:
        k = t.find("{L1 joint model, first run"); s = t.find(STATUS, k) if k >= 0 else -1
        if s < 0: log.append("SKIP: L1 panel or its Status line not found (run patch_v7100cl.py first)")
        else: t = t[:s] + ADD + t[s:]; log.append("L1 panel: second-form staircase, transform note, third-form remedy inserted before Status")
    if "% v7.100cm" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = "% v7.100cl x\n\\begin{derivation}{L1 joint model, first run: x}\n\\dl{\\textsc{Remedy} a}{b}\n" + STATUS + " of Fig.}{c}\n\\end{derivation}\n"
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert t.index("(second form") < t.index(STATUS) and t.index("{\\textsc{Remedy} a}") < t.index("(second form")
    t2, _ = apply(t); assert t2 == t
    prose = re.sub(r"\\repofile\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", ADD, flags=re.S)).lower()
    for w in ("register", "ledger", "carry", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
    assert ADD.count("{") == ADD.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    print("selftest ok: three lines before Status, first form kept above; idempotent; braces balanced; banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
