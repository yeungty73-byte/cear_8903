#!/usr/bin/env python
r"""patch_v7100cc.py -- TeX v7.100cc (2026-10-17, CEAR v1.0.28).
(1) fig:femrecon and fig:dosecone captions replaced by SIGNPOST captions (Object, Rule, Old beside new, Status) matching the
v0.2 redraws; (2) fig:weekend inserted after the fig:dosecone float, same float type. Captions are located by brace matching
from the \caption nearest the label inside the same float, so no anchor text is needed. Idempotent (marker v7.100cc).
Usage: python patch_v7100cc.py --selftest | python patch_v7100cc.py [hh_preliminary_analysis.tex]"""
import re, sys
MARK = "% v7.100cc"
CAP = {
"fig:femrecon": r"""\textsc{Object.} (a) Window-mean excess over Tybee, post26 $-$ ctrl25, per series; band: the T640 FEM interval. Descriptive: overlap of two marginal intervals does not bound their difference, so no calibration verdict is drawn. (b) $\bigl(\hat\delta_s\mid\xi=0,\ \hat\delta_s\mid\xi=a_{\mathrm{ty}}\bigr)$ as one point with its interval cross (two marginal 95\% intervals; joint coverage $\ge 90\%$). \textsc{Rule} (\stmtref{S4}). supported $:\Leftrightarrow$ the cross lies inside one quadrant, off both axes; refuted $:\Leftrightarrow$ inside quadrant II or IV; unresolved otherwise. \textsc{Status.} FEM, og: supported, both negative. wv, hh: unresolved, each cross meets $\delta=0$ under $\xi=a_{\mathrm{ty}}$. Every point lies above the dashed diagonal $\Rightarrow$ subtracting the Tybee term moves each $\hat\delta_s$ toward zero. \tabback{sec:exact}{Local computations}""",
"fig:dosecone": r"""\textsc{Object.} Each receptor--station cell as one point $(T_1,T_2)$: $T_1$, slope of receptor excess on the standardised dilution-weighted dose; $T_2$, direction contrast; crosses: marginal 95\% intervals, 3-day calendar blocks, joint coverage $\ge 90\%$. \textsc{Rule} (METHOD\_NOTES DM \S3). DOSE $:\Leftrightarrow \underline{T_1}>0\wedge\underline{T_2}>0$; TIMING-ONLY $:\Leftrightarrow \underline{T_1}>0\wedge 0\in[\underline{T_2},\overline{T_2}]$; NONE otherwise. \textsc{Old beside new.} Tint: unadjusted fit; full colour: $\log U$ and stability class partialled; gold ring: bearing-cone verdict TIMING-ONLY. \textsc{Status.} No cell enters the DOSE zone; og--Brampton, og--I-516 and wv--I-516 lie in the TIMING-ONLY strip after adjustment. \tabback{sec:exact}{Local computations}""",
}
WEEKEND = r"""\textsc{Object.} $\tilde C_s$: weekday minus weekend mean of the receptor excess over Tybee, adjusted for month and $\log U$, against distance to the nearest counted route; (a) TEMPO NO$_2$, (b) corrected PurpleAir PM$_{2.5}$; tint: raw contrast; intervals: whole calendar weeks resampled. \textsc{Instrument.} Heavy (FHWA 8--13) weekend volume $=0.12$--$0.22\times$ weekday at the three counted stations. \textsc{Rule} (METHOD\_NOTES DV \S2). SUPPORTED $:\Leftrightarrow \underline{\tilde C_s}>0\wedge r_H\le 0.7$; NOT-DETECTED $:\Leftrightarrow 0\in[\underline{\tilde C_s},\overline{\tilde C_s}]$. \textsc{Status.} NO$_2$: SUPPORTED at wv, hh, og, ordered by distance ($0.62$, $0.59$, $0.39\times10^{15}$ molec cm$^{-2}$). PM$_{2.5}$: NOT-DETECTED at all three; $\mathrm{MDI}_s=0.28$--$0.50\ \mu$g m$^{-3}$. \textsc{Limit.} The weekly cycle also moves light vehicles; the heavy share of $\tilde C_s$ is not separated here (METHOD\_NOTES DW \S2). \tabback{sec:exact}{Local computations}"""
def match(t, i):
    d = 0
    for k in range(i, len(t)):
        if t[k] == "{" and t[k - 1] != "\\": d += 1
        elif t[k] == "}" and t[k - 1] != "\\":
            d -= 1
            if d == 0: return k
    raise ValueError("unbalanced braces")
def float_of(t, label):
    i = t.find("\\label{%s}" % label)
    if i < 0: raise SystemExit(f"label {label} not found")
    b = max(t.rfind("\\begin{figure*}", 0, i), t.rfind("\\begin{figure}", 0, i)); env = "figure*" if t.startswith("\\begin{figure*}", b) else "figure"
    e = t.find("\\end{%s}" % env, i) + len("\\end{%s}" % env); return b, e, env, i
def recap(t, label, new):
    b, e, env, i = float_of(t, label); j = t.find("\\caption", b, e)
    k = j + len("\\caption")
    if t[k] == "[": k = t.find("]", k) + 1
    end = match(t, k); inside = b <= i and k < i < end
    body = new + (" \\label{%s}" % label if inside else "")
    return t[:k] + "{" + body + "}" + t[end + 1:]
def apply(t):
    if MARK in t: return t, "already v7.100cc"
    for lab, cap in CAP.items(): t = recap(t, lab, cap)
    if "\\label{fig:weekend}" not in t:
        b, e, env, _ = float_of(t, "fig:dosecone"); w = "\\textwidth" if env == "figure*" else "\\linewidth"
        fig = (f"\n\\begin{{{env}}}[tp]\\centering\\includegraphics[width={w}]{{fig_weekend.pdf}}\n\\caption{{{WEEKEND}}}\\label{{fig:weekend}}\n\\end{{{env}}}\n")
        t = t[:e] + fig + t[e:]
    return MARK + "\n" + t, "2 captions replaced, fig:weekend inserted"
def selftest():
    T = ("x\n\\begin{figure*}[tp]\\includegraphics{a}\n\\caption{Two hypotheses on one record, {nested} text.}\\label{fig:femrecon}\n\\end{figure*}\n"
         "\\begin{figure}[tp]\\includegraphics{b}\\caption[s]{The foundation test twice \\label{fig:dosecone}}\\end{figure}\ny\n")
    t2, m = apply(T); assert "Two hypotheses" not in t2 and "foundation test twice" not in t2, t2
    assert t2.count("\\label{fig:dosecone}") == 1 and t2.count("\\label{fig:femrecon}") == 1 and "\\label{fig:weekend}" in t2
    assert t2.index("fig:weekend") > t2.index("fig:dosecone") and "\\linewidth" in t2.split("fig:dosecone")[1]
    assert apply(t2)[1] == "already v7.100cc"; print("selftest ok:", m, "; idempotent; label kept when inside caption")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    p = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"; raw = open(p, "rb").read(); crlf = b"\r\n" in raw
    t = raw.decode("utf-8").replace("\r\n", "\n"); n0 = t.count("\n"); t2, m = apply(t)
    open(p, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8")); print(p, n0, "->", t2.count("\n"), "lines:", m)
