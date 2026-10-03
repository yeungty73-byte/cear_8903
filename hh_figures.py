"""
hh_figures.py v2 -- report figures for hh_preliminary_analysis.tex (cear_8903), with built-in layout QA.

Style: white page, parchment grid EDE6D6, ink 14141A; teal 1F6F8B measured/structure, crimson A8302E estimand,
emerald 3E6B3E meteorology, amber 8A6A14 satellite & cost, grey 8C8C86 pending.  Each panel's italic subtitle says
"measured now" or names what pending route / gate data would add.  Vector PDF + 300-dpi PNG.
QA: after drawing, every text artist's bounding box is tested for (a) lying outside the figure and (b) overlapping
another text artist in the same axes; violations are printed and the figure is NOT saved until the count is zero,
so a layout regression fails loudly instead of shipping.
Basemap for Fig. 1 and the map figure (hh_map.py): Esri World Imagery via contextily when online; parchment fallback
with the fallback stated in the subtitle.
"""
import os, sys, textwrap, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

D = (sys.argv[1].rstrip("\\/") + os.sep) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + os.sep
BASEMAP = "imagery"
INK, TEAL, CRIM, EMER, AMBER, PARCH, GREY = "#14141A", "#1F6F8B", "#A8302E", "#3E6B3E", "#8A6A14", "#EDE6D6", "#8C8C86"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
LABEL = {"ogeecheeton": "Ogeecheeton", "hudson": "Hudson Hill", "woodville": "Woodville", "tybee": "Tybee"}
P = (32.1300, -81.1450)
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "text.color": INK, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": TEAL, "axes.titlepad": 22,
    "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True, "figure.facecolor": "white",
    "axes.facecolor": "white", "legend.frameon": False, "pdf.fonttype": 42, "mathtext.fontset": "dejavuserif"})
DIVERGE = LinearSegmentedColormap.from_list("tc", [TEAL, "#F4F1EA", CRIM])

def subtitle(ax, s, color=INK, width=58):
    ax.text(0, 1.01, "\n".join(textwrap.wrap(s, width)), transform=ax.transAxes, fontsize=6.4, color=color, va="bottom", ha="left", style="italic", linespacing=1.1)

def title(ax, s, width=46):
    ax.set_title("\n".join(textwrap.wrap(s, width)))

def suptitle(fig, s, width=118):
    fig.suptitle("\n".join(textwrap.wrap(s, width)), x=0.01, y=0.995, ha="left", va="top", fontsize=10, color=INK, fontweight="bold")

def qa(fig, name):
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height
    bad = []
    texts = [(t, t.get_window_extent(r)) for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip()]
    for t, b in texts:
        if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2:
            bad.append(f"out-of-figure: '{t.get_text()[:40]}'")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            ti, bi = texts[i]; tj, bj = texts[j]
            if ti.axes is not None and ti.axes is tj.axes and bi.overlaps(bj) and bi.width > 0 and bj.width > 0:
                ov = max(0, min(bi.x1, bj.x1) - max(bi.x0, bj.x0)) * max(0, min(bi.y1, bj.y1) - max(bi.y0, bj.y0))
                if ov > 0.25 * min(bi.width * bi.height, bj.width * bj.height):
                    bad.append(f"overlap: '{ti.get_text()[:30]}' / '{tj.get_text()[:30]}'")
    for b in bad: print(f"  QA {name}: {b}")
    return len(bad)

def save(fig, name):
    n = qa(fig, name)
    if n: print(f"  {name}: {n} layout violations; not saved"); plt.close(fig); return False
    fig.savefig(D + name + ".pdf"); fig.savefig(D + name + ".png", dpi=300); plt.close(fig); print("wrote", name); return True

def basemap(ax):
    if BASEMAP is None: return False
    try:
        import contextily as cx
        src = cx.providers.Esri.WorldImagery if BASEMAP == "imagery" else cx.providers.OpenTopoMap
        cx.add_basemap(ax, crs="EPSG:4326", source=src, alpha=0.55, attribution_size=5); return True
    except Exception as e:
        print("  basemap unavailable:", type(e).__name__); return False

