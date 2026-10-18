#!/usr/bin/env python
r"""patch_v7100cp.py -- TeX v7.100cp (2026-10-18, CEAR v1.0.29).
E1 the grading panel (\label{dr:grade}) moves to just after the float holding \label{tab:codes} ('Codes used in the tables, each
   introduced once'), the document's abbreviations table; v7.100co could not find it by the word 'abbreviation' and left the panel at
   Table 1's old place in the Purpose section.
E2 the L1 panel gains the Bayesian-bootstrap staircase line before its Status; the Status line is replaced (old text saved to
   tex_staged/l1_status_old_v1.md), so the first three forms stay above as the methods beside it.
Idempotent; CRLF kept; SKIP lines name what was not found. Usage: python patch_v7100cp.py [selftest]"""
import os, re, sys
TEX = "hh_preliminary_analysis.tex"
SAVE = False
STAIR = r"""\dl{\textsc{Staircase} (Bayesian bootstrap over week-blocks, $4{,}000$ draws, the same design rows as the forms above). The adjacent-week residual correlation is $-0.18$ to $-0.29$; where its magnitude exceeds $0.2$ the block doubles to two weeks (pooled, wv, hh), and every pooled or receptor fit keeps at least 34 blocks. $\Pr(\beta_H>0\mid\text{data})=1.000$ pooled and at each receptor, with $\beta_H=0.31\,[0.17,0.47]\times10^{15}$~molec\,cm$^{-2}$ per standard deviation of dilution-weighted heavy volume pooled; $\Pr(\beta_L>0\mid\text{data})=0.01$--$0.22$ and $\Pr(\beta_H>\beta_L\mid\text{data})\ge0.995$ $\Rightarrow$ FREIGHT-LINKED-BB at all three receptors, with the effect attributable to combination trucks rather than cars. The cool and warm halves hold 14 and 22 blocks, fewer than the 30 the rule requires, so no seasonal verdict is drawn.}{\repofile{met/l1_bb_no2_v1.csv}; \cite{rubin1981}}
"""
NEWSTATUS = r"""\dl{\textsc{Status.} For NO$_2$ the likelihood-free fit supports L1 at all three receptors and places the effect on combination trucks; the verdict becomes class-robust once a fit with heavy trucks alone returns $\Pr(\beta_H>0\mid\text{data})\ge0.95$ as well, and the Gaussian-process forms stay without a verdict until their cool-season coverage passes.}{\hyperref[dr:grade]{the grading rule}; link L1 of the \hyperref[sec:purpose]{guide for readers}\dqed}"""
CL = "% v7.100cp (2026-10-18, chat v1.0.29): grading panel dr:grade moved after the codes table tab:codes (the document's abbreviations table); L1 panel gains the Bayesian-bootstrap staircase and an amended Status (old Status saved to tex_staged)."
START = "\\phantomsection\\label{dr:grade}"
def float_span(t, k):
    b = max(t.rfind("\\begin{table}", 0, k), t.rfind("\\begin{table*}", 0, k))
    if b < 0: return None
    end = "\\end{table*}" if t.startswith("\\begin{table*}", b) else "\\end{table}"; e = t.find(end, k)
    return (b, e + len(end)) if e > 0 else None
def apply(t):
    log = []
    s = t.find(START); c = t.find("\\label{tab:codes}")
    if s < 0: log.append("SKIP E1: grading panel not found (run patch_v7100co.py first)")
    elif c < 0: log.append("SKIP E1: tab:codes not found")
    else:
        e = t.find("\\end{derivation}", s) + len("\\end{derivation}"); block = t[s:e]; sp = float_span(t, c)
        if sp and sp[1] <= s and t[sp[1]:s].strip() == "": log.append("E1: already after tab:codes")
        elif sp:
            t = t[:s] + t[e:].lstrip("\n"); sp = float_span(t, t.find("\\label{tab:codes}"))
            t = t[:sp[1]] + "\n" + block + "\n" + t[sp[1]:]; log.append("E1 grading panel moved after tab:codes")
        else: log.append("SKIP E1: float around tab:codes not found")
    if "(Bayesian bootstrap over week-blocks" in t: log.append("E2: already")
    else:
        k = t.find("{L1 joint model, first run"); st = t.find("\\dl{\\textsc{Status.} L1 still rests on the weekly contrast", k) if k >= 0 else -1
        if st < 0: log.append("SKIP E2: L1 panel Status line not found")
        else:
            en = t.find("\\dqed}", st) + len("\\dqed}"); old = t[st:en]
            if SAVE: os.makedirs("tex_staged", exist_ok=True); open("tex_staged/l1_status_old_v1.md", "w", encoding="utf-8").write("```tex\n" + old + "\n```\n")
            t = t[:st] + STAIR + NEWSTATUS + t[en:]; log.append("E2 L1 panel: bootstrap staircase added, Status amended (old saved)")
    if "% v7.100cp" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = ("% v7.100co x\nPURPOSE\n" + START + "\n\\begin{derivation}{How every verdict}\n\\dl{a}{b}\n\\end{derivation}\nFACT\n"
          "\\begin{table}[H]\\caption{Codes used in the tables.}\\label{tab:codes}\\end{table}\nDEFN\n"
          "\\begin{derivation}{L1 joint model, first run: x}\n\\dl{(third form) z}{y}\n\\dl{\\textsc{Status.} L1 still rests on the weekly contrast of Fig.}{link L1\\dqed}\n\\end{derivation}\n")
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert t.index("\\label{tab:codes}") < t.index(START) < t.index("DEFN") and t.index("FACT") < t.index("\\label{tab:codes}"), t
    assert t.index("(third form)") < t.index("(Bayesian bootstrap") < t.index("likelihood-free fit supports") and "still rests" not in t
    t2, log2 = apply(t); assert t2 == t, log2
    for blk in (STAIR, NEWSTATUS):
        prose = re.sub(r"\\(?:cite|hyperref|repofile)(?:\[[^]]*\])?\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", blk, flags=re.S)).lower()
        for w in ("register", "ledger", "carry", "carried", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
        assert blk.count("{") == blk.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    print("selftest ok: grading panel moved after tab:codes; L1 staircase and amended Status; idempotent; braces balanced; banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    SAVE = True; raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
