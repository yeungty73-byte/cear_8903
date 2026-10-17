#!/usr/bin/env python
r"""patch_v7100cc.py -- TeX v7.100cc (2026-10-17, CEAR v1.0.28).
(1) fig:femrecon and fig:dosecone captions replaced by SIGNPOST captions (Object, Rule, Status) matching the v0.2 redraws;
(2) fig:weekend inserted after the fig:dosecone float, same float type. Captions cite internal anchors only (no notes files,
no version tags). Located by \label, never by caption text; caption found by brace matching inside the enclosing float.
Idempotent (a second run reports 'already'). CRLF preserved. selftest runs on a fixture."""
import re, sys
TEX = "hh_preliminary_analysis.tex"
BACK = r"\tabback{sec:exact}{Local computations}"
CAP = {
"fig:femrecon": r"""\textsc{Object.} (a) Post26 $-$ ctrl25 window-mean excess over Tybee for the FEM and the three receptors, the FEM interval shaded as reference; descriptive, no verdict. (b) Each series as the point $(\hat\delta_s\mid\xi=0,\ \hat\delta_s\mid\xi=a_{\mathrm{ty}})$, its two 95\% intervals drawn as a cross. \textsc{Rule.} S4 holds at $s$ $:\Longleftrightarrow$ the cross lies inside one quadrant, off both axes; a cross inside quadrant II or IV refutes it. \textsc{Status.} FEM, og: inside quadrant III $\Rightarrow$ negative under both regional terms. wv, hh: the cross meets the $\delta_s(\xi=a_{\mathrm{ty}})=0$ axis $\Rightarrow$ unresolved. Every point lies above the dashed diagonal $\Rightarrow$ subtracting Tybee shrinks each $|\hat\delta_s|$ (hh to $0.01$). """ + BACK,
"fig:dosecone": r"""\textsc{Object.} Each receptor--station cell as the point $(T_1,T_2)$: $T_1$ the slope of excess on the standardised dilution-weighted dose, $T_2$ the direction contrast; crosses are 3-day-block 95\% intervals; colour = receptor, shape = counted station. \textsc{Rule.} DOSE $:\Longleftrightarrow \mathrm{lo}(T_1)>0\wedge\mathrm{lo}(T_2)>0$; TIMING-ONLY $:\Longleftrightarrow \mathrm{lo}(T_1)>0\wedge 0\in[\mathrm{lo}(T_2),\mathrm{hi}(T_2)]$; NONE otherwise. \textsc{Comparison.} Full colour: fit with wind speed and stability class partialled (new); tint: unadjusted fit (old); gold ring: TIMING-ONLY under the bearing-cone test. \textsc{Status.} No cross enters the DOSE zone; og at Brampton Rd and I-516 and wv at I-516 sit in the TIMING-ONLY strip $\Rightarrow$ counted traffic shares the receptors' daily clock, while no cell shows the upwind--downwind asymmetry a road plume requires. """ + BACK,
"fig:weekend": r"""\textsc{Object.} Weekday $-$ weekend excess over Tybee, $\tilde C_s$, against distance to the nearest counted route: (a) TEMPO NO$_2$, (b) PM$_{2.5}$; full colour = month and log-wind adjusted (new), tint = raw contrast (old); whiskers = whole-week bootstrap 95\% intervals. \textsc{Premise.} Heavy-truck volume on weekends is $0.12$--$0.22$ of weekday volume at the three counted stations, a reduction fixed by freight schedules rather than by the atmosphere. \textsc{Rule.} SUPPORTED $:\Longleftrightarrow \mathrm{lo}(\tilde C_s)>0\wedge r_H\le 0.7$; NOT-DETECTED $:\Longleftrightarrow 0\in\mathrm{CI}_{95}(\tilde C_s)$. \textsc{Status.} NO$_2$: SUPPORTED at all three receptors, $\tilde C_s$ falling from $0.62$ (wv, 0.6~km) to $0.39\times10^{15}$~molec~cm$^{-2}$ (og, 3.4~km). PM$_{2.5}$: NOT-DETECTED at all three, minimum detectable contrasts $0.28$--$0.50~\mu$g~m$^{-3}$ (ticks). $\Rightarrow$ the weekly freight cycle reaches the receptors in the steep-gradient tracer; in PM$_{2.5}$ any weekly road increment lies below what the record resolves. \textsc{Limit.} Light-duty volume also falls on weekends, and TEMPO pixels span kilometres; separating the vehicle classes needs the Saturday $-$ Sunday contrast as a second equation. """ + BACK,
}
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    raise ValueError("unbalanced braces")
def env_of(t, label):
    k = t.find(r"\label{%s}" % label)
    if k < 0: return None
    b = max(t.rfind(r"\begin{figure}", 0, k), t.rfind(r"\begin{figure*}", 0, k))
    star = t.startswith(r"\begin{figure*}", b); end_tok = r"\end{figure*}" if star else r"\end{figure}"
    e = t.find(end_tok, k) + len(end_tok); return b, e, star
def set_caption(t, label, cap):
    r = env_of(t, label)
    if r is None: return t, f"SKIP {label}: label not found"
    b, e, _ = r; env = t[b:e]
    if cap[:60] in env: return t, f"{label}: already"
    c = env.find(r"\caption{")
    if c < 0: return t, f"SKIP {label}: no caption"
    o = c + len(r"\caption"); z = match_brace(env, o)
    new = env[:o] + "{" + cap + "}" + env[z + 1:]
    if r"\label{%s}" % label not in new: new = new[:o] + "{" + cap + r"}\label{%s}" % label + env[z + 1:]
    return t[:b] + new + t[e:], f"{label}: caption replaced at char {b}"
def insert_weekend(t):
    if r"\label{fig:weekend}" in t: return t, "fig:weekend: already"
    r = env_of(t, "fig:dosecone")
    if r is None: return t, "SKIP fig:weekend: anchor fig:dosecone not found"
    b, e, star = r; name = "figure*" if star else "figure"
    block = ("\n\\begin{%s}[tp]\n\\centering\n\\includegraphics[width=\\linewidth]{fig_weekend.pdf}\n\\caption{%s}\\label{fig:weekend}\n\\end{%s}\n"
             % (name, CAP["fig:weekend"], name))
    return t[:e] + block + t[e:], f"fig:weekend inserted after fig:dosecone ({name})"
def apply(t):
    log = []
    for lab in ("fig:femrecon", "fig:dosecone"):
        t, m = set_caption(t, lab, CAP[lab]); log.append(m)
    t, m = insert_weekend(t); log.append(m); return t, log
def selftest():
    fx = ("x\n\\begin{figure*}[tp]\\centering\\includegraphics{fig_dose_cone.pdf}\\caption{Old {nested} words.\\tabback{sec:exact}{L}}\\label{fig:dosecone}\\end{figure*}\n"
          "\\begin{figure}[tp]\\includegraphics{fig_femrecon.pdf}\\caption{Two hypotheses \\label{fig:femrecon}}\\end{figure}\n")
    t, log = apply(fx); assert all("replaced" in m or "inserted" in m for m in log), log
    assert t.count("\\label{fig:femrecon}") == 1 and "\\begin{figure*}[tp]\n\\centering\n\\includegraphics[width=\\linewidth]{fig_weekend.pdf}" in t
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    print("selftest ok: 2 captions replaced by label, fig:weekend inserted in the same float type, second pass unchanged")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n"); n0 = t.count("\n")
    t2, log = apply(t); [print(m) for m in log]
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8")); print(f"lines {n0} -> {t2.count(chr(10))}")
