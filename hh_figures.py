"""
hh_figures.py v3.1 -- report figures for hh_preliminary_analysis.tex (cear_8903), with built-in layout QA.
Files are named by content; LaTeX numbers them by order of appearance:
  fig_field   TEMPO source-receptor field (on the fetched Esri imagery when present), decay fits, near/far test
  fig_rose    PM2.5 anomaly roses by wind sector, port-sector increment by wind speed
  fig_ladder  delta forest plot (CR1 vs Driscoll-Kraay), NO2 analogue, admissible-statement ladder
  fig_dlm     smoothed delta_d by week after opening
Style: white page, parchment grid EDE6D6, ink 14141A text, never grey text on colour; teal 1F6F8B measured, crimson
A8302E estimand, emerald 3E6B3E meteorology, amber 8A6A14 satellite & cost, grey 8C8C86 pending.  Minimum 7.5 pt.
On imagery: white veil, white-cased marks, ink-on-white boxed labels (see hh_map.py colour analysis).
QA: every text artist is tested for lying outside the figure and for overlapping another text artist in the same
axes; violations are printed and the figure withheld (exit 1).  Environment rcParams that break layout
(figure.autolayout, axes.labelpad, dpi) are pinned.  argv[1] is used as data directory only if it is a directory.
"""
import os, sys, textwrap, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches, patheffects as pe
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

D = (sys.argv[1].rstrip("\\/") + os.sep) if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.path.dirname(os.path.abspath(__file__)) + os.sep
INK, TEAL, CRIM, EMER, AMBER, AMBER_L, PARCH, GREY = "#14141A", "#1F6F8B", "#A8302E", "#3E6B3E", "#8A6A14", "#D9A93A", "#EDE6D6", "#8C8C86"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
LABEL = {"ogeecheeton": "Ogeecheeton", "hudson": "Hudson Hill", "woodville": "Woodville", "tybee": "Tybee"}
P = (32.1300, -81.1450); FS = 7.5; BBOX = (-81.33, 31.95, -80.80, 32.22); VEIL = 0.38
plt.rcParams["figure.autolayout"] = False; plt.rcParams["figure.dpi"] = 100
plt.rcParams.update({"figure.constrained_layout.use": False, "font.family": "DejaVu Serif", "font.size": FS, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "text.color": INK, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": TEAL,
    "axes.titlepad": 6, "axes.labelpad": 4, "xtick.major.pad": 3, "ytick.major.pad": 3, "axes.labelsize": FS, "xtick.labelsize": FS, "ytick.labelsize": FS,
    "legend.fontsize": FS, "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True, "figure.facecolor": "white",
    "axes.facecolor": "white", "legend.frameon": False, "pdf.fonttype": 42, "mathtext.fontset": "dejavuserif"})
DIVERGE = LinearSegmentedColormap.from_list("tc", [TEAL, "#F4F1EA", CRIM]); BOX = dict(fc="white", ec=INK, lw=0.5, alpha=0.95, pad=1.6, boxstyle="round,pad=0.25")
CASE = [pe.withStroke(linewidth=3.5, foreground="white")]

def _chars(ax): return max(28, int(ax.figure.get_size_inches()[0] * ax.get_position().width * 12.5))
def subtitle(ax, s, width=None, loc="top"):
    y, va = (0.985, "top") if loc == "top" else (0.015, "bottom")
    ax.text(0.015, y, "\n".join(textwrap.wrap(s, width or _chars(ax))), transform=ax.transAxes, fontsize=FS, color=INK, va=va, ha="left", style="italic", linespacing=1.1, bbox=dict(fc="white", ec=PARCH, alpha=0.95, pad=2.5), zorder=20)
def title(ax, s, width=None): ax.set_title("\n".join(textwrap.wrap(s, width or int(_chars(ax) * 0.95))))
def suptitle(fig, s, width=120): fig.suptitle("\n".join(textwrap.wrap(s, width)), x=0.01, y=0.995, ha="left", va="top", fontsize=10, color=INK, fontweight="bold")

