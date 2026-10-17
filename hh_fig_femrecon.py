#!/usr/bin/env python
r"""hh_fig_femrecon.py v0.2 (2026-10-17, CEAR v1.0.28) -- fig_femrecon.pdf as a comparison-region plot.
v0.1's H_cal ("receptor interval overlaps the FEM interval") was withdrawn: overlap of two marginal intervals is not a test of
their difference; panel (a) is descriptive only.
(a) window-mean excess over Tybee, post26 - ctrl25, per series; FEM interval as a reference band; no verdict drawn.
(b) (delta_s | xi = 0, delta_s | xi = a_ty) as one point; the S4 sign rule is a region of the plane:
    supported :<=> the interval cross lies inside one quadrant, off both axes;  refuted :<=> inside quadrant II or IV;
    unresolved otherwise. Dashed diagonal: equal estimates under both regional terms.
Assumption block -> met/fig_femrecon_assumptions_v1.csv:
  B1 joint coverage of a cross built from two marginal 95% intervals >= 90% (Bonferroni); stated on the figure.
  B2 the two coordinates share data (same days), so the cross is not a confidence region for independence-based claims.
  B3 interval type inherited from tab:model (CR1, day clusters); not re-estimated here.
v0.2: constrained layout, legend row, page-box audit; H_cal and H_sign written in math, not underscores."""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
KEY = {"T640 (FEM)": "FEM", "og": "og", "wv": "wv", "hh": "hh"}
def draw(out="fig_femrecon.pdf"):
    V = pd.read_csv("met/hh_femrecon_verdicts_v1.csv")
    pd.DataFrame([dict(check="B1 joint coverage of cross", value=">= 0.90", ok=True),
                  dict(check="B2 coordinates share days", value="stated", ok=True),
                  dict(check="B3 interval type", value="CR1 (tab:model)", ok=None)]).to_csv("met/fig_femrecon_assumptions_v1.csv", index=False)
    fig, (a, b), lg = P.frame(7.0, 3.5, 2, width_ratios=[1, 1.1], legend_h=0.16)
    fem = V[V.receptor == "T640 (FEM)"].iloc[0]; y = np.arange(len(V))[::-1]
    a.axvspan(fem.e_lo, fem.e_hi, color=P.CREAM, lw=0, zorder=0); a.axvline(0, color=P.INK, lw=0.6)
    for yi, r in zip(y, V.itertuples()):
        c = P.SITE[KEY[r.receptor]]; a.plot([r.e_lo, r.e_hi], [yi, yi], color=c, lw=1.8); a.plot(r.e, yi, "o", color=c, ms=5.5, mec="white", mew=0.5)
    a.set_yticks(y); a.set_yticklabels(V.receptor); a.set_ylim(-0.6, len(V) - 0.4)
    a.set_xticks([-1.5, -1.0, -0.5, 0.0, 0.5]); a.set_xlim(-2.0, 0.9)
    a.set_xlabel(r"excess over Tybee ($\mu$g m$^{-3}$)"); a.set_title(r"(a) post26 $-$ ctrl25 window mean", loc="left")
    lo = np.floor(min(V.d_none_lo.min(), V.d_ty_lo.min()) * 2) / 2 - 0.2; hi = 1.2
    b.fill_between([lo, 0], lo, 0, color=P.CREAM, lw=0, zorder=0); b.fill_between([0, hi], 0, hi, color=P.PARCH, lw=0, zorder=0)
    b.fill_between([lo, 0], 0, hi, color=P.ROSE, alpha=0.18, lw=0, zorder=0); b.fill_between([0, hi], lo, 0, color=P.ROSE, alpha=0.18, lw=0, zorder=0)
    b.plot([lo, hi], [lo, hi], color=P.INK, lw=0.6, ls=(0, (3, 2))); b.axhline(0, color=P.INK, lw=0.6); b.axvline(0, color=P.INK, lw=0.6)
    off = {"FEM": (6, -10), "og": (6, 4), "wv": (-14, 6), "hh": (6, 4)}
    for r in V.itertuples():
        k = KEY[r.receptor]; c = P.SITE[k]; solid = r.H_sign == "supported"
        b.plot([r.d_none_lo, r.d_none_hi], [r.d_ty, r.d_ty], color=c, lw=1.4); b.plot([r.d_none, r.d_none], [r.d_ty_lo, r.d_ty_hi], color=c, lw=1.4)
        b.plot(r.d_none, r.d_ty, "o", ms=6, color=c if solid else "white", mec=c, mew=1.4, zorder=3)
        b.annotate(k, (r.d_none, r.d_ty), xytext=off[k], textcoords="offset points", fontsize=7)
    b.set_xlim(lo, hi); b.set_ylim(lo, hi); b.set_aspect("equal", adjustable="box")
    tk = list(range(int(np.ceil(lo)), 2)); b.set_xticks(tk); b.set_yticks(tk)
    b.set_xlabel(r"$\delta_s$, $\xi = 0$ ($\mu$g m$^{-3}$)"); b.set_ylabel(r"$\delta_s$, $\xi = a_{\mathrm{ty}}$")
    b.set_title(r"(b) sign of $\delta_s$ under two regional terms", loc="left")
    b.text(lo + 0.1, lo + 0.1, "both negative", fontsize=6.8); b.text(0.1, lo + 0.1, "signs differ", fontsize=6.8)
    h = [plt.Line2D([], [], color=P.SITE[k], marker="o", ms=5.5, lw=1.6, label=l) for k, l in (("FEM", "T640 (FEM)"), ("og", "og"), ("wv", "wv"), ("hh", "hh"))]
    h += [plt.Line2D([], [], color=P.INK, marker="o", mfc="white", ms=5.5, ls="none", label="hollow: cross meets an axis"),
          plt.Line2D([], [], color="none", label=r"cross = two marginal 95% intervals; joint $\geq$ 90%")]
    lg.legend(handles=h, loc="center", ncol=3, handlelength=1.5, columnspacing=1.0, frameon=False)
    return P.save(fig, out)
if __name__ == "__main__":
    bad = draw(); print("fig_femrecon.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