def fig1():
    F = pd.read_csv(D + "hh_tempo_field_v2.csv"); Dk = pd.read_csv(D + "hh_tempo_decay_v2.csv")
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.3), gridspec_kw=dict(width_ratios=[1.45, 1, 1]), constrained_layout=True)
    fig.set_constrained_layout_pads(w_pad=0.08, h_pad=0.08, wspace=0.06)
    ax = axes[0]; g = F[(F.source == "P") & (F.win == "all")]
    ax.set_xlim(-81.42, -80.80); ax.set_ylim(31.90, 32.27); ax.set_aspect(1 / np.cos(np.radians(32.1)))
    has = basemap(ax); norm = TwoSlopeNorm(vcenter=0, vmin=-0.4, vmax=1.6)
    sc = ax.scatter(g.lon, g.lat, c=g.delta, cmap=DIVERGE, norm=norm, s=40, marker="s", linewidths=0, alpha=0.78 if has else 0.92, zorder=3)
    cb = fig.colorbar(sc, ax=ax, fraction=0.045, pad=0.02, location="bottom"); cb.set_label("TEMPO NO$_2$ downwind of $P$ minus other, $10^{15}$ molec cm$^{-2}$", fontsize=6.6)
    cb.set_ticks([0, 0.5, 1.0, 1.5]); cb.ax.tick_params(labelsize=6)
    for r in (6, 15, 25):
        ax.add_patch(patches.Ellipse((P[1], P[0]), 2 * r / (111.32 * np.cos(np.radians(32.1))), 2 * r / 110.57, fill=False, ec=AMBER, lw=0.8, ls=(0, (3, 2)), zorder=4))
    ax.plot(P[1], P[0], marker="*", ms=12, color=AMBER, mec=INK, mew=0.5, zorder=6)
    ax.annotate("Garden City Terminal", (P[1], P[0]), (-8, 9), textcoords="offset points", fontsize=6.6, color=AMBER, ha="right")
    off = {"ogeecheeton": (6, -10), "hudson": (6, 5), "woodville": (-6, 5), "tybee": (-6, 6)}
    for s, (la, lo) in SITES.items():
        ax.plot(lo, la, "o", ms=6, color=TEAL if s != "tybee" else EMER, mec="white", mew=0.8, zorder=6)
        ax.annotate(LABEL[s], (lo, la), off[s], textcoords="offset points", fontsize=6.6, color=INK, ha="left" if off[s][0] > 0 else "right")
    title(ax, "NO$_2$ excess under flow from the terminal, all windows")
    subtitle(ax, "basemap: Esri World Imagery" if has else "offline render: parchment grid; satellite base when run with contextily", INK if has else GREY)
    ax.set_xlabel("longitude", fontsize=7); ax.set_ylabel("latitude", fontsize=7); ax.tick_params(labelsize=6)
    ax.text(0.02, 0.03, "rings 6, 15, 25 km from $P$.  Flat in distance:\nno resolved point source; corridor-scale (S10).", transform=ax.transAxes, fontsize=6.3, va="bottom", bbox=dict(fc="white", ec=PARCH, alpha=0.9))
    ax = axes[1]
    for w, col, lab in (("ctrl25", EMER, "ctrl25"), ("post26", CRIM, "post26"), ("all", TEAL, "all")):
        gg = F[(F.source == "P") & (F.win == w) & F.d_km.between(1, 25)]
        ax.scatter(gg.d_km, gg.delta, s=6, color=col, alpha=0.3, linewidths=0)
        row = Dk[(Dk.source == "P") & (Dk.win == w)].iloc[0]
        d = np.linspace(1, 25, 60); ax.plot(d, row.A_1e15 * np.exp(-d / row.L_km), color=col, lw=1.6, label=f"{lab}: $L$={row.L_km:.0f}\u00b1{row.L_se:.0f} km")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("distance from $P$ (km)", fontsize=7); ax.set_ylabel("excess, $10^{15}$ molec cm$^{-2}$", fontsize=7); ax.tick_params(labelsize=6.5)
    title(ax, "Decay with distance: unresolved"); ax.legend(fontsize=6.3, loc="upper right"); subtitle(ax, "measured now.  A resolved plume would give $L \\lesssim 10$ km.")
    ax = axes[2]; pl = Dk[Dk.win == "all"].set_index("source").near_minus_far.sort_values()
    ax.barh(range(len(pl)), pl.values, color=[AMBER if i == "P" else GREY for i in pl.index], edgecolor="white")
    ax.set_yticks(range(len(pl))); ax.set_yticklabels(["terminal $P$" if i == "P" else i.replace("placebo_", "placebo ") + "\u00b0" for i in pl.index], fontsize=6.5)
    ax.axvline(0, color=INK, lw=0.6); ax.set_xlabel("near (\u22646 km) minus far (15\u201325 km), $10^{15}$", fontsize=7); ax.tick_params(axis="x", labelsize=6.5)
    title(ax, "Placebo ring: not a sink, not a resolved source"); subtitle(ax, "measured now.  NF$^P$ = +0.01; eight placebos negative.")
    suptitle(fig, "Fig. 1  Where the NO$_2$ burden sits: corridor-scale, not gate-local")
    return save(fig, "fig1_field_geography")