def qa(fig, name):
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; bad = []
    def shown(t):
        ax = t.axes
        if ax is None or not hasattr(ax, "get_xlim"): return True
        try:
            x, y = t.get_position()
            if t in ax.get_xticklabels(): return ax.get_xlim()[0] - 1e-9 <= x <= ax.get_xlim()[1] + 1e-9
            if t in ax.get_yticklabels(): return ax.get_ylim()[0] - 1e-9 <= y <= ax.get_ylim()[1] + 1e-9
        except Exception: pass
        return True
    texts = [(t, t.get_window_extent(r)) for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip() and shown(t) and (t.axes is not None or t in fig.texts)]
    for t, b in texts:
        if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2: bad.append(f"out-of-figure: '{t.get_text()[:40]}'")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            ti, bi = texts[i]; tj, bj = texts[j]
            if ti.axes is not None and ti.axes is tj.axes and bi.overlaps(bj):
                ov = max(0, min(bi.x1, bj.x1) - max(bi.x0, bj.x0)) * max(0, min(bi.y1, bj.y1) - max(bi.y0, bj.y0))
                if ov > 0.25 * min(bi.width * bi.height, bj.width * bj.height): bad.append(f"overlap: '{ti.get_text()[:30]}' / '{tj.get_text()[:30]}'")
    for b in bad: print(f"  QA {name}: {b}")
    return len(bad)

def save(fig, name):
    n = qa(fig, name)
    if n: print(f"  {name}: {n} layout violations; not saved"); plt.close(fig); return False
    fig.savefig(D + name + ".pdf"); fig.savefig(D + name + ".png", dpi=300); plt.close(fig); print("wrote", name); return True

def _find(stem):
    for ext in (".png", ".jpg", ".jpeg"):
        if os.path.exists(D + stem + ext): return D + stem + ext

def basemap(ax):
    p = _find("basemap_imagery"); ext = (BBOX[0], BBOX[2], BBOX[1], BBOX[3])
    if p:
        im = plt.imread(p); ax.imshow(im[:, :, :3], extent=ext, zorder=0, aspect="auto")
        ax.add_patch(patches.Rectangle((BBOX[0], BBOX[1]), BBOX[2] - BBOX[0], BBOX[3] - BBOX[1], fc="white", ec="none", alpha=VEIL, zorder=0.5)); return True
    try:
        import contextily as cx; cx.add_basemap(ax, crs="EPSG:4326", source=cx.providers.Esri.WorldImagery, alpha=0.55, attribution_size=5); return True
    except Exception as e:
        print("  basemap unavailable:", type(e).__name__); return False

