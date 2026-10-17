#!/usr/bin/env python
r"""patch_v7100cj.py -- TeX v7.100cj (2026-10-17, CEAR v1.0.28): pithy judgements.
Caption grammar (directive 17, sharpened): Object (what is drawn) -> exposition (Premise, Comparison) -> Rule -> \judgement.
The judgement is one compound sentence: posterior (or, for a descriptive figure, the decisive contrast) => verdict
=> the link of the argument it feeds. A Status sentence that repeats the judgement is removed.
Edits, located by \label and brace matching inside the enclosing float:
  fig:dosecone   Status sentence removed; judgement added (it had none)
  fig:rose       \takeaway replaced by a judgement
  fig:westside   Status sentence kept (it carries the counts), judgement added
  fig:weekend, fig:femrecon, fig:neutralslice   existing judgement replaced by a one-sentence form
The judgement is placed before the back-link. Idempotent; CRLF kept. Usage: python patch_v7100cj.py [selftest]"""
import re, sys
TEX = "hh_preliminary_analysis.tex"
J = {
"fig:dosecone": r"$\Pr(T_1>0\mid y)\ge0.95$ in three cells, each with $\Pr(T_2>0\mid y)\le0.26$ $\Rightarrow$ $H_{\mathrm{clock}}$, not $H_{\mathrm{dose}}$: counted trucks keep the receptors' daily clock without a plume's upwind--downwind signature, so L1 rests on the weekly cycle of Fig.~\ref{fig:weekend}.",
"fig:weekend": r"NO$_2$: $\Pr(\tilde C_s>0\mid y)>0.9999$ at all three receptors, declining with distance $\Rightarrow$ the weekly freight cycle reaches the neighbourhoods; PM$_{2.5}$: unresolved, with $\Pr(\tilde C_s<0.5\mid y)\ge0.99$ $\Rightarrow$ L4 measures exposure with the freight tracer.",
"fig:femrecon": r"$\Pr(H_1\mid y)\ge0.97$ at the FEM and og, $\le0.76$ at wv and hh $\Rightarrow$ the negative sign holds where the record is regulatory-grade and stays unresolved where it is not.",
"fig:neutralslice": r"wv: $\Pr(\beta>0\mid y)=0.999$ $\Rightarrow$ slope accepted; og, hh unresolved $\Rightarrow$ with Fig.~\ref{fig:dosecone}, wv's slope is the shared daily clock, not a road dose.",
"fig:rose": r"Descriptive: every site, Tybee included, peaks in the WSW--W sector, while the port sector lifts PM$_{2.5}$ only at hh under light wind $\Rightarrow$ the shared burden is corridor air, and the port test of \S7 is a near-field, light-wind test.",
"fig:westside": r"Descriptive: quarter-balanced and plain means agree within $0.23~\mu$g\,m$^{-3}$ in every complete series-year $\Rightarrow$ the west-side decline is not an artefact of seasonal coverage; its rate comes from the daily-anomaly slope of \tabref{tab:aggaudit}, not from this line.",
}
DROP_STATUS = {"fig:dosecone"}
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    raise ValueError("unbalanced braces")
def caption_span(t, label):
    k = t.find(r"\label{%s}" % label)
    if k < 0: return None
    b = max(t.rfind(r"\begin{figure}", 0, k), t.rfind(r"\begin{figure*}", 0, k))
    c = t.find(r"\caption{", b)
    if c < 0 or c > k + 4000: return None
    o = c + len(r"\caption"); z = match_brace(t, o); return o + 1, z
def macro_span(s, name):
    i = s.find("\\" + name + "{")
    if i < 0: return None
    o = i + len(name) + 1; return i, match_brace(s, o)
def edit(cap, label):
    new = "\\judgement{" + J[label] + "}"
    if new in cap: return cap, "already"
    if label in DROP_STATUS:
        m = re.search(r"\\textsc\{Status\.\}.*?(?=\\tabback|\\judgement|$)", cap, re.S)
        if m: cap = cap[:m.start()] + cap[m.end():]
    js = macro_span(cap, "judgement")
    if js: return cap[:js[0]] + new + cap[js[1] + 1:], "judgement replaced"
    ts = macro_span(cap, "takeaway")
    if ts: return cap[:ts[0]] + new + cap[ts[1] + 1:], "takeaway -> judgement"
    bs = cap.find("\\tabback")
    if bs >= 0: return cap[:bs].rstrip() + " " + new + " " + cap[bs:], "judgement inserted before back-link"
    return cap.rstrip() + " " + new, "judgement appended"
def apply(t):
    log = []
    for label in J:
        sp = caption_span(t, label)
        if sp is None: log.append(f"SKIP {label}: label or caption not found"); continue
        a, b = sp; cap, msg = edit(t[a:b], label); t = t[:a] + cap + t[b:]; log.append(f"{label}: {msg}")
    return t, log
def selftest():
    fx = ("\\begin{figure*}\\caption{\\textsc{Object.} x. \\textsc{Rule.} y. \\textsc{Status.} long status. \\tabback{sec:exact}{L}}\\label{fig:dosecone}\\end{figure*}\n"
          "\\begin{figure}\\caption{Rose. \\takeaway{old} \\tabback{sec:st}{S}}\\label{fig:rose}\\end{figure}\n"
          "\\begin{figure}\\caption{W. \\textsc{Status.} counts. \\tabback{sec:s84}{8.4}}\\label{fig:westside}\\end{figure}\n"
          "\\begin{figure*}\\caption{Wk. \\judgement{a very long {nested} judgement} \\tabback{sec:exact}{L}}\\label{fig:weekend}\\end{figure*}\n"
          "\\begin{figure}\\caption{F. \\judgement{long} \\tabback{sec:s841}{x}}\\label{fig:femrecon}\\end{figure}\n"
          "\\begin{figure}\\caption{N. \\judgement{long} \\tabback{sec:exact}{L}}\\label{fig:neutralslice}\\end{figure}\n")
    t, log = apply(fx); assert all("SKIP" not in m for m in log), log
    assert "long status" not in t and "counts" in t and "takeaway" not in t and "nested" not in t, t
    assert t.count("\\judgement{") == 6 and all(t.find("\\judgement{" + J[l]) < t.find("\\label{" + l) for l in J)
    for l in J: assert len(re.sub(r"\$.*?\$|\\[A-Za-z]+|[{}~]", " ", J[l]).split()) <= 45, l
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    print("selftest ok: 6 judgements, one sentence each (<= 45 words outside math), Status dropped where it repeated, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