def fig2():
    R = pd.read_csv(D + "hh_sector_rose.csv"); S = pd.read_csv(D + "hh_increment_by_speed.csv")
    fig = plt.figure(figsize=(10.5, 4.3), constrained_layout=True); fig.set_constrained_layout_pads(w_pad=0.06, h_pad=0.1)
    gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 1, 1, 1.35], height_ratios=[1, 0.12])
    axes = [fig.add_subplot(gs[0, i], projection="polar") for i in range(4)]
    for ax, s in zip(axes, ["ogeecheeton", "hudson", "woodville", "tybee"]):
        g = R[R.site == s].sort_values("sector_deg"); th = np.radians(g.sector_deg.values)
        ax.bar(th, np.abs(g.anom), width=np.radians(28), bottom=0, color=[CRIM if v > 0 else TEAL for v in g.anom], edgecolor="white", linewidth=0.5, alpha=0.9)
        ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_rlim(0, 1.8)
        ax.set_xticks(np.radians([0, 90, 180, 270])); ax.set_xticklabels(["N", "E", "S", "W"], fontsize=6.5); ax.set_yticks([1.0]); ax.set_yticklabels(["1 \u00b5g m$^{-3}$"], fontsize=5.5); ax.set_rlabel_position(135)
        ax.grid(color=PARCH); ax.set_facecolor("white")
        if s != "tybee":
            ax.bar(np.radians({"ogeecheeton": 350, "hudson": 333, "woodville": 357}[s]), 1.8, width=np.radians(60), bottom=0, color=AMBER, alpha=0.12, linewidth=0)
        ax.set_title(LABEL[s], fontsize=8.5, color=TEAL, pad=10)
    note = fig.add_subplot(gs[1, :4]); note.axis("off")
    note.text(0, 0.5, "Bars: mean PM$_{2.5}$ anomaly by 30\u00b0 sector the wind blows from; crimson > 0, teal < 0.  Amber wedge: port sector, \u00b130\u00b0 about the bearing to $P$.  Measured now.", fontsize=6.6, va="center", color=INK)
    ax = fig.add_subplot(gs[:, 4]); order = ["1.5-3", "3-5", ">5"]; x = np.arange(3); w = 0.26
    for k, (s, col) in enumerate((("ogeecheeton", TEAL), ("hudson", CRIM), ("woodville", EMER))):
        g = S[S.site == s].set_index("speed_ms").reindex(order)
        ax.bar(x + (k - 1) * w, g.increment.values, w, color=col, label=LABEL[s], edgecolor="white")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xticks(x); ax.set_xticklabels(["1.5\u20133", "3\u20135", ">5"], fontsize=7); ax.set_xlabel("wind speed, m s$^{-1}$", fontsize=7); ax.tick_params(axis="y", labelsize=6.5)
    ax.set_ylabel("port-sector increment, \u00b5g m$^{-3}$", fontsize=7); title(ax, "Dilution: port signal only in light wind", width=30); ax.legend(fontsize=6.5, loc="lower left")
    subtitle(ax, "measured now. Scales as $1/u$; above 5 m/s is frontal northerly air.", width=40)
    suptitle(fig, "Fig. 2  What the wind says now: the main PM$_{2.5}$ burden arrives from WSW\u2013W at every site (S7); the port is a light-wind, near-field signal")
    return save(fig, "fig2_sector_signal")

