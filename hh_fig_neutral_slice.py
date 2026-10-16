#!/usr/bin/env python
r"""hh_fig_neutral_slice.py v0.2 (2026-10-15, CEAR v1.0.25) -- fig_neutral_slice.pdf for 8.3; v0.2 passes hh_style.audit (v0.1 did not:
titles off page, legend colliding with titles, mathtext glyph gaps flagged as kerning).  One question: on the neutral slice, is the receptor's
response to the counted-road dose a dose or an indicator?  (a) decile means of excess on log10 X for og (navy), wv (rust), hh (grey, 984 h);
open marker = lowest decile (X <= q10, unexposed); dashed = least-squares fit within exposed deciles.  (b) Delta (square) and beta (circle)
with 95% day-block intervals from hh_bridge_neutral_sector.py; verdicts printed beside each pair.  The rule is in the caption:
INDICATOR <=> 0 notin CI(Delta) and 0 in CI(beta); DOSE <=> 0 notin CI(beta).  Unicode glyphs instead of mathtext so the glyph-gap audit
measures real kerning.  The script runs hh_style.audit on its own output and exits 1 if flagged.
Usage: python hh_fig_neutral_slice.py [--live]   (--live recomputes deciles through hh_bridge_neutral_log.build and reads met/hh_bridge_neutral_sector_v1.csv)"""
import sys, argparse, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_style; hh_style.apply(); from hh_style import NAVY, RUST, GREY, INK, WHITE
DEC = {"og": ([-3.6321,-3.2836,-3.0985,-2.9014,-2.7119,-2.4964,-2.3641,-2.2607,-2.1248,-1.2843],[-0.67,-0.08,-0.15,0.08,-0.23,-0.23,0.13,0.19,-0.46,0.02]),
       "wv": ([-3.0936,-2.7409,-2.3699,-2.0999,-1.9759,-1.8619,-1.7102,-1.3695,-0.9183,-0.7690],[-0.54,-0.67,0.15,-0.49,-0.10,-0.19,0.01,0.35,0.40,0.45]),
       "hh": ([-3.4621,-3.1053,-2.8095,-2.5604,-2.3532,-2.2430,-2.0609,-1.8514,-1.5000,-1.1931],[-0.95,-0.90,0.68,-0.49,-0.64,-0.13,0.22,0.37,0.61,-0.95])}
SECT = {"og": (0.591,0.156,1.086,0.022,-0.296,0.323,"INDICATOR"), "wv": (0.525,0.168,0.911,0.508,0.201,0.811,"DOSE"), "hh": (0.810,-0.015,1.454,0.153,-0.517,0.914,"NEITHER")}
Q10 = {"og": 0.000275, "wv": 0.001149, "hh": 0.000455}
def live():
    import pandas as pd, hh_bridge_neutral_log as LG
    class A: umin = 5.0; z0 = 0.0; B = 400; x0 = 1e-4
    h, xcols, z0k, N, Bst = LG.build(A()); neu = (h.pg_class == 4) & (h.ws_ms >= 5.0) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool)); dec = {}
    for s in Bst.SITES:
        d = h.loc[neu & h[xcols[s]].notna() & h[Bst.EXC[s]].notna(), [xcols[s], Bst.EXC[s]]]; d["dec"] = pd.qcut(d[xcols[s]], 10, labels=False, duplicates="drop")
        g = d.groupby("dec").agg(x=(xcols[s], "median"), y=(Bst.EXC[s], "mean")); dec[s] = (g.x.round(4).tolist(), g.y.round(2).tolist())
    S = pd.read_csv("met/hh_bridge_neutral_sector_v1.csv").set_index("site"); sect = {s: tuple(S.loc[s, ["diff", "diff_lo", "diff_hi", "slope_within", "slope_lo", "slope_hi", "verdict"]]) for s in S.index}
    return dec, sect, {s: float(S.loc[s, "q10"]) for s in S.index}