def fig_field():
    F = pd.read_csv(D + "hh_tempo_field_v2.csv"); Dk = pd.read_csv(D + "hh_tempo_decay_v2.csv")
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.45, 1, 1.05], wspace=0.42, left=0.055, right=0.985, top=0.80, bottom=0.17))
    ax = axes[0]; g = F[(F.source == "P") & (F.win == "all")]
    ax.set_xlim(-81.33, -80.80); ax.set_ylim(31.95, 32.22); ax.set_aspect(1 / np.cos(np.radians(32.1)))
    has = basemap(ax); ax.grid(not has); norm = TwoSlopeNorm(vcenter=0, vmin=-0.4, vmax=1.6)
    sc = ax.scatter(g.lon, g.lat, c=g.delta, cmap=DIVERGE, norm=norm, s=44, marker="s", linewidths=0.3, edgecolors="white", alpha=0.75 if has else 0.95, zorder=3)
    cb = fig.colorbar(sc, ax=ax, fraction=0.05, pad=0.16, location="bottom"); cb.set_label("NO$_2$ excess downwind of the terminal, $10^{15}$ molec cm$^{-2}$", fontsize=FS)
    cb.set_ticks([0, 0.5, 1.0, 1.5]); cb.ax.tick_params(labelsize=FS)
    for r in (6, 15, 25):
        ax.add_patch(patches.Ellipse((P[1], P[0]), 2 * r / (111.32 * np.cos(np.radians(32.1))), 2 * r / 110.57, fill=False, ec=AMBER_L if has else AMBER, lw=1.4, ls=(0, (3, 2)), zorder=4, path_effects=CASE if has else None))
        if r > 6: ax.text(P[1] + r / (111.32 * np.cos(np.radians(32.1))) * 0.7, P[0] - r / 110.57 * 0.74, f"{r} km", fontsize=FS, color=INK, bbox=BOX, zorder=5)
    ax.plot(P[1], P[0], marker="*", ms=16, color=AMBER_L, mec=INK, mew=0.8, zorder=6)
    ax.annotate("Garden City Terminal", (P[1], P[0]), (-10, 12), textcoords="offset points", fontsize=FS, color=INK, fontweight="bold", ha="right", bbox=BOX, zorder=7)
    off = {"ogeecheeton": (-10, -6), "hudson": (10, 3), "woodville": (-10, 8), "tybee": (10, -6)}
    for s, (la, lo) in SITES.items():
        ax.plot(lo, la, "o", ms=8.5, color=TEAL if s != "tybee" else EMER, mec="white", mew=1.4, zorder=6)
        ax.annotate(LABEL[s], (lo, la), off[s], textcoords="offset points", fontsize=FS, color=INK, fontweight="bold", ha="left" if off[s][0] > 0 else "right", bbox=BOX, zorder=7)
    title(ax, "TEMPO NO$_2$ excess under flow from the terminal, all windows")
    subtitle(ax, "measured now.  " + (f"Esri World Imagery, veiled {int(VEIL*100)}% white for contrast." if has else "Offline render: parchment grid; imagery when basemap_imagery.png is present."))
    ax.set_xlabel("longitude"); ax.set_ylabel("latitude")
    ax = axes[1]
    for w, col, lab in (("ctrl25", EMER, "2025 control"), ("post26", CRIM, "post-opening"), ("all", TEAL, "all hours")):
        gg = F[(F.source == "P") & (F.win == w) & F.d_km.between(1, 25)]
        ax.scatter(gg.d_km, gg.delta, s=7, color=col, alpha=0.3, linewidths=0)
        row = Dk[(Dk.source == "P") & (Dk.win == w)].iloc[0]
        d = np.linspace(1, 25, 60); ax.plot(d, row.A_1e15 * np.exp(-d / row.L_km), color=col, lw=1.8, label=f"{lab}: $L$ = {row.L_km:.0f} \u00b1 {row.L_se:.0f} km")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("distance from the terminal, km"); ax.set_ylabel("NO$_2$ excess, $10^{15}$ molec cm$^{-2}$")
    title(ax, "Excess against distance, with fitted e-folding length"); ax.legend(loc="upper right", bbox_to_anchor=(1, 0.86))
    subtitle(ax, "measured now.  A plume resolved at TEMPO scale would give $L$ below about 10 km.")
    ax = axes[2]; pl = Dk[Dk.win == "all"].set_index("source"); order = ["P"] + sorted([i for i in pl.index if i != "P"])
    for k, src in enumerate(order):
        y = len(order) - 1 - k; near, far = pl.loc[src, "delta_near_le6km"], pl.loc[src, "delta_far_15_25km"]; col = AMBER if src == "P" else GREY
        ax.plot([near, far], [y, y], color=col, lw=2.2, alpha=0.9, zorder=2)
        ax.plot(near, y, "o", ms=8, color=col, mec="white", mew=0.8, zorder=3); ax.plot(far, y, "s", ms=7, color="white", mec=col, mew=1.6, zorder=3)
    ax.set_yticks(range(len(order))); ax.set_yticklabels(["terminal" if s == "P" else f"placebo, bearing {int(s[-3:])}\u00b0" for s in order][::-1])
    ax.axvline(0, color=INK, lw=0.6); ax.set_xlabel("NO$_2$ excess downwind, $10^{15}$ molec cm$^{-2}$")
    ax.plot([], [], "o", color=INK, label="within 6 km (near)"); ax.plot([], [], "s", color="white", mec=INK, mew=1.6, label="15\u201325 km (far)"); ax.legend(loc="lower right"); ax.set_ylim(-0.6, len(order) + 0.9)
    title(ax, "Near versus far excess: terminal and eight placebo points")
    subtitle(ax, "measured now.  A true point source lifts near above far (synthetic 6-km plume: 0.96).")
    suptitle(fig, "TEMPO NO$_2$ around Garden City Terminal: the excess is corridor-wide and does not decay with distance from the gate (S10)")
    return save(fig, "fig_field")

