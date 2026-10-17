#!/usr/bin/env python
r"""patch_v7100cf.py -- TeX v7.100cf (2026-10-17, CEAR v1.0.28).
(1) The float whose caption carries 'QUARTER AUDIT' (Fig. 19 in TL's build; fig:westside) gets a SIGNPOST caption: the all-caps
    label, the stray 'Finding.'/'inding.' fragments and the version tag leave with the old text; its back-link is kept.
    The old caption is written to tex_staged/fig19_caption_old_v1.md first.
(2) fig:weekend: the closing limit sentence (with Karner et al. 2010 distances; bibitem added if absent) of the 7.100cd caption is replaced by the vehicle-class result
    (hh_weekend_classes: NO2 freight-specific at all three receptors; PM2.5 light-duty under the rule, with the suppression caveat).
(3) tab:programme: column widths 0.94 -> 0.90 textwidth (clears the 4.7 pt overfull box at lines 234--243).
(4) Font warning T1/lmr/m/scit: small caps inside an italic caption fall back to upright small caps, declared after the
    family file loads (AtBeginDocument), so no shape is lost.
(5) Context of 'Suppressing empty link on input line 934' written to tex_staged/line934_v1.md (lines 926-942) for the fix.
(6) The 7.100ce skip: both occurrences of the hourly-join version tag removed.
Located by content or \label; caption by brace matching; idempotent; CRLF kept."""
import re, sys, os
TEX = "hh_preliminary_analysis.tex"
WEST = (r"\textsc{Object.} Annual mean PM$_{2.5}$ at the west-side regulatory monitors, 1999--2026 (AQS 0017, 0091, 1002 FRM, 1002 T640), "
        r"one mark per series-year. \textsc{Rule.} A series-year is drawn solid $:\Longleftrightarrow$ all four quarters reach $75\%$ of the "
        r"sampling schedule; half-tone $:\Longleftrightarrow$ exactly one quarter falls short; hollow $:\Longleftrightarrow$ a hard flag "
        r"(two or more short quarters, a method splice, a year in progress, or a quarter-balanced mean that moves by more than "
        r"$0.5~\mu$g\,m$^{-3}$). No year is dropped. \textsc{Status.} Six of 49 series-years are hollow (0091: 1999, 2019; 1002 T640: 2017, "
        r"2023, 2026; 1002 FRM: 2026); every series-year with four quarters present has a quarter-balanced mean within $0.23~\mu$g\,m$^{-3}$ "
        r"of its plain mean $\Rightarrow$ the decline across the record does not rest on seasonal composition. \textsc{Limit.} The line "
        r"joining annual points is descriptive; inference on the trend uses the daily-anomaly slope of the aggregation-admissibility "
        r"panel (\tabref{tab:aggaudit}). ")
OLD_W = r"Light-duty volume also falls on weekends; the Saturday $-$ Sunday contrast is the second equation that separates the classes.}"
NEW_W = (r"Vehicle classes, both in one fit with whole-week intervals ($\mathrm{corr}(H,L)=0.77$--$0.81$, VIF $\le2.8$): NO$_2$ loads on "
         r"heavy trucks, $\Pr(\beta_H>0\mid y)\ge0.9995$ at all three receptors, with the light-duty term null "
         r"($\Pr(\beta_L>0\mid y)=0.26$--$0.67$) $\Rightarrow$ the weekly NO$_2$ cycle is a freight cycle. PM$_{2.5}$ loads on light-duty "
         r"volume, $\Pr(\beta_L>0\mid y)\ge0.998$, with $\hat\beta_H<0$; at this collinearity opposite signs can arise from suppression, "
         r"so the one-regressor fits stand beside it before PM$_{2.5}$ is assigned to a class. By day NO$_2$ falls to background within "
         r"$380$--$550$~m of a road edge while PM$_{2.5}$ mass shows ``no trend with distance'' \cite[pp.~1, 4--6]{karner2010}; a freight "
         r"cycle seen at 3.4~km and in kilometre-scale TEMPO pixels is therefore a network-scale signal of truck activity, not the plume "
         r"of one counted road (\tabref{tab:field}).}")