def fig3():
    M = pd.read_csv(D + "hh_hac_se_v1.csv"); N = pd.read_csv(D + "hh_no2_model_v1.csv")
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.3), gridspec_kw=dict(width_ratios=[1.3, 1, 1.25]), constrained_layout=True)
    fig.set_constrained_layout_pads(w_pad=0.1, h_pad=0.08)
    ax = axes[0]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee", "loo"):
            r = M[(M.site == s) & (M.xi == xi)].iloc[0]
            ax.plot([r.delta - 1.96 * r.se_DK3, r.delta + 1.96 * r.se_DK3], [y, y], color=col, lw=1.2, alpha=0.55)
            ax.plot([r.delta - 1.96 * r.se_daycluster, r.delta + 1.96 * r.se_daycluster], [y, y], color=col, lw=3.0)
            ax.plot(r.delta, y, "o", color=col, mec="white", ms=6); ax.text(1.45, y, f"P={r.P_neg_DK3:.3f}", va="center", fontsize=6.2, color=GREY)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}  \u03be={xi}"); y -= 1
        y -= 0.5
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=6.5); ax.set_xlim(-2.6, 2.2); ax.tick_params(axis="x", labelsize=6.5)
    ax.set_xlabel("$\\hat\\delta_s$, \u00b5g m$^{-3}$ (thick: CR1; thin: Driscoll\u2013Kraay L=3)", fontsize=7); title(ax, "PM$_{2.5}$ site model (S9)")
    subtitle(ax, "measured now.  Ogeecheeton < 0 under every \u03be and both error models.")
    ax = axes[1]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee"):
            r = N[(N.site == s) & (N.xi == xi)].iloc[0]
            ax.plot([r.lo, r.hi], [y, y], color=col, lw=3.0); ax.plot(r.delta, y, "o", color=col, mec="white", ms=6)
            ax.text(0.5, y, f"P={r.P_neg:.2f}, n={int(r.port_post_scans)}", va="center", fontsize=6.2, color=GREY)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}  \u03be={xi}"); y -= 1
        y -= 0.5
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=6.5); ax.set_xlim(-1.6, 1.5); ax.tick_params(axis="x", labelsize=6.5)
    ax.set_xlabel("$\\hat\\delta^n_s$, $10^{15}$ molec cm$^{-2}$ (95% CR1)", fontsize=7); title(ax, "NO$_2$ analogue (S12)")
    subtitle(ax, "measured now; suggested only.  38\u201352 port\u00d7post scans per site.")
    ax = axes[2]; ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    rows = [("S1  port air carries more NO$_2$", TEAL, 1.0, False), ("S7  WSW\u2013W is the shared PM$_{2.5}$ burden", TEAL, 1.0, False),
            ("S9  og port PM$_{2.5}$ fell 0.5\u20131.0 \u00b5g m$^{-3}$", TEAL, 1.0, False), ("S10 NO$_2$ excess is corridor-scale", TEAL, 1.0, False),
            ("S11 og change is a ~4-week ramp", AMBER, 0.6, False), ("S12 port NO$_2$ lower post-opening", AMBER, 0.6, False),
            ("S4  trucks moved to the connector", GREY, 0.45, True), ("S6  a named measure is joint-gain", GREY, 0.3, True)]
    for i, (lab, col, wdt, pend) in enumerate(rows):
        yy = 0.93 - i * 0.085
        ax.add_patch(patches.Rectangle((0.02, yy - 0.032), wdt * 0.3, 0.064, fc=col if not pend else "white", ec=col, lw=1.2, hatch="////" if pend else None, alpha=0.9))
        ax.text(0.02 + 0.3 + 0.03, yy, lab, va="center", fontsize=6.8, color=INK)
    ax.text(0.02, 0.02, "\n".join(textwrap.wrap("solid: supported now. amber: suggested. hatched grey: open until GDOT counts and GPA gate series arrive (DATA_REQUESTS.md). Bar length: share of the joint-gain argument the statement carries.", 60)), fontsize=6.0, color=INK, va="bottom")
    title(ax, "Admissible statements: what route data buys")
    suptitle(fig, "Fig. 3  The evidence ladder: measured effects (left, centre) and the two rungs only traffic data can fill (right)")
    return save(fig, "fig3_evidence_ladder")

