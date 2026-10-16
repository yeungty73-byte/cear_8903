#!/usr/bin/env python
r"""hh_fig_neutral_slice.py v0.3 (2026-10-16, CEAR v1.0.27) -- fig_neutral_slice.pdf for 8.3, redrawn after the aggregation audit
(hh_aggregation_audit.py v0.1.2, aggaudit_A_stdout_v2.txt).  Two amendments, each drawn beside what it replaces so the contrast is visible:
(a) decile means of excess on log10 X: thin faded line = raw deciles (v0.2); bold line = month-standardised deciles (every decile re-weighted
to the common month distribution; chi2 of decile x month = 409 og, 310 hh, 569 wv, all p < 1e-6).  Hollow marker = lowest decile (unexposed).
(b) Delta (square) and beta (circle): thin whisker = 1-day blocks (v0.2); bold whisker = 3-day calendar blocks, which cover the 48-61 h
independence lag of the anomaly series (tab:acf).  Open diamond = Delta and beta recomputed on the month-standardised decile means (point
estimate only; no interval yet).  Verdict rule unchanged: INDICATOR <=> 0 notin CI(Delta) and 0 in CI(beta); DOSE-SHAPED <=> 0 notin CI(beta);
NEITHER otherwise; applied to the 3-day intervals.  Reads met/hh_aggaudit_neutral_v1.csv and met/hh_aggaudit_neutral_blocks_v1.csv when present,
else the constants below (copied from aggaudit_A_stdout_v2.txt).  Runs hh_style.audit on its own output; exits 1 if flagged."""
import sys, os, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_style; hh_style.apply(); from hh_style import NAVY, RUST, GREY, INK, WHITE
BLOCKS = {"og": {1: (0.591, 0.078, 1.122, 0.022, -0.277, 0.326), 3: (0.591, 0.040, 1.110, 0.022, -0.254, 0.331)},
          "hh": {1: (0.810, -0.056, 1.457, 0.153, -0.518, 0.854), 3: (0.810, -0.091, 1.545, 0.153, -0.644, 0.868)},
          "wv": {1: (0.525, 0.073, 0.954, 0.508, 0.245, 0.784), 3: (0.525, 0.121, 0.900, 0.508, 0.200, 0.836)}}
def load():
    dec = pd.read_csv("met/hh_aggaudit_neutral_v1.csv") if os.path.exists("met/hh_aggaudit_neutral_v1.csv") else None
    blk = BLOCKS
    if os.path.exists("met/hh_aggaudit_neutral_blocks_v1.csv"):
        b = pd.read_csv("met/hh_aggaudit_neutral_blocks_v1.csv")
        if {"site", "k_days", "Delta", "Delta_lo", "Delta_hi", "beta", "beta_lo", "beta_hi"} <= set(b.columns) and b.beta.notna().all():
            blk = {s: {int(r.k_days): (r.Delta, r.Delta_lo, r.Delta_hi, r.beta, r.beta_lo, r.beta_hi) for r in g.itertuples()} for s, g in b.groupby("site")}
    return dec, blk
def verdict(d):
    D, dl, dh, b, bl, bh = d
    if not (bl <= 0 <= bh): return "dose-shaped"
    if not (dl <= 0 <= dh): return "indicator"
    return "neither"
def std_point(g):
    y = g.month_std.values; x = g.x_median.values
    return y[1:].mean() - y[0], np.polyfit(x[1:], y[1:], 1)[0]