def draw(dec, sect, q10, out="fig_neutral_slice.pdf"):
    col = {"og": NAVY, "wv": RUST, "hh": GREY}
    fig = plt.figure(figsize=(7.0, 3.2)); gs = fig.add_gridspec(2, 2, height_ratios=[2.6, 12], width_ratios=[1.3, 1], hspace=0.0, wspace=0.26)
    axl = fig.add_subplot(gs[0, :]); axl.axis("off"); ax = fig.add_subplot(gs[1, 0]); ax.axhline(0, color=INK, lw=0.6)
    for s in ("og", "wv", "hh"):
        x, y = map(np.array, dec[s]); c = col[s]; z = 3 if s != "hh" else 2; al = 1 if s != "hh" else 0.8
        ax.plot(x[1:], y[1:], "o-", color=c, ms=3.6, lw=1.1, mec=WHITE, mew=0.4, zorder=z, alpha=al); ax.plot(x[:2], y[:2], "-", color=c, lw=1.1, zorder=z, alpha=al)
        ax.plot(x[:1], y[:1], "o", color=WHITE, mec=c, mew=1.3, ms=4.6, zorder=z + 1)
        if s != "hh":
            m = x > np.log10(q10[s] + 1e-4); p = np.polyfit(x[m], y[m], 1); xx = np.linspace(x[m].min(), x[m].max(), 5); ax.plot(xx, np.polyval(p, xx), "--", color=c, lw=0.9, zorder=z)
    ax.set_xlabel("log\u2081\u2080 X, counted-road dose (neutral slice: Turner D, u \u2265 5 m s\u207b\u00b9)"); ax.set_ylabel("decile mean excess (\u00b5g m\u207b\u00b3)")
    ax.set_ylim(-1.1, 0.85); ax.set_title("(a) Decile means on log\u2081\u2080 X", loc="left")
    ax2 = fig.add_subplot(gs[1, 1]); ax2.axvline(0, color=INK, lw=0.6)
    ypos = {("og", "d"): 5, ("og", "b"): 4.1, ("wv", "d"): 2.6, ("wv", "b"): 1.7, ("hh", "d"): 0.2, ("hh", "b"): -0.7}
    for s in ("og", "wv", "hh"):
        d, dl, dh, b, bl, bh, v = sect[s]
        for key, (est, lo, hi), mk in (("d", (d, dl, dh), "s"), ("b", (b, bl, bh), "o")):
            yy = ypos[(s, key)]; ax2.plot([lo, hi], [yy, yy], color=col[s], lw=1.4); ax2.plot(est, yy, mk, color=col[s], ms=4.5, mec=WHITE, mew=0.4)
        ax2.text(-0.9, (ypos[(s, "d")] + ypos[(s, "b")]) / 2, f"{s}\n{v.lower()}", color=col[s], va="center", ha="left", fontsize=7.5, fontweight="bold")
    ax2.set_yticks([ypos[k] for k in ypos]); ax2.set_yticklabels(["\u0394" if k[1] == "d" else "\u03b2" for k in ypos]); ax2.set_xlim(-0.95, 1.55); ax2.set_ylim(-1.4, 5.7)
    ax2.set_xlabel("\u0394 (\u00b5g m\u207b\u00b3);  \u03b2 (\u00b5g m\u207b\u00b3 per decade of X)"); ax2.set_title("(b) \u0394 and \u03b2, 95% day-block intervals", loc="left")
    h = [plt.Line2D([], [], color=NAVY, marker="o", ms=3.6, lw=1.1, label="og"), plt.Line2D([], [], color=RUST, marker="o", ms=3.6, lw=1.1, label="wv"),
         plt.Line2D([], [], color=GREY, marker="o", ms=3.6, lw=1.1, label="hh (984 h)"), plt.Line2D([], [], color=INK, ls="--", lw=0.9, label="fit within exposed"),
         plt.Line2D([], [], color=INK, marker="s", ls="", ms=4.5, label="\u0394: exposed \u2212 unexposed"), plt.Line2D([], [], color=INK, marker="o", ls="", ms=4.5, label="\u03b2: slope within exposed")]
    axl.legend(handles=h, ncol=6, loc="center", handlelength=1.6, columnspacing=1.0, borderaxespad=0)
    for a in (ax, ax2):
        for sp in ("top", "right"): a.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.07, right=0.99, top=0.99, bottom=0.165); fig.savefig(out); fig.savefig(out.replace('.pdf','.png'), dpi=200); plt.close(fig)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--live", action="store_true"); a = ap.parse_args()
    dec, sect, q10 = live() if a.live else (DEC, SECT, Q10); draw(dec, sect, q10)
    rows = hh_style.audit(["fig_neutral_slice.pdf"]); print("VQA:", "clean" if not hh_style.flagged(rows[0]) else "FLAGGED"); sys.exit(1 if hh_style.flagged(rows[0]) else 0)