def fig4():
    Dl = pd.read_csv(D + "hh_dlm_v1.csv"); fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.9), sharey=True, constrained_layout=True)
    fig.set_constrained_layout_pads(w_pad=0.1, h_pad=0.08)
    xs = [0.5, 2.5, 6.5, 9.5]; xl = ["wk 1", "wk 2\u20134", "wk 5\u20138", "wk 9\u201311"]
    for ax, s in zip(axes, ("ogeecheeton", "woodville")):
        for xi, col, ls in (("none", GREY, ":"), ("tybee", TEAL, "-"), ("loo", EMER, "--")):
            r = Dl[(Dl.site == s) & (Dl.xi == xi)].iloc[0]; v = [r.d_wk1, r.d_wk2_4, r.d_wk5_8, r.d_wk9_11]
            ax.plot(xs, v, ls, color=col, lw=1.8, marker="o", ms=4, label=f"\u03be={xi}  (\u0394BIC, 28-d ramp vs step: {r.dBIC_tau28:.1f})")
            if xi == "tybee": ax.fill_between(xs, np.array(v) - r.se_sm_post, np.array(v) + r.se_sm_post, color=col, alpha=0.12, linewidth=0)
        ax.axhline(0, color=INK, lw=0.7); ax.axvspan(0, 4, color=AMBER, alpha=0.08, lw=0); ax.text(2, 1.62, "4-week ramp window", ha="center", fontsize=6.6, color=AMBER)
        ax.set_xticks(xs); ax.set_xticklabels(xl, fontsize=7); title(ax, LABEL[s]); ax.set_xlabel("weeks after 15 Jul 2026", fontsize=7); ax.tick_params(axis="y", labelsize=6.5)
        subtitle(ax, "measured now: smoothed $\\delta_d$, shaded \u00b11 se (\u03be=ty).  Missing: an adoption curve from gate counts.")
        ax.plot([4, 11], [-1.92, -1.92], color=GREY, lw=6, alpha=0.35, solid_capstyle="butt"); ax.text(7.5, -1.72, "GPA turn-time / connector-use series would sit here (pending)", ha="center", fontsize=6.2, color=GREY)
        ax.legend(fontsize=6.2, loc="lower left", bbox_to_anchor=(0.0, 0.1))
    axes[0].set_ylabel("smoothed $\\delta_d$, \u00b5g m$^{-3}$", fontsize=7); axes[0].set_ylim(-2.1, 1.85)
    suptitle(fig, "Fig. 4  Step or ramp: Ogeecheeton's decrement builds over about four weeks (S11); the cause stays open until route data arrive (S4)")
    return save(fig, "fig4_dlm_ramp")

if __name__ == "__main__":
    ok = [fig1(), fig2(), fig3(), fig4()]
    sys.exit(0 if all(ok) else 1)
