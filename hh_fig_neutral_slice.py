#!/usr/bin/env python
r"""hh_fig_neutral_slice.py v0.4 (2026-10-16, CEAR v1.0.27) -- fig_neutral_slice.pdf for 8.3, final form after hh_aggregation_audit v0.1.3 --standardised.
(a) decile means of excess on log10 X: faded = raw (v0.2); bold = month-standardised; hollow = lowest decile (unexposed).
(b) Delta (square) and beta (circle) on the MONTH-STANDARDISED hourly contrast with 3-day calendar-block 95% intervals (bold); the raw-contrast
3-day intervals of v0.3 are the thin whiskers above each, so the contrast old -> new is visible. Verdict rule on the standardised intervals:
INDICATOR <=> 0 notin CI(Delta_std) and 0 in CI(beta_std); DOSE-SHAPED <=> 0 notin CI(beta_std); NEITHER otherwise.
Reads met/hh_aggaudit_neutral_v1.csv, met/hh_aggaudit_neutral_blocks_v1.csv (raw, optional) and met/hh_aggaudit_neutral_std_blocks_v1.csv.
Runs hh_style.audit on its own output; exits 1 if flagged."""
import sys, os, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_style; hh_style.apply(); from hh_style import NAVY, RUST, GREY, INK, WHITE
RAW3 = {"og": (0.591, 0.040, 1.110, 0.022, -0.254, 0.331), "hh": (0.810, -0.091, 1.545, 0.153, -0.644, 0.868), "wv": (0.525, 0.121, 0.900, 0.508, 0.200, 0.836)}
def load():
    dec = pd.read_csv("met/hh_aggaudit_neutral_v1.csv"); S = pd.read_csv("met/hh_aggaudit_neutral_std_blocks_v1.csv"); S = S[S.k_days == 3].set_index("site")
    raw = RAW3
    if os.path.exists("met/hh_aggaudit_neutral_blocks_v1.csv"):
        b = pd.read_csv("met/hh_aggaudit_neutral_blocks_v1.csv"); b = b[(b.k_days == 3) & b.beta.notna()].set_index("site")
        if len(b) == 3: raw = {s: tuple(b.loc[s, ["Delta", "Delta_lo", "Delta_hi", "beta", "beta_lo", "beta_hi"]]) for s in b.index}
    return dec, S, raw
def draw(dec, S, raw, out="fig_neutral_slice.pdf"):
    col = {"og": NAVY, "wv": RUST, "hh": GREY}
    fig = plt.figure(figsize=(7.0, 3.6)); gs = fig.add_gridspec(2, 2, height_ratios=[4.2, 12], width_ratios=[1.3, 1], hspace=0.0, wspace=0.26)
    axl = fig.add_subplot(gs[0, :]); axl.axis("off"); ax = fig.add_subplot(gs[1, 0]); ax.axhline(0, color=INK, lw=0.6)
    for s in ("og", "wv", "hh"):
        g = dec[dec.site == s].sort_values("dec"); x = g.x_median.values; c = col[s]; z = 3 if s != "hh" else 2
        ax.plot(x, g.raw.values, "-", color=c, lw=0.8, alpha=0.35, zorder=z)
        ax.plot(x[1:], g.month_std.values[1:], "o-", color=c, ms=3.6, lw=1.3, mec=WHITE, mew=0.4, zorder=z + 1); ax.plot(x[:2], g.month_std.values[:2], "-", color=c, lw=1.3, zorder=z + 1)
        ax.plot(x[:1], g.month_std.values[:1], "o", color=WHITE, mec=c, mew=1.3, ms=4.6, zorder=z + 2)
    ax.set_xlabel("log\u2081\u2080 X, counted-road dose (neutral slice: Turner D, u \u2265 5 m s\u207b\u00b9)"); ax.set_ylabel("decile mean excess (\u00b5g m\u207b\u00b3)")
    ax.set_ylim(-1.15, 1.0); ax.set_title("(a) Deciles, raw and month-standardised", loc="left")
    ax2 = fig.add_subplot(gs[1, 1]); ax2.axvline(0, color=INK, lw=0.6)
    ypos = {("og", "d"): 5, ("og", "b"): 4.1, ("wv", "d"): 2.6, ("wv", "b"): 1.7, ("hh", "d"): 0.2, ("hh", "b"): -0.7}
    for s in ("og", "wv", "hh"):
        r = raw[s]; st = S.loc[s]; v = st.verdict_std
        for key, i, mk, est, lo, hi in (("d", 0, "s", st.Delta_std, st.Delta_lo, st.Delta_hi), ("b", 3, "o", st.beta_std, st.beta_lo, st.beta_hi)):
            yy = ypos[(s, key)]
            ax2.plot([r[i + 1], r[i + 2]], [yy + 0.2, yy + 0.2], color=col[s], lw=0.7, alpha=0.45); ax2.plot(r[i], yy + 0.2, mk, color=col[s], ms=2.6, alpha=0.45, mec="none")
            ax2.plot([lo, hi], [yy, yy], color=col[s], lw=1.6); ax2.plot(est, yy, mk, color=col[s], ms=4.5, mec=WHITE, mew=0.4)
        ax2.text(-0.9, (ypos[(s, "d")] + ypos[(s, "b")]) / 2, f"{s}\n{v}", color=col[s], va="center", ha="left", fontsize=7.5, fontweight="bold")
    ax2.set_yticks([ypos[k] for k in ypos]); ax2.set_yticklabels(["\u0394" if k[1] == "d" else "\u03b2" for k in ypos]); ax2.set_xlim(-0.95, 1.65); ax2.set_ylim(-1.4, 5.7)
    ax2.set_xlabel("\u0394 (\u00b5g m\u207b\u00b3);  \u03b2 (\u00b5g m\u207b\u00b3 per decade of X)"); ax2.set_title("(b) \u0394, \u03b2 standardised, 3-day blocks", loc="left")
    h = [plt.Line2D([], [], color=NAVY, marker="o", ms=3.6, lw=1.3, label="og"), plt.Line2D([], [], color=RUST, marker="o", ms=3.6, lw=1.3, label="wv"),
         plt.Line2D([], [], color=GREY, marker="o", ms=3.6, lw=1.3, label="hh (984 h)"), plt.Line2D([], [], color=INK, lw=0.8, alpha=0.35, label="raw (v0.2, v0.3)"),
         plt.Line2D([], [], color=INK, marker="s", ls="", ms=4.5, label="\u0394: exposed \u2212 unexposed"), plt.Line2D([], [], color=INK, marker="o", ls="", ms=4.5, label="\u03b2: slope within exposed")]
    axl.legend(handles=h, ncol=3, loc="center", fontsize=7.5, handlelength=1.6, columnspacing=1.0, borderaxespad=0)
    for a in (ax, ax2):
        for sp in ("top", "right"): a.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.07, right=0.99, top=0.995, bottom=0.15); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig)
    return S[["Delta_std", "Delta_lo", "Delta_hi", "beta_std", "beta_lo", "beta_hi", "verdict_std"]]
if __name__ == "__main__":
    dec, S, raw = load(); res = draw(dec, S, raw); res.to_csv("met/hh_neutral_slice_v04_summary_v1.csv"); print(res)
    rows = hh_style.audit(["fig_neutral_slice.pdf"]); print("VQA:", "clean" if not hh_style.flagged(rows[0]) else "FLAGGED"); sys.exit(1 if hh_style.flagged(rows[0]) else 0)
