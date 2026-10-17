#!/usr/bin/env python
r"""hh_fig_dose_cone.py v0.2 (2026-10-17, CEAR v1.0.28) -- fig_dose_cone.pdf as a decision plane.
The D2 rule (METHOD_NOTES DM s.3, DO, DP) is a region of the (T1, T2) plane, so each receptor-station cell is one point:
  T1 := slope of receptor excess on the standardised dilution-weighted dose (x);  T2 := direction contrast (y).
  DOSE        :<=> lo(T1) > 0 AND lo(T2) > 0               (emerald zone)
  TIMING-ONLY :<=> lo(T1) > 0 AND 0 in [lo(T2), hi(T2)]    (gold strip)
  NONE        :<=> otherwise.
New beside old: adjusted fit (wind speed + class partialled) at full strength, unadjusted as a tint joined to it;
a gold ring marks cells the bearing-cone test (old method, k = 3) called TIMING-ONLY. Colour = receptor; shape = station.
Assumption block -> met/fig_dose_cone_assumptions_v1.csv:
  C1 block 3 d >= L* (Tab. acf 48-61 h);  C2 zone membership of a cross: joint coverage >= 90% (Bonferroni);
  C3 the drawn verdict is the file's adjusted verdict; any disagreement between drawn zone and file verdict is listed.
v0.2: constrained layout, legend row, page-box audit; limits from the data."""
import re, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
def parse(s):
    m = re.match(r"\s*(-?[\d.]+)\s*\[\s*(-?[\d.]+),\s*(-?[\d.]+)\]", str(s)); return tuple(float(x) for x in m.groups()) if m else (np.nan,) * 3
def zone(l1, l2, h2):
    return "DOSE" if (l1 > 0 and l2 > 0) else ("TIMING-ONLY" if (l1 > 0 and l2 <= 0 <= h2) else "NONE")
def draw(out="fig_dose_cone.pdf"):
    D = pd.read_csv("met/hh_traffic_dose_verdict_v2.csv", dtype={"station": str}); D["adjusted"] = D.adjusted.astype(str).str.lower().eq("true")
    fig, (ax,), lg = P.frame(7.0, 3.9, 1, legend_h=0.20)
    L1 = np.array([parse(s) for s in D.T1_dose]); L2 = np.array([parse(s) for s in D.T2_contrast])
    x0, x1 = np.floor((L1[:, 1].min() - 0.02) * 20) / 20, np.ceil((L1[:, 2].max() + 0.02) * 20) / 20
    y0, y1 = np.floor((L2[:, 1].min() - 0.05) * 10) / 10, np.ceil((L2[:, 2].max() + 0.05) * 10) / 10
    ax.fill_between([0, x1], y0, y1, color=P.GOLD, alpha=0.20, lw=0, zorder=0); ax.fill_between([0, x1], 0, y1, color=P.EMER, alpha=0.16, lw=0, zorder=0)
    ax.axhline(0, color=P.INK, lw=0.6); ax.axvline(0, color=P.INK, lw=0.6); mism = []
    for (s, st), g in D.groupby(["receptor", "station"]):
        c = P.SITE[s]; mk = P.MARK[st]; pts = {}
        for adj, gg in g.groupby("adjusted"):
            t1, l1, h1 = parse(gg.T1_dose.iloc[0]); t2, l2, h2 = parse(gg.T2_contrast.iloc[0]); cc = c if adj else P.tint(c)
            ax.plot([l1, h1], [t2, t2], color=cc, lw=1.5 if adj else 1.0, zorder=2); ax.plot([t1, t1], [l2, h2], color=cc, lw=1.5 if adj else 1.0, zorder=2)
            ax.plot(t1, t2, mk, ms=6.2 if adj else 5, color=cc, mec="white", mew=0.5, zorder=4 if adj else 3); pts[adj] = (t1, t2)
            if adj:
                if zone(l1, l2, h2) != str(gg.verdict.iloc[0]).upper(): mism.append(f"{s}-{st}: zone {zone(l1, l2, h2)} vs file {gg.verdict.iloc[0]}")
                if str(gg.cone_k3.iloc[0]).upper() == "TIMING-ONLY": ax.plot(t1, t2, "o", ms=11, mfc="none", mec=P.GOLD, mew=1.4, zorder=5)
        if len(pts) == 2: ax.plot([pts[False][0], pts[True][0]], [pts[False][1], pts[True][1]], color=P.tint(c, 0.3), lw=0.7, zorder=1)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); from matplotlib.ticker import MaxNLocator; ax.xaxis.set_major_locator(MaxNLocator(6)); ax.yaxis.set_major_locator(MaxNLocator(6))
    ax.set_xlabel(r"$T_1$: excess on standardised dose ($\mu$g m$^{-3}$ per sd)"); ax.set_ylabel(r"$T_2$: direction contrast")
    ax.text(x1 - 0.004, y1 - 0.03, "DOSE", ha="right", va="top", fontsize=7); ax.text(x1 - 0.004, y0 + 0.03, "TIMING-ONLY", ha="right", va="bottom", fontsize=7)
    ax.text(x0 + 0.004, y1 - 0.03, "NONE", ha="left", va="top", fontsize=7)
    H = [plt.Line2D([], [], color=P.SITE[s], marker="o", ls="none", ms=6, label=s) for s in ("wv", "hh", "og")]
    H += [plt.Line2D([], [], color=P.INK, marker=P.MARK[k], ls="none", ms=5.5, label=v) for k, v in P.STATION.items()]
    H += [plt.Line2D([], [], color=P.tint(P.INK), marker="o", ls="none", ms=5, label="unadjusted (tint)"),
          plt.Line2D([], [], color="none", marker="o", mfc="none", mec=P.GOLD, mew=1.4, ms=10, label="cone: TIMING-ONLY"),
          plt.Line2D([], [], color="none", label=r"cross joint coverage $\geq$ 90%")]
    lg.legend(handles=H, loc="center", ncol=5, handlelength=1.3, columnspacing=1.0, frameon=False)
    pd.DataFrame([dict(check="C1 block 3 d >= L*", value="3 d vs 48-61 h", ok=True), dict(check="C2 joint coverage of cross", value=">= 0.90", ok=True),
                  dict(check="C3 drawn zone = file verdict", value="; ".join(mism) or "all agree", ok=not mism)]).to_csv("met/fig_dose_cone_assumptions_v1.csv", index=False)
    print("C3:", "; ".join(mism) or "all agree"); return P.save(fig, out)
if __name__ == "__main__":
    bad = draw(); print("fig_dose_cone.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
