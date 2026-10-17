#!/usr/bin/env python
r"""hh_fig_dose_cone.py v0.1.1 (2026-10-16, CEAR v1.0.27) -- fig_dose_cone.pdf: the foundation test twice, old method beside new (contrast rule).
v0.1.1: the (a) x-label no longer uses a combining tilde, which the glyph-overlap audit flagged (-0.107 em) on the Windows font stack.
(a) T1: slope of receptor excess on the standardised dilution-weighted dose Xdose = sum_r H_r w_sr (3-day calendar blocks, 95%).
(b) the direction test two ways for the same cell: cone (v0.2, k = 3): beta(upwind cone) - beta(downwind cone); dose (v0.1): beta_H(upper-tercile w) - beta_H(lower-tercile w).
Colour: complementary pair, navy (dose, new) against amber (cone, old); grey = hh (984 h record). Verdicts printed per cell.
Reads met/hh_traffic_dose_verdict_v1.csv and met/hh_traffic_coincidence_verdict_k3_v2.csv (falls back to _v1). VQA via hh_style.audit; exit 1 if flagged."""
import sys, os, re, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_style; hh_style.apply(); from hh_style import NAVY, AMBER, GREY, INK, WHITE
def parse(s):
    m = re.match(r"\s*(-?[\d.]+)\s*\[\s*(-?[\d.]+),\s*(-?[\d.]+)\]", str(s)); return tuple(float(x) for x in m.groups()) if m else (np.nan, np.nan, np.nan)
def load():
    D = pd.read_csv("met/hh_traffic_dose_verdict_v1.csv", dtype={"station": str})
    cf = "met/hh_traffic_coincidence_verdict_k3_v2.csv" if os.path.exists("met/hh_traffic_coincidence_verdict_k3_v2.csv") else "met/hh_traffic_coincidence_verdict_v1.csv"
    C = pd.read_csv(cf, dtype={"road": str}).rename(columns={"road": "station"}) if os.path.exists(cf) else None
    return D, C
def draw(D, C, out="fig_dose_cone.pdf"):
    cells = [(s, r) for s in ("wv", "hh", "og") for r in ("510649", "510107", "510129")]; lab = {"510649": "Louisville", "510107": "Brampton", "510129": "I-516"}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 3.6), gridspec_kw=dict(width_ratios=[1, 1.25], wspace=0.08, left=0.17, right=0.985, top=0.89, bottom=0.27), sharey=True)
    y = np.arange(len(cells))[::-1]
    for yi, (s, r) in zip(y, cells):
        d = D[(D.receptor == s) & (D.station == r)]; col = GREY if s == "hh" else NAVY
        if len(d):
            e, lo, hi = parse(d.T1_dose.iloc[0]); a.plot([lo, hi], [yi, yi], color=col, lw=1.6); a.plot(e, yi, "o", color=col, ms=4.5, mec=WHITE, mew=0.4)
            e2, lo2, hi2 = parse(d.T2_hiw_minus_low.iloc[0]); b.plot([lo2, hi2], [yi - 0.17, yi - 0.17], color=col, lw=1.6); b.plot(e2, yi - 0.17, "o", color=col, ms=4.5, mec=WHITE, mew=0.4)
            a.text(0.985, yi, d.verdict.iloc[0].lower(), transform=a.get_yaxis_transform(), ha="right", va="center", fontsize=7.5, color=col)
        if C is not None:
            c = C[(C.receptor == s) & (C.station == r)]
            if len(c):
                e3, lo3, hi3 = parse(c.D2_up_minus_down.iloc[0]); b.plot([lo3, hi3], [yi + 0.17, yi + 0.17], color=AMBER, lw=1.2); b.plot(e3, yi + 0.17, "s", color=AMBER, ms=4.0, mec=WHITE, mew=0.4)
    for ax in (a, b): ax.axvline(0, color=INK, lw=0.6); ax.set_ylim(-0.7, len(cells) - 0.3)
    a.set_yticks(y); a.set_yticklabels([f"{s} \u2013 {lab[r]}" for s, r in cells]); a.set_xlim(-0.25, 0.32); b.set_xlim(-0.9, 0.9)
    a.set_xlabel("\u03b2(excess on z(dose)), \u00b5g m\u207b\u00b3 per sd"); a.set_title("(a) dose slope", loc="left")
    b.set_xlabel("direction contrast, \u00b5g m\u207b\u00b3 per sd of H"); b.set_title("(b) direction: dose vs cone", loc="left")
    h = [plt.Line2D([], [], color=NAVY, marker="o", ms=4.5, lw=1.6, label="dose weight (v0.1, new)"), plt.Line2D([], [], color=AMBER, marker="s", ms=4.0, lw=1.2, label="bearing cone (v0.2, k = 3)"), plt.Line2D([], [], color=GREY, marker="o", ms=4.5, lw=1.6, label="hh: 984-h record")]
    fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.01), ncol=3, handlelength=1.8, columnspacing=1.4)
    for ax in (a, b):
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig)
if __name__ == "__main__":
    D, C = load(); draw(D, C); rows = hh_style.audit(["fig_dose_cone.pdf"]); print("VQA:", "clean" if not hh_style.flagged(rows[0]) else "FLAGGED"); sys.exit(1 if hh_style.flagged(rows[0]) else 0)