COLS_A = r"\begin{tabular}{@{}p{0.17\textwidth}p{0.27\textwidth}p{0.22\textwidth}p{0.28\textwidth}@{}}"
COLS_B = r"\begin{tabular}{@{}p{0.16\textwidth}p{0.26\textwidth}p{0.21\textwidth}p{0.27\textwidth}@{}}"
FONT = "\\AtBeginDocument{{\\fontencoding{T1}\\fontfamily{lmr}\\selectfont\\DeclareFontShape{T1}{lmr}{m}{scit}{<->ssub*lmr/m/sc}{}}}% small caps in italic captions -> upright small caps\n"
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    raise ValueError("unbalanced braces")
def west(t):
    if WEST[:80] in t: return t, "quarter-audit caption: already"
    for m in re.finditer(r"\\caption\{", t):
        o = m.end() - 1; z = match_brace(t, o); cap = t[o + 1:z]
        if re.search(r"quarter\s+audit", cap, re.I):
            os.makedirs("tex_staged", exist_ok=True); open("tex_staged/fig19_caption_old_v1.md", "w", encoding="utf-8").write(cap + "\n")
            back = re.findall(r"\\tabback\{[^}]*\}\{[^}]*\}", cap); bk = back[-1] if back else r"\tabback{sec:exact}{7.5\ Local computations}"
            lab = re.search(r"\\label\{([^}]+)\}", t[z:z + 400]) or re.search(r"\\label\{([^}]+)\}", cap)
            inner = re.findall(r"\\label\{[^}]+\}", cap); keep = "".join(inner)
            return t[:o + 1] + WEST + bk + keep + t[z:], f"quarter-audit caption replaced ({lab.group(1) if lab else 'label ?'}; old text in tex_staged/fig19_caption_old_v1.md)"
    return t, "SKIP quarter-audit caption: no caption contains 'quarter audit'"
def one(t, a, b, tag):
    if b in t: return t, f"{tag}: already"
    n = t.count(a)
    return (t.replace(a, b), f"{tag}: edited") if n == 1 else (t, f"SKIP {tag}: {n} hits")
def font(t):
    if "ssub*lmr/m/sc" in t: return t, "font fallback: already"
    k = t.find("\\begin{document}")
    return (t[:k] + FONT + t[k:], "font fallback: declared") if k >= 0 else (t, "SKIP font: no \\begin{document}")
BIB = (r"\bibitem{karner2010} Karner, A.~A., Eisinger, D.~S., \& Niemeier, D.~A. (2010). Near-roadway air quality: synthesizing the "
       r"findings from real-world data. \emph{Environmental Science \& Technology}, 44(14), 5334--5344." + "\n")
def bib(t):
    if r"\bibitem{karner2010}" in t: return t, "bibitem karner2010: already"
    k = t.find(r"\end{thebibliography}")
    return (t[:k] + BIB + t[k:], "bibitem karner2010: added") if k >= 0 else (t, "SKIP bibitem: no thebibliography (add karner2010 to the .bib)")
def allrep(t, a, b, tag):
    n = t.count(a)
    return (t.replace(a, b), f"{tag}: {n} edited") if n else (t, f"{tag}: already")
def apply(t):
    log = []
    for f in (bib, west, lambda s: one(s, OLD_W, NEW_W, "fig:weekend classes"), lambda s: one(s, COLS_A, COLS_B, "tab:programme widths"), font,
              lambda s: allrep(s, r"\repofile{hh_hourly_join.py} v4", r"\repofile{hh_hourly_join.py}", "hourly-join version tag (the 7.100ce skip)")):
        t, m = f(t); log.append(m)
    return t, log
def dump934(t):
    L = t.split("\n"); os.makedirs("tex_staged", exist_ok=True)
    open("tex_staged/line934_v1.md", "w", encoding="utf-8").write("\n".join(f"L{i + 1}: {L[i]}" for i in range(925, min(942, len(L)))) + "\n")
def selftest():
    fx = ("\\documentclass{article}\n\\begin{document}\n" + COLS_A + "\n\\begin{thebibliography}{9}\n\\end{thebibliography}\n"
          "\\begin{figure}\\includegraphics{fig_westside_frm.pdf}\\caption{Finding. inding. QUARTER AUDIT (v0.5): marks. \\tabback{sec:s83}{8.3\\ Dated changes}}\\label{fig:westside}\\end{figure}\n"
          "see \\repofile{hh_hourly_join.py} v4;\n\\begin{figure*}\\caption{x " + OLD_W + "\\label{fig:weekend}\\end{figure*}\n")
    t, log = apply(fx); assert all(("replaced" in m) or ("edited" in m) or ("declared" in m) or ("added" in m) for m in log), log
    assert "QUARTER" not in t and "inding." not in t and "\\tabback{sec:s83}{8.3\\ Dated changes}" in t and t.count("\\label{fig:westside}") == 1
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    print("selftest ok: quarter-audit caption rebuilt with its back-link kept, weekend class sentence, programme widths, font fallback, hourly-join tag; idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n"); dump934(t)
    t2, log = apply(t); [print(m) for m in log]; print("line-934 context -> tex_staged/line934_v1.md")
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