def fig_rose():
    R = pd.read_csv(D + "hh_sector_rose.csv"); S = pd.read_csv(D + "hh_increment_by_speed.csv")
    fig = plt.figure(figsize=(10.5, 4.9))
    gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 1, 1, 1.35], height_ratios=[1, 0.16], left=0.03, right=0.985, top=0.80, bottom=0.08, wspace=0.35, hspace=0.05)
    axes = [fig.add_subplot(gs[0, i], projection="polar") for i in range(4)]
    for ax, s in zip(axes, ["ogeecheeton", "hudson", "woodville", "tybee"]):
        g = R[R.site == s].sort_values("sector_deg"); th = np.radians(g.sector_deg.values)
        ax.bar(th, np.abs(g.anom), width=np.radians(28), bottom=0, color=[CRIM if v > 0 else TEAL for v in g.anom], edgecolor="white", linewidth=0.5, alpha=0.9)
        ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_rlim(0, 1.8)
        ax.set_xticks(np.radians([0, 90, 180, 270])); ax.set_xticklabels(["N", "E", "S", "W"]); ax.set_yticks([1.0]); ax.set_yticklabels(["1"]); ax.set_rlabel_position(135)
        ax.grid(color=PARCH); ax.set_facecolor("white")
        if s != "tybee": ax.bar(np.radians({"ogeecheeton": 350, "hudson": 333, "woodville": 357}[s]), 1.8, width=np.radians(60), bottom=0, color=AMBER, alpha=0.14, linewidth=0)
        ax.set_title(LABEL[s], fontsize=9, color=TEAL, pad=8)
    note = fig.add_subplot(gs[1, :4]); note.axis("off")
    note.text(0, 0.5, "\n".join(textwrap.wrap("Bars: mean PM$_{2.5}$ anomaly (\u00b5g m$^{-3}$) by 30\u00b0 sector the wind blows from; crimson above the seasonal mean, teal below; ring = 1 \u00b5g m$^{-3}$. Amber wedge: port sector, \u00b130\u00b0 about the bearing to the terminal. Measured now.", 150)), fontsize=FS, va="center", color=INK)
    ax = fig.add_subplot(gs[:, 4]); order = ["1.5-3", "3-5", ">5"]; x = np.arange(3); w = 0.26
    for k, (s, col) in enumerate((("ogeecheeton", TEAL), ("hudson", CRIM), ("woodville", EMER))):
        g = S[S.site == s].set_index("speed_ms").reindex(order); ax.bar(x + (k - 1) * w, g.increment.values, w, color=col, label=LABEL[s], edgecolor="white")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xticks(x); ax.set_xticklabels(["1.5\u20133", "3\u20135", "above 5"]); ax.set_xlabel("wind speed, m s$^{-1}$")
    ax.set_ylabel("port-sector increment of the anomaly, \u00b5g m$^{-3}$"); title(ax, "Port-sector increment by wind speed"); ax.legend(loc="lower left"); ax.set_ylim(-1.3, 1.9)
    subtitle(ax, "measured now; scales as 1/u; above 5 m/s is frontal northerly air.")
    suptitle(fig, "PM$_{2.5}$ by wind direction: the shared burden arrives from WSW\u2013W at every site (S7); the port is a light-wind, near-field signal")
    return save(fig, "fig_rose")

