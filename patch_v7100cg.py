#!/usr/bin/env python
r"""patch_v7100cg.py -- TeX v7.100cg (2026-10-17, CEAR v1.0.28).
(1) \judgement restyled to stand apart from the R, M, D and A families. Colour by CIELAB analysis against the house hues
    (orchid 345, model 310, daxiom 315, stblue 283, crimson 31, remedy 74, sage 138, teal 180): the open window is
    200-270 deg. jedge 185C78 = bbsky (P19) deepened one lightness step: hue 244, minimum gap 39 deg, white-on-jedge 7.4:1;
    jink 15516A (same hue, 8.7:1 on white) for the judgement text. Shape differs too: a filled badge, not a framed box.
(2) A \textsc{Warrant} line inserted before the Status line of the finite-line dilution panel: states why T1', T2' decide,
    why the unadjusted T2 = 0.34 is a light-wind confound, and how the Rule line maps the numbers to the verdict.
(3) The 'Guide for readers: a route by intent' body replaced by \input{sec_guide_v2} (hh_guide_build.py), keeping the
    box and its title; the old body is saved to tex_staged/guide_old_v1.md. If the enclosing box cannot be found the step
    is skipped and 3000 characters of context go to tex_staged/guide_context_v1.md.
Idempotent; CRLF kept; 'selftest' runs on fixtures."""
import re, sys
TEX = "hh_preliminary_analysis.tex"
JUDGE = (r"\definecolor{jedge}{HTML}{185C78}\definecolor{jink}{HTML}{15516A}% judgement badge: hue 244, gap 39 deg to house hues" "\n"
         r"\DeclareRobustCommand{\judgement}[1]{\ \colorbox{jedge}{\rule[-0.25ex]{0pt}{1.9ex}\textcolor{white}{\sffamily\bfseries\scriptsize JUDGEMENT}}\,{\color{jink}$\vdash$\ #1}}")
WARRANT = (r"\dl{\textsc{Warrant} (why these numbers decide). (W1) A port-free cell has one counted source, the road, so a road plume predicts $T_1>0$ (excess rises with the dilution-weighted dose) $\wedge$ $T_2>0$ (the rise is larger with the receptor downwind). "
           r"(W2) $w\propto U^{-1}$ $\Rightarrow$ high-$w$ hours are light-wind hours, in which excess and traffic co-vary through a shallow mixed layer alone $\Rightarrow$ $T_2$ identifies direction only after $\log U$ and stability class are partialled out, written $T_1',T_2'$. "
           r"(W3) wv--Louisville: unadjusted $T_2=0.34\,[0.13,0.57]$ $\to$ $T_2'=0.07\,[-0.18,0.32]$ while $T_1'=-0.051\,[-0.092,-0.004]<0$ $\Rightarrow$ the W2 confound removed, not a direction signal lost. "
           r"(W4) $\neg\bigl(\mathrm{lo}(T_1')>0\wedge\mathrm{lo}(T_2')>0\bigr)$ at both port-free cells $\Rightarrow$ the \textsc{Rule} line returns no dose.}")
STATUS_KEY = r"\dl{\textsc{Status} (two runs of 2026-10-16"
GUIDE_KEY = "Guide for readers: a route by intent"
def match(t, i, o="{", c="}"):
    d = 0
    for j in range(i, len(t)):
        if t[j] == o and t[j - 1] != "\\": d += 1
        elif t[j] == c and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    raise ValueError("unbalanced")
def judgement(t):
    if r"\definecolor{jedge}" in t: return t, "judgement: already"
    m = re.search(r"\\DeclareRobustCommand\{\\judgement\}\[1\]\{", t)
    if not m: return t, "SKIP judgement: macro not found"
    z = match(t, m.end() - 1); e = t.find("\n", z); e = len(t) if e < 0 else e
    return t[:m.start()] + JUDGE + t[e:], "judgement: restyled (badge jedge 185C78, text jink 15516A)"
def warrant(t):
    if r"\textsc{Warrant} (why these numbers decide)" in t: return t, "warrant: already"
    k = t.find(STATUS_KEY)
    if k < 0 or t.count(STATUS_KEY) != 1: return t, f"SKIP warrant: status line hits {t.count(STATUS_KEY)}"
    z = match(t, k + 3); two = t[z + 1:z + 2] == "{"
    w = WARRANT + ("{Fig.~\\ref{fig:dosecone}}" if two else "")
    return t[:k] + w + "\n" + t[k:], f"warrant: inserted before the dilution-panel Status ({'two' if two else 'one'}-argument form)"
def guide(t):
    if r"\input{sec_guide_v2}" in t: return t, "guide: already"
    g = t.find(GUIDE_KEY)
    if g < 0: return t, "SKIP guide: title not found"
    b = max(t.rfind(r"\begin{", 0, g), 0); env = re.match(r"\\begin\{([^}]+)\}", t[b:])
    if not env or env.group(1) in ("document",):
        open("tex_staged/guide_context_v1.md", "w", encoding="utf-8").write(t[max(0, g - 1500):g + 1500]); return t, "SKIP guide: no enclosing box; context dumped"
    name = env.group(1); p = b + env.end()
    if p < len(t) and t[p] == "[": p = match(t, p, "[", "]") + 1
    if g > p: p = t.find("\n", g) + 1
    e = t.find(r"\end{%s}" % name, p)
    if e < 0: return t, "SKIP guide: end of box not found"
    open("tex_staged/guide_old_v1.md", "w", encoding="utf-8").write(t[p:e])
    return t[:p] + "\n\\input{sec_guide_v2}\n" + t[e:], f"guide: body of {name} replaced by \\input{{sec_guide_v2}} (old body saved)"
def apply(t):
    log = []
    for f in (judgement, warrant, guide):
        t, m = f(t); log.append(m)
    return t, log
def selftest():
    import os; os.makedirs("tex_staged", exist_ok=True)
    fx = ("\\DeclareRobustCommand{\\judgement}[1]{\\ \\textcolor{bbnavy}{\\bfseries Judgement.}\\ #1}% v7.73\n"
          "\\begin{tcolorbox}[title={\\bfseries " + GUIDE_KEY + "}]\nold routes\n\\end{tcolorbox}\n"
          "\\dl{\\textsc{Rule}.}\n" + STATUS_KEY + ", 17 h). Port-free cells: wv.}{src}\n")
    t, log = apply(fx); assert all(("restyled" in m) or ("inserted" in m) or ("replaced" in m) for m in log), log
    assert "two-argument" in log[1] and t.count("\\input{sec_guide_v2}") == 1 and "old routes" not in t and "JUDGEMENT" in t
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    print("selftest ok: judgement badge, warrant before Status (argument form matched), guide body -> \\input; idempotent")
if __name__ == "__main__":
    import os; os.makedirs("tex_staged", exist_ok=True)
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