def draw(dec, blk, out="fig_neutral_slice.pdf"):
    col = {"og": NAVY, "wv": RUST, "hh": GREY}
    fig = plt.figure(figsize=(7.0, 3.6)); gs = fig.add_gridspec(2, 2, height_ratios=[4.2, 12], width_ratios=[1.3, 1], hspace=0.0, wspace=0.26)
    axl = fig.add_subplot(gs[0, :]); axl.axis("off"); ax = fig.add_subplot(gs[1, 0]); ax.axhline(0, color=INK, lw=0.6)
    stdpts = {}
    for s in ("og", "wv", "hh"):
        g = dec[dec.site == s].sort_values("dec"); x = g.x_median.values; c = col[s]; z = 3 if s != "hh" else 2
        ax.plot(x, g.raw.values, "-", color=c, lw=0.8, alpha=0.35, zorder=z)
        ax.plot(x[1:], g.month_std.values[1:], "o-", color=c, ms=3.6, lw=1.3, mec=WHITE, mew=0.4, zorder=z + 1)
        ax.plot(x[:2], g.month_std.values[:2], "-", color=c, lw=1.3, zorder=z + 1)
        ax.plot(x[:1], g.month_std.values[:1], "o", color=WHITE, mec=c, mew=1.3, ms=4.6, zorder=z + 2)
        stdpts[s] = std_point(g)
    ax.set_xlabel("log\u2081\u2080 X, counted-road dose (neutral slice: Turner D, u \u2265 5 m s\u207b\u00b9)"); ax.set_ylabel("decile mean excess (\u00b5g m\u207b\u00b3)")
    ax.set_ylim(-1.15, 1.0); ax.set_title("(a) Deciles, raw and month-standardised", loc="left")
    ax2 = fig.add_subplot(gs[1, 1]); ax2.axvline(0, color=INK, lw=0.6)
    ypos = {("og", "d"): 5, ("og", "b"): 4.1, ("wv", "d"): 2.6, ("wv", "b"): 1.7, ("hh", "d"): 0.2, ("hh", "b"): -0.7}
    for s in ("og", "wv", "hh"):
        d1, d3 = blk[s][1], blk[s][3]; v = verdict(d3); Ds, bs = stdpts[s]
        for key, i, mk, sp in (("d", 0, "s", Ds), ("b", 3, "o", bs)):
            yy = ypos[(s, key)]
            ax2.plot([d1[i + 1], d1[i + 2]], [yy + 0.18, yy + 0.18], color=col[s], lw=0.7, alpha=0.45)
            ax2.plot([d3[i + 1], d3[i + 2]], [yy, yy], color=col[s], lw=1.6); ax2.plot(d3[i], yy, mk, color=col[s], ms=4.5, mec=WHITE, mew=0.4)
            ax2.plot(sp, yy - 0.22, "D", color=WHITE, mec=col[s], mew=1.1, ms=4.0, zorder=4)
        ax2.text(-0.9, (ypos[(s, "d")] + ypos[(s, "b")]) / 2, f"{s}\n{v}", color=col[s], va="center", ha="left", fontsize=7.5, fontweight="bold")
    ax2.set_yticks([ypos[k] for k in ypos]); ax2.set_yticklabels(["\u0394" if k[1] == "d" else "\u03b2" for k in ypos]); ax2.set_xlim(-0.95, 1.65); ax2.set_ylim(-1.4, 5.7)
    ax2.set_xlabel("\u0394 (\u00b5g m\u207b\u00b3);  \u03b2 (\u00b5g m\u207b\u00b3 per decade of X)"); ax2.set_title("(b) \u0394, \u03b2 at 1- and 3-day blocks", loc="left")
    h = [plt.Line2D([], [], color=NAVY, marker="o", ms=3.6, lw=1.3, label="og"), plt.Line2D([], [], color=RUST, marker="o", ms=3.6, lw=1.3, label="wv"),
         plt.Line2D([], [], color=GREY, marker="o", ms=3.6, lw=1.3, label="hh (984 h)"), plt.Line2D([], [], color=INK, lw=0.8, alpha=0.35, label="raw deciles (v0.2)"),
         plt.Line2D([], [], color=INK, marker="s", ls="", ms=4.5, label="\u0394: exposed \u2212 unexposed"), plt.Line2D([], [], color=INK, marker="o", ls="", ms=4.5, label="\u03b2: slope within exposed"),
         plt.Line2D([], [], color=WHITE, marker="D", mec=INK, ls="", ms=4.0, label="on standardised deciles")]
    axl.legend(handles=h, ncol=4, loc="center", fontsize=7.5, handlelength=1.6, columnspacing=1.0, borderaxespad=0)
    for a in (ax, ax2):
        for sp in ("top", "right"): a.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.07, right=0.99, top=0.995, bottom=0.15); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig)
    return {s: dict(verdict_3day=verdict(blk[s][3]), Delta_std=round(stdpts[s][0], 3), beta_std=round(stdpts[s][1], 3)) for s in stdpts}
if __name__ == "__main__":
    dec, blk = load()
    if dec is None: sys.exit("met/hh_aggaudit_neutral_v1.csv missing; run hh_aggregation_audit.py --part A first")
    res = draw(dec, blk); pd.DataFrame(res).T.rename_axis("site").to_csv("met/hh_neutral_slice_v03_summary_v1.csv"); print(pd.DataFrame(res).T)
    rows = hh_style.audit(["fig_neutral_slice.pdf"]); print("VQA:", "clean" if not hh_style.flagged(rows[0]) else "FLAGGED"); sys.exit(1 if hh_style.flagged(rows[0]) else 0)