def fig_ladder():
    M = pd.read_csv(D + "hh_hac_se_v1.csv"); N = pd.read_csv(D + "hh_no2_model_v1.csv"); XI = {"none": "no regional term", "tybee": "Tybee", "loo": "other three sites"}
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.8), gridspec_kw=dict(width_ratios=[1.3, 1.0, 1.25], wspace=1.05, left=0.155, right=0.985, top=0.84, bottom=0.12))
    ax = axes[0]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee", "loo"):
            r = M[(M.site == s) & (M.xi == xi)].iloc[0]
            ax.plot([r.delta - 1.96 * r.se_DK3, r.delta + 1.96 * r.se_DK3], [y, y], color=col, lw=1.3, alpha=0.55)
            ax.plot([r.delta - 1.96 * r.se_daycluster, r.delta + 1.96 * r.se_daycluster], [y, y], color=col, lw=3.2)
            ax.plot(r.delta, y, "o", color=col, mec="white", ms=6.5); ax.text(2.0, y, f"{r.P_neg_DK3:.3f}", va="center", ha="right", fontsize=FS, color=INK)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}. \u00b7 {XI[xi]}"); y -= 1
        y -= 0.6
    ax.text(2.0, 0.6, "P(\u03b4<0)", ha="right", fontsize=FS, color=INK, fontweight="bold")
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs); ax.set_xlim(-2.6, 2.1); ax.set_ylim(y + 0.3, 2.4)
    ax.set_xlabel("post-opening port-sector PM$_{2.5}$ change \u03b4, \u00b5g m$^{-3}$"); title(ax, "Site model: thick = day-cluster 95%, thin = Driscoll\u2013Kraay 95%")
    subtitle(ax, "measured now.  Ogeecheeton stays below zero under every regional term and both error models (S9).")
    ax = axes[1]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee"):
            r = N[(N.site == s) & (N.xi == xi)].iloc[0]
            ax.plot([r.lo, r.hi], [y, y], color=col, lw=3.2); ax.plot(r.delta, y, "o", color=col, mec="white", ms=6.5)
            ax.text(1.45, y, f"{r.P_neg:.2f} \u00b7 {int(r.port_post_scans)}", va="center", ha="right", fontsize=FS, color=INK)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}. \u00b7 {XI[xi]}"); y -= 1
        y -= 0.6
    ax.text(1.45, 0.6, "P(\u03b4<0) \u00b7 scans", ha="right", fontsize=FS, color=INK, fontweight="bold")
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs); ax.set_xlim(-1.6, 1.55); ax.set_ylim(y + 0.3, 2.4)
    ax.set_xlabel("post-opening port-sector NO$_2$ change, $10^{15}$ molec cm$^{-2}$"); title(ax, "NO$_2$ analogue at TEMPO scan hours")
    subtitle(ax, "measured now; suggested only (S12).  38\u201352 port-sector post-opening scans per site.")
    ax = axes[2]; ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    rows = [("S1", "port-sector air carries more NO$_2$", TEAL, False), ("S7", "WSW\u2013W is the shared PM$_{2.5}$ burden", TEAL, False),
            ("S9", "Ogeecheeton port PM$_{2.5}$ fell 0.5\u20131.0", TEAL, False), ("S10", "NO$_2$ excess is corridor-scale", TEAL, False),
            ("S11", "Ogeecheeton change: 4-week ramp", AMBER, False), ("S12", "port NO$_2$ lower after opening", AMBER, False),
            ("S4", "trucks moved to the connector", GREY, True), ("S6", "a named measure is joint-gain", GREY, True)]
    for i, (tag, lab, col, pend) in enumerate(rows):
        yy = 0.80 - i * 0.085
        ax.add_patch(patches.Rectangle((0.02, yy - 0.034), 0.13, 0.068, fc=col if not pend else "white", ec=col, lw=1.3, hatch="////" if pend else None, zorder=2))
        ax.text(0.085, yy, tag, ha="center", va="center", fontsize=FS, color="white" if not pend else INK, fontweight="bold", zorder=3)
        ax.text(0.19, yy, "\n".join(textwrap.wrap(lab, 26)), va="center", fontsize=FS, color=INK, linespacing=1.0)
    ax.text(0.02, 0.02, "\n".join(textwrap.wrap("teal: supported now.  amber: suggested.  hatched: open until GDOT hourly counts and GPA gate series arrive (DATA_REQUESTS.md).", 30)), fontsize=FS, color=INK, va="bottom")
    title(ax, "Admissible statements and what route data would add")
    suptitle(fig, "Model estimates and the statements they support; two statements wait on traffic data")
    return save(fig, "fig_ladder")

