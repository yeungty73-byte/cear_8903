#!/usr/bin/env python
r"""hh_fig_weekend.py v0.1 (2026-10-17, CEAR v1.0.28) -- fig_weekend.pdf: the foundation by the weekly cycle.
Object: adjusted weekday-minus-weekend excess over Tybee, C~_s, per receptor, against distance to the nearest counted route
(wv 0.6 km to I-516, hh 1.04 km, og 3.4 km). Two tracers on separate panels, same x: TEMPO NO2 (steep near-road gradient)
and PM2.5 (shallow gradient). Old estimator (raw contrast) drawn as a tint beside the adjusted one (new).
Diagnostic: week-block 95% interval; on the PM2.5 panel the ticks at +-MDI_s mark the smallest contrast the record could detect.
Rule (weekly-cycle panel of Sec. 7.5): SUPPORTED iff lo > 0 and r_H <= 0.7 (filled); NOT-DETECTED iff 0 in interval (hollow).
Reads met/weekend_contrast_no2_v1.csv, met/weekend_contrast_pm25_v1.csv."""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import hh_palette_v2 as P; P.apply()
DIST = {"woodville": 0.60, "hudson": 1.04, "ogeecheeton": 3.40}; SHORT = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
def draw(out="fig_weekend.pdf"):
    N = pd.read_csv("met/weekend_contrast_no2_v1.csv"); M = pd.read_csv("met/weekend_contrast_pm25_v1.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw=dict(wspace=0.32, left=0.105, right=0.985, top=0.86, bottom=0.30))
    rH = pd.concat([N, M]).filter(like="rH_"); rlo, rhi = float(rH.min().min()), float(rH.max().max())
    for ax, D, col, scale, unit, title in ((a, N, P.NO2, 1e15, r"$10^{15}$ molec cm$^{-2}$", r"(a) NO$_2$ column (TEMPO)"),
                                          (b, M, P.PM, 1.0, r"$\mu$g m$^{-3}$", r"(b) PM$_{2.5}$ (corrected PurpleAir)")):
        ax.axhline(0, color=P.INK, lw=0.6)
        for s, x in DIST.items():
            for est, dx, c, lw in (("raw", -0.06, P.tint(col), 1.2), ("adj", 0.06, col, 1.8)):
                r = D[(D.receptor == s) & (D.estimator == est)]
                if not len(r): continue
                r = r.iloc[0]; xx = x * (1 + dx)
                ax.plot([xx, xx], [r.lo / scale, r.hi / scale], color=c, lw=lw, solid_capstyle="butt")
                filled = est == "adj" and r.lo > 0
                ax.plot(xx, r.C / scale, "o", ms=5.2, color=c if (filled or est == "raw") else "white", mec=c, mew=1.3, zorder=3)
                if est == "adj" and ax is b:
                    for sg in (1, -1): ax.plot([xx * 0.95, xx * 1.05], [sg * r.MDI, sg * r.MDI], color=P.INK, lw=0.7)
        ax.set_xscale("log"); ax.set_xticks(list(DIST.values())); ax.set_xticklabels([f"{SHORT[s]}\n{x:g} km" for s, x in DIST.items()])
        ax.minorticks_off(); ax.set_xlim(0.45, 4.6); ax.set_ylabel(r"$\tilde C_s$"); ax.yaxis.set_label_coords(-0.16, 0.5)
        ax.set_title(title + ", " + unit, loc="left")
    a.set_ylim(-0.1, 1.0); b.set_ylim(-0.75, 0.75)
    a.text(0.98, 0.94, "every interval above 0", transform=a.transAxes, ha="right", va="top", fontsize=7)
    b.text(0.98, 0.94, r"ticks: $\pm$MDI$_s$", transform=b.transAxes, ha="right", va="top", fontsize=7)
    h = [plt.Line2D([], [], color=P.NO2, marker="o", ms=5, lw=1.8, label=r"NO$_2$ adjusted (new): filled = SUPPORTED"),
         plt.Line2D([], [], color=P.PM, marker="o", mfc="white", mew=1.3, ms=5, lw=1.8, label=r"PM$_{2.5}$ adjusted (new): hollow = NOT-DETECTED"),
         plt.Line2D([], [], color=P.tint(P.NO2), marker="o", ms=5, lw=1.2, label="raw contrast (old), tint"),
         plt.Line2D([], [], color="none", label=f"heavy weekend : weekday = {rlo:.2f}" + r"$-$" + f"{rhi:.2f} (Drakewell F8" + r"$-$" + "F13)")]
    fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=2, handlelength=1.6, columnspacing=1.2, frameon=False)
    fig.text(0.5, 0.155, "distance from receptor to nearest counted route (log scale)", ha="center", fontsize=7.5)
    bad = P.audit(fig); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200); plt.close(fig); return bad
if __name__ == "__main__":
    bad = draw(); print("fig_weekend.pdf", "QA clean" if not bad else "QA FLAGGED: " + "; ".join(bad)); sys.exit(1 if bad else 0)
