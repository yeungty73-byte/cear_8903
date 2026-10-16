#!/usr/bin/env python
r"""patch_v7100be.py -- TeX v7.100be (2026-10-15, chat v1.0.25; re-emitted after the VQA redo).  (1) 8.3: fig:neutralslice placed after the
sector-test sentence (anchor: `whose open term is the connector-side dose no counter observes.'); caption ends on the Object--Diagnostic--Status
line with the verdict rule in notation; skipped if fig:neutralslice is already in the file.  (2) fig_neutral_scales (3 x 3) is not placed.
(3) changelog.  Usage: python patch_v7100be.py [selftest]"""
import re, sys, hashlib, os
FIG = "\n".join([
 r"\begin{figure}[tp]\centering\figfile{fig_neutral_slice}",
 r"\caption{Dose or indicator on the neutral slice. (a) Decile means of receptor excess against $\log_{10}X$ for og (navy), wv (rust) and hh (grey); the open marker is the lowest decile, $X\le q_{10}$, the hours in which the kernel places almost no counted-road dose because the wind is off the two roads; the dashed line is the fit within the exposed deciles. (b) The two statistics that decide, with 95\% day-block intervals: $\Delta$, exposed minus unexposed, and $\beta$, the slope within exposed hours per decade of $X$. Rule, fixed before the run: $\textsc{indicator}\Leftrightarrow 0\notin\mathrm{CI}(\Delta)\wedge 0\in\mathrm{CI}(\beta)$; $\textsc{dose}\Leftrightarrow 0\notin\mathrm{CI}(\beta)$. og: $\Delta=0.59\,(0.16,\,1.09)$, $\beta=0.02\,(-0.30,\,0.32)$, indicator; wv: $\beta=0.51\,(0.20,\,0.81)$, dose; hh: neither on 984 hours. \judgement{Object---the receptor response to the counted-road dose where the surface-layer inputs are closed. Diagnostic---the between-group difference beside the within-group slope. Status---og's response is a bearing, not a volume (\stmtref{S7}, \stmtref{S13} in the kernel's variables); wv's is a dose; \stmtref{S4} unchanged. hh\_bridge\_neutral\_sector.py v0.1; hh\_fig\_neutral\_slice.py v0.2, VQA clean.}}",
 r"\label{fig:neutralslice}\end{figure}"])
CHANGE = r"% v7.100be (2026-10-15, chat v1.0.25): fig:neutralslice placed in 8.3 after the sector-test sentence (two panels: decile means on log10 X; Delta and beta with the verdict rule in the caption); fig_neutral_scales (3x3) withdrawn unplaced."
A = "whose open term is the connector-side dose no counter observes."
def md5(s): return hashlib.md5(s.encode()).hexdigest()[:12]
def main(path):
    t = open(path, encoding="utf-8").read(); L = t.split("\n"); print("before", len(L), md5(t))
    if "fig:neutralslice" in t: print("fig:neutralslice already present -- nothing done"); return
    ix = [k for k, l in enumerate(L) if A in l]
    if len(ix) == 1:
        L.insert(ix[0] + 1, FIG); print(f"figure inserted after L{ix[0]+1}")
        cl = [k for k, l in enumerate(L) if l.startswith("% v7.100")]
        if cl: L.insert(cl[-1] + 1, CHANGE); print(f"changelog after L{cl[-1]+1}")
    else: print(f"anchor count {len(ix)} -- skipped; paste: findstr /N /C:\"no counter observes\" hh_preliminary_analysis.tex")
    t = "\n".join(L); open(path, "w", encoding="utf-8").write(t); print("after", len(L), md5(t))
def selftest():
    fx = "\n".join(["% v7.100bd x", "text " + A + "}", "next"]); p = "_be_fixture.tex"; open(p, "w", encoding="utf-8").write(fx); main(p); u = open(p, encoding="utf-8").read(); main(p); os.remove(p)
    assert u.count("fig:neutralslice") == 2 and u.index(A) < u.index(r"\begin{figure}") < u.index("next"), u
    rx = re.compile(r"\b(read|reads|reading|ledger|carry|carries|close|closes|matter|name|names|say)\b", re.I); assert not rx.search(FIG.replace("\\_", "")), rx.search(FIG)
    assert "/" not in FIG.replace("\\%", ""), "slash"; print("selftest ok")
if __name__ == "__main__": selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main("hh_preliminary_analysis.tex")