def fig_dlm():
    Dl = pd.read_csv(D + "hh_dlm_v1.csv"); XI = {"none": "no regional term", "tybee": "Tybee", "loo": "other three sites"}
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.3), sharey=True, gridspec_kw=dict(wspace=0.08, left=0.07, right=0.985, top=0.84, bottom=0.12))
    xs = [0.5, 2.5, 6.5, 9.5]; xl = ["week 1", "weeks 2\u20134", "weeks 5\u20138", "weeks 9\u201311"]
    for ax, s in zip(axes, ("ogeecheeton", "woodville")):
        for xi, col, ls in (("none", GREY, ":"), ("tybee", TEAL, "-"), ("loo", EMER, "--")):
            r = Dl[(Dl.site == s) & (Dl.xi == xi)].iloc[0]; v = [r.d_wk1, r.d_wk2_4, r.d_wk5_8, r.d_wk9_11]
            ax.plot(xs, v, ls, color=col, lw=1.9, marker="o", ms=4.5, label=f"{XI[xi]}; \u0394BIC ramp vs step {r.dBIC_tau28:.1f}")
            if xi == "tybee": ax.fill_between(xs, np.array(v) - r.se_sm_post, np.array(v) + r.se_sm_post, color=col, alpha=0.12, linewidth=0)
        ax.axhline(0, color=INK, lw=0.7); ax.axvspan(0, 4, color=AMBER, alpha=0.1, lw=0); ax.text(2, 1.5, "four-week ramp window", ha="center", fontsize=FS, color=INK, bbox=BOX)
        ax.set_xticks(xs); ax.set_xticklabels(xl); ax.set_title(LABEL[s]); ax.set_xlabel("time after opening, 15 July 2026")
        subtitle(ax, "measured now: smoothed daily \u03b4; band \u00b11 se (Tybee term).")
        ax.plot([4, 11], [-1.92, -1.92], color=GREY, lw=7, alpha=0.4, solid_capstyle="butt"); ax.text(7.5, -1.7, "GPA turn-time or connector-use series would sit here (pending)", ha="center", fontsize=FS, color=INK, bbox=BOX)
        ax.legend(loc="lower left", bbox_to_anchor=(0.0, 0.12))
    axes[0].set_ylabel("smoothed \u03b4, \u00b5g m$^{-3}$"); axes[0].set_ylim(-2.15, 2.6); [a.set_yticks([-2, -1, 0, 1, 2]) for a in axes]
    suptitle(fig, "Step or ramp: Ogeecheeton's port-sector decrement builds over about four weeks (S11); its cause waits on route data (S4)")
    return save(fig, "fig_dlm")

if __name__ == "__main__":
    ok = [fig_field(), fig_rose(), fig_ladder(), fig_dlm()]
    sys.exit(0 if all(ok) else 1)
