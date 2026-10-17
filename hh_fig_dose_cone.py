#!/usr/bin/env python
r"""hh_fig_dose_cone.py v0.2 (2026-10-17, CEAR v1.0.28) -- fig_dose_cone.pdf redrawn as a decision plane.
The D2 rule (line-source panel, Sec. 7.5) is a region in the (T1, T2) plane, so each receptor-station cell is one point:
  T1 := slope of receptor excess on the standardised dilution-weighted dose (x);   T2 := direction contrast (y).
  DOSE        :<=> lo(T1) > 0  AND  lo(T2) > 0             (emerald zone)
  TIMING-ONLY :<=> lo(T1) > 0  AND  0 in [lo(T2), hi(T2)]   (gold strip right of the axis)
  NONE        :<=> otherwise.
New beside old: adjusted fit (wind speed and class partialled) at full strength; unadjusted fit as a tint joined to it;
a gold ring marks cells the bearing-cone test (old method, k = 3) called TIMING-ONLY.
Colour = receptor (site triad), shape = counted station. Reads met/hh_traffic_dose_verdict_v2.csv."""
import re, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
def parse(s):
    m = re.match(r"\s*(-?[\d.]+)\s*\[\s*(-?[\d.]+),\s*(-?[\d.]+)\]", str(s)); return tuple(float(x) for x in m.groups()) if m else (np.nan,) * 3
def draw(out="fig_dose_cone.pdf"):
    D = pd.read_csv("met/hh_traffic_dose_verdict_v2.csv", dtype={"station": str}); D["adjusted"] = D.adjusted.astype(str).str.lower().eq("true")
    fig = plt.figure(figsize=(7.0, 3.6)); ax = fig.add_axes([0.10, 0.16, 0.50, 0.78])
    x0, x1, y0, y1 = -0.12, 0.30, -0.70, 0.90
    ax.fill_between([0, x1], 0, y1, color=P.EMER, alpha=0.16, lw=0, zorder=0); ax.fill_between([0, x1], y0, y1, color=P.GOLD, alpha=0.20, lw=0, zorder=0)
    ax.axhline(0, color=P.INK, lw=0.6); ax.axvline(0, color=P.INK, lw=0.6)
    for (s, st), g in D.groupby(["receptor", "station"]):
        c = P.SITE[s]; mk = P.MARK[st]; pts = {}
        for adj, gg in g.groupby("adjusted"):
            t1, l1, h1 = parse(gg.T1_dose.iloc[0]); t2, l2, h2 = parse(gg.T2_contrast.iloc[0]); cc = c if adj else P.tint(c)
            ax.plot([l1, h1], [t2, t2], color=cc, lw=1.5 if adj else 1.0, zorder=2); ax.plot([t1, t1], [l2, h2], color=cc, lw=1.5 if adj else 1.0, zorder=2)
            ax.plot(t1, t2, mk, ms=6.2 if adj else 5, color=cc, mec="white", mew=0.5, zorder=4 if adj else 3); pts[adj] = (t1, t2)
            if adj and str(gg.cone_k3.iloc[0]).upper() == "TIMING-ONLY":
                ax.plot(t1, t2, "o", ms=11, mfc="none", mec=P.GOLD, mew=1.4, zorder=5)
        if len(pts) == 2:
            ax.plot([pts[False][0], pts[True][0]], [pts[False][1], pts[True][1]], color=P.tint(c, 0.3), lw=0.7, zorder=1)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_xticks([-0.1, 0.0, 0.1, 0.2, 0.3]); ax.set_yticks([-0.6, -0.3, 0.0, 0.3, 0.6, 0.9])
    fig.text(0.35, 0.035, r"$T_1$: excess on standardised dose ($\mu$g m$^{-3}$ per sd)", ha="center", fontsize=8)
    fig.text(0.025, 0.55, r"$T_2$: direction contrast", rotation=90, va="center", fontsize=8)
    ax.text(x1 - 0.005, y1 - 0.04, "DOSE zone", ha="right", va="top", fontsize=7); ax.text(x1 - 0.005, y0 + 0.04, "TIMING-ONLY strip", ha="right", va="bottom", fontsize=7)
    ax.text(x0 + 0.005, y1 - 0.04, "NONE", ha="left", va="top", fontsize=7)
    H = [plt.Line2D([], [], color=P.SITE[s], marker="o", ls="none", ms=6, label=s) for s in ("wv", "hh", "og")]
    H += [plt.Line2D([], [], color=P.INK, marker=P.MARK[k], ls="none", ms=5.5, label=v) for k, v in P.STATION.items()]
    H += [plt.Line2D([], [], color=P.tint(P.INK), marker="o", ls="none", ms=5, label="unadjusted fit (tint)"),
          plt.Line2D([], [], color="none", marker="o", mfc="none", mec=P.GOLD, mew=1.4, ms=10, label="cone test: TIMING-ONLY")]
    fig.legend(handles=H, loc="center left", bbox_to_anchor=(0.635, 0.56), frameon=False, handlelength=1.4, labelspacing=0.7)
    fig.text(0.635, 0.12, "Cell verdict = zone holding the\nwhole interval cross.", fontsize=7, va="bottom")
    bad = P.audit(fig); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig); return bad
if __name__ == "__main__":
    bad = draw(); print("fig_dose_cone.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
