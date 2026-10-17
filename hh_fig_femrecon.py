#!/usr/bin/env python
r"""hh_fig_femrecon.py v0.2 (2026-10-17, CEAR v1.0.28) -- fig_femrecon.pdf redrawn as a comparison-region plot.
v0.1 drew H_cal as "receptor interval overlaps the FEM interval"; overlap of two marginal intervals does not test their
difference, so panel (a) is now descriptive only and carries no verdict.
(a) Object: window-mean excess over Tybee, post26 - ctrl25, per series; FEM interval as a reference band.
(b) Object: (delta_s | xi = 0, delta_s | xi = a_ty) as one point in the plane. The S4 sign rule is a region of that plane:
    supported  :<=> the whole interval cross lies in one quadrant off both axes (III = both negative);
    refuted    :<=> the cross lies in quadrant II or IV (signs differ);  unresolved otherwise (cross meets an axis).
    Dashed diagonal: delta(xi = 0) = delta(xi = a_ty); vertical distance from it = the share the regional term removes.
Reads met/hh_femrecon_verdicts_v1.csv."""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
KEY = {"T640 (FEM)": "FEM", "og": "og", "wv": "wv", "hh": "hh"}
def draw(out="fig_femrecon.pdf"):
    V = pd.read_csv("met/hh_femrecon_verdicts_v1.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 3.3), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.30, left=0.125, right=0.985, top=0.88, bottom=0.21))
    fem = V[V.receptor == "T640 (FEM)"].iloc[0]; y = np.arange(len(V))[::-1]
    a.axvspan(fem.e_lo, fem.e_hi, color=P.CREAM, lw=0, zorder=0); a.axvline(0, color=P.INK, lw=0.6)
    for yi, r in zip(y, V.itertuples()):
        c = P.SITE[KEY[r.receptor]]; a.plot([r.e_lo, r.e_hi], [yi, yi], color=c, lw=1.8); a.plot(r.e, yi, "o", color=c, ms=5.5, mec="white", mew=0.5)
    a.set_yticks(y); a.set_yticklabels(V.receptor); a.set_xlabel(r"excess over Tybee, post26 $-$ ctrl25 ($\mu$g m$^{-3}$)")
    a.set_xticks([t for t in (-1.5, -1.0, -0.5, 0.0, 0.5) if V.e_lo.min() - 0.2 <= t <= V.e_hi.max() + 0.2])
    a.set_title("(a) window-mean excess (descriptive)", loc="left"); a.text(fem.e_hi, y[0] + 0.42, " FEM interval", fontsize=6.8, va="center", ha="left")
    lo = min(V.d_none_lo.min(), V.d_ty_lo.min()) - 0.2; hi = max(V.d_none_hi.max(), V.d_ty_hi.max()) + 0.25
    b.fill_between([lo, 0], lo, 0, color=P.CREAM, lw=0, zorder=0); b.fill_between([0, hi], 0, hi, color=P.PARCH, lw=0, zorder=0)
    b.fill_between([lo, 0], 0, hi, color=P.ROSE, alpha=0.18, lw=0, zorder=0); b.fill_between([0, hi], lo, 0, color=P.ROSE, alpha=0.18, lw=0, zorder=0)
    b.plot([lo, hi], [lo, hi], color=P.INK, lw=0.6, ls=(0, (3, 2))); b.axhline(0, color=P.INK, lw=0.6); b.axvline(0, color=P.INK, lw=0.6)
    for r in V.itertuples():
        c = P.SITE[KEY[r.receptor]]; solid = r.H_sign == "supported"
        b.plot([r.d_none_lo, r.d_none_hi], [r.d_ty, r.d_ty], color=c, lw=1.4); b.plot([r.d_none, r.d_none], [r.d_ty_lo, r.d_ty_hi], color=c, lw=1.4)
        b.plot(r.d_none, r.d_ty, "o", ms=6, color=c if solid else "white", mec=c, mew=1.4, zorder=3)
        b.annotate(KEY[r.receptor], (r.d_none, r.d_ty), xytext=(5, 4), textcoords="offset points", fontsize=7, color=P.INK)
    b.set_xlim(lo, hi); b.set_ylim(lo, hi); b.set_aspect("equal", adjustable="box")
    tk = list(range(int(np.ceil(lo)), int(np.floor(hi)) + 1)); b.set_xticks(tk); b.set_yticks(tk)
    b.set_xlabel(r"$\delta_s$ with $\xi = 0$ ($\mu$g m$^{-3}$)"); b.set_ylabel(r"$\delta_s$ with $\xi = a_{\mathrm{ty}}$")
    b.set_title(r"(b) sign of $\delta_s$ under two regional terms", loc="left")
    b.text(lo + 0.08, lo + 0.08, "both negative", fontsize=6.8, va="bottom"); b.text(0.06, lo + 0.08, "signs differ", fontsize=6.8, va="bottom")
    bad = P.audit(fig); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig); return bad
if __name__ == "__main__":
    bad = draw(); print("fig_femrecon.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
