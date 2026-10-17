#!/usr/bin/env python
r"""hh_fig_femrecon.py v0.1 (2026-10-17, CEAR v1.0.27) -- fig_femrecon.pdf redrawn as a visual judgement (METHOD_NOTES DS s.2).
Two hypotheses, each with a bar the eye can apply:
  H_cal : a corrected PurpleAir receptor's post26 - ctrl25 window-mean excess over Tybee agrees with the L&A T640 FEM's.
          Bar: the receptor's 95% day-bootstrap interval overlaps the FEM's. Drawn as the FEM interval shaded across the whole panel;
          a receptor whose interval touches the band passes (solid marker), one that misses it fails (hollow marker).
  H_sign: sign(delta_s) is the same under xi = 0 and xi = a_ty and both intervals exclude zero (S4 robustness to the regional term).
          Bar: both exclude zero with one sign -> supported (navy); one covers zero -> unresolved (grey); opposite signs -> refuted (rust).
          Drawn as a connected pair (slope mark) per receptor; the pair is solid when supported.
One panel per hypothesis, same row order (T640 at top as the reference), so the two bars are read down the same four rows.
Reads met/aqs_fem_vs_receptors_v1.csv and met/hh_model_basis_sensitivity_v1.csv (corrected basis pm25loc for the sensors, pm25 for the T640).
Writes met/hh_femrecon_verdicts_v1.csv (the two verdicts per receptor) so the caption's \judgement quotes the file, not the eye."""
import sys, os, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_style; hh_style.apply(); from hh_style import NAVY, RUST, GREY, INK, WHITE, PARCH
ROWS = [("FEM_1002", "fem1002", "pm25", "T640 (FEM)"), ("og", "ogeecheeton", "pm25loc", "og"), ("wv", "woodville", "pm25loc", "wv"), ("hh", "hudson", "pm25loc", "hh")]
def verdicts():
    A = pd.read_csv("met/aqs_fem_vs_receptors_v1.csv").set_index("series"); B = pd.read_csv("met/hh_model_basis_sensitivity_v1.csv")
    fem = A.loc["FEM_1002"]; out = []
    for ka, kb, basis, lab in ROWS:
        r = A.loc[ka]; cal = (r.hi >= fem.lo) and (r.lo <= fem.hi)
        d = B[(B.site == kb) & (B.basis == basis)].set_index("xi"); d0, dt = d.loc["none"], d.loc["tybee"]
        ex0, ext = (d0.lo > 0 or d0.hi < 0), (dt.lo > 0 or dt.hi < 0); same = np.sign(d0.delta) == np.sign(dt.delta)
        sign_v = "supported" if (ex0 and ext and same) else ("refuted" if (ex0 and ext and not same) else "unresolved")
        out.append(dict(receptor=lab, e=r.d_post_ctrl, e_lo=r.lo, e_hi=r.hi, H_cal="pass" if cal else "fail", d_none=d0.delta, d_none_lo=d0.lo, d_none_hi=d0.hi, d_ty=dt.delta, d_ty_lo=dt.lo, d_ty_hi=dt.hi, H_sign=sign_v))
    return pd.DataFrame(out), (fem.lo, fem.hi)
def draw(V, band, out="fig_femrecon.pdf"):
    col = {"supported": NAVY, "unresolved": GREY, "refuted": RUST}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw=dict(wspace=0.10, left=0.11, right=0.985, top=0.86, bottom=0.30), sharey=True)
    y = np.arange(len(V))[::-1]
    a.axvspan(band[0], band[1], color=PARCH, lw=0, zorder=0); a.axvline(0, color=INK, lw=0.6)
    for yi, r in zip(y, V.itertuples()):
        ok = r.H_cal == "pass"; a.plot([r.e_lo, r.e_hi], [yi, yi], color=NAVY, lw=1.4); a.plot(r.e, yi, "o", color=NAVY if ok else WHITE, mec=NAVY, mew=1.2, ms=5.5)
    a.set_yticks(y); a.set_yticklabels(V.receptor); a.set_xlabel("window-mean excess over Tybee, post26 \u2212 ctrl25 (\u00b5g m\u207b\u00b3)"); a.set_title("(a) H_cal: receptor inside the FEM interval (band)", loc="left")
    b.axvline(0, color=INK, lw=0.6)
    for yi, r in zip(y, V.itertuples()):
        c = col[r.H_sign]; solid = r.H_sign == "supported"
        b.plot([r.d_none_lo, r.d_none_hi], [yi + 0.14, yi + 0.14], color=c, lw=1.0, alpha=0.6); b.plot([r.d_ty_lo, r.d_ty_hi], [yi - 0.14, yi - 0.14], color=c, lw=1.0, alpha=0.6)
        b.plot([r.d_none, r.d_ty], [yi + 0.14, yi - 0.14], color=c, lw=1.6)
        b.plot(r.d_none, yi + 0.14, "o", color=c if solid else WHITE, mec=c, mew=1.2, ms=5); b.plot(r.d_ty, yi - 0.14, "s", color=c if solid else WHITE, mec=c, mew=1.2, ms=5)
    b.set_xlabel("\u03b4\u209b, port-sector post \u2212 pre (\u00b5g m\u207b\u00b3): \u03be = 0 (circle) to \u03be = a\u209c\u1d67 (square)"); b.set_title("(b) H_sign: one sign, both intervals off zero", loc="left")
    h = [plt.Line2D([], [], color=NAVY, marker="o", ls="none", ms=5.5, label="H_cal pass: interval meets the FEM band"), plt.Line2D([], [], color=WHITE, mec=NAVY, mew=1.2, marker="o", ls="none", ms=5.5, label="H_cal fail"),
         plt.Line2D([], [], color=NAVY, lw=1.6, marker="o", ms=5, label="H_sign supported"), plt.Line2D([], [], color=GREY, lw=1.6, marker="o", mfc=WHITE, ms=5, label="unresolved: one interval covers zero"), plt.Line2D([], [], color=RUST, lw=1.6, marker="o", mfc=WHITE, ms=5, label="refuted: signs differ")]
    fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=3, handlelength=1.8, columnspacing=1.2, fontsize=7.0)
    for ax in (a, b):
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig)
if __name__ == "__main__":
    V, band = verdicts(); V.round(3).to_csv("met/hh_femrecon_verdicts_v1.csv", index=False); print(V[["receptor", "H_cal", "H_sign"]].to_string(index=False)); print("FEM band:", [round(x, 3) for x in band])
    draw(V, band)
    try:
        import hh_figures_v3 as F3  # house QA when available
    except Exception: F3 = None
    print("drawn fig_femrecon.pdf")
