"""
hh_figures.py -- report figures for hh_preliminary_analysis.tex (cear_8903).

Style contract (Palette 19 re-tuned, same as the .tex preamble): white page, parchment grid EDE6D6,
ink 14141A text, teal 1F6F8B = structure / measured-now, crimson A8302E = estimand & threats,
emerald 3E6B3E = meteorology, amber 8A6A14 = satellite & stakeholder cost, grey = pending / not yet measurable.
Every panel is captioned on its own axis with what is measured now (solid) versus what route and gate data
would add (hatched or dashed, grey).  Vector PDF + 300-dpi PNG.

Basemap: when run locally with internet and `contextily` installed, Fig. 1 draws Esri World Imagery under the
TEMPO field (set BASEMAP = "topo" for OpenTopoMap).  Without network it falls back to the parchment grid and
says so in the panel subtitle, so a reviewer always knows what they are looking at.

Inputs (HM.D or the directory given as argv[1]): hh_tempo_field_v2.csv, hh_tempo_decay_v2.csv, hh_sector_rose.csv,
hh_increment_by_speed.csv, hh_model_v2.csv, hh_hac_se_v1.csv, hh_no2_model_v1.csv, hh_dlm_v1.csv.
Outputs: fig1_field_geography.{pdf,png}  fig2_sector_signal.{pdf,png}  fig3_evidence_ladder.{pdf,png}  fig4_dlm_ramp.{pdf,png}
"""
import os, sys, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches, lines
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

D = (sys.argv[1].rstrip("\\/") + os.sep) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + os.sep
BASEMAP = "imagery"   # "imagery" | "topo" | None
INK, TEAL, CRIM, EMER, AMBER, PARCH, GREY = "#14141A", "#1F6F8B", "#A8302E", "#3E6B3E", "#8A6A14", "#EDE6D6", "#8C8C86"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
LABEL = {"ogeecheeton": "Ogeecheeton", "hudson": "Hudson Hill", "woodville": "Woodville", "tybee": "Tybee"}
P = (32.1300, -81.1450)

plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8.5, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "text.color": INK, "axes.titlesize": 9.5, "axes.titleweight": "bold", "axes.titlecolor": TEAL,
    "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True, "figure.facecolor": "white",
    "axes.facecolor": "white", "legend.frameon": False, "pdf.fonttype": 42, "mathtext.fontset": "dejavuserif"})
DIVERGE = LinearSegmentedColormap.from_list("tc", [TEAL, "#F4F1EA", CRIM])
AMBERMAP = LinearSegmentedColormap.from_list("am", ["#FBF8EF", AMBER])

def subtitle(ax, s, color=INK):
    ax.text(0, 1.012, s, transform=ax.transAxes, fontsize=7.4, color=color, va="bottom", style="italic")

def save(fig, name):
    fig.savefig(D + name + ".pdf", bbox_inches="tight"); fig.savefig(D + name + ".png", dpi=300, bbox_inches="tight"); plt.close(fig)
    print("wrote", name)

def basemap(ax):
    if BASEMAP is None: return False
    try:
        import contextily as cx
        src = cx.providers.Esri.WorldImagery if BASEMAP == "imagery" else cx.providers.OpenTopoMap
        cx.add_basemap(ax, crs="EPSG:4326", source=src, alpha=0.55, attribution_size=5)
        return True
    except Exception as e:
        print("  basemap unavailable:", type(e).__name__); return False

# ---------- Fig 1: TEMPO source-receptor field on the map ----------
def fig1():
    F = pd.read_csv(D + "hh_tempo_field_v2.csv"); Dk = pd.read_csv(D + "hh_tempo_decay_v2.csv")
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.9), gridspec_kw=dict(width_ratios=[1.35, 1, 1]))
    ax = axes[0]
    g = F[(F.source == "P") & (F.win == "all")]
    ax.set_xlim(-81.42, -80.80); ax.set_ylim(31.90, 32.27); ax.set_aspect(1 / np.cos(np.radians(32.1)))
    has = basemap(ax)
    norm = TwoSlopeNorm(vcenter=0, vmin=-0.4, vmax=1.6)
    sc = ax.scatter(g.lon, g.lat, c=g.delta, cmap=DIVERGE, norm=norm, s=46, marker="s", linewidths=0, alpha=0.92 if not has else 0.78, zorder=3)
    cb = fig.colorbar(sc, ax=ax, fraction=0.04, pad=0.02); cb.set_label(r"$\Delta^P_c$  NO$_2$ downwind of $P$ minus other  ($10^{15}$ molec cm$^{-2}$)", fontsize=7)
    for r in (6, 15, 25):
        ax.add_patch(patches.Ellipse((P[1], P[0]), 2 * r / (111.32 * np.cos(np.radians(32.1))), 2 * r / 110.57, fill=False, ec=AMBER, lw=0.8, ls=(0, (3, 2)), zorder=4))
    ax.plot(P[1], P[0], marker="*", ms=12, color=AMBER, mec=INK, mew=0.5, zorder=6)
    ax.annotate("Garden City Terminal $P$", (P[1], P[0]), (8, 8), textcoords="offset points", fontsize=7, color=AMBER)
    for s, (la, lo) in SITES.items():
        ax.plot(lo, la, "o", ms=6.5, color=TEAL if s != "tybee" else EMER, mec="white", mew=0.8, zorder=6)
        ax.annotate(LABEL[s], (lo, la), (6, -9 if s == "woodville" else 5), textcoords="offset points", fontsize=7, color=INK)
    ax.set_title("TEMPO NO$_2$ excess under flow from the terminal, all windows")
    subtitle(ax, "basemap: Esri World Imagery" if has else "basemap unavailable offline; parchment grid only (run locally with contextily)", GREY if not has else INK)
    ax.set_xlabel("longitude"); ax.set_ylabel("latitude")
    ax.text(0.02, 0.03, "rings: 6, 15, 25 km from $P$.  Field is flat in distance:\nno resolved point source; corridor-scale burden (S10).", transform=ax.transAxes, fontsize=6.8, va="bottom",
            bbox=dict(fc="white", ec=PARCH, alpha=0.9))
    # panel b: delta vs distance with decay fits
    ax = axes[1]
    for w, col, lab in (("ctrl25", EMER, "ctrl25"), ("post26", CRIM, "post26"), ("all", TEAL, "all")):
        gg = F[(F.source == "P") & (F.win == w) & F.d_km.between(1, 25)]
        ax.scatter(gg.d_km, gg.delta, s=7, color=col, alpha=0.35, linewidths=0)
        row = Dk[(Dk.source == "P") & (Dk.win == w)].iloc[0]
        d = np.linspace(1, 25, 60); ax.plot(d, row.A_1e15 * np.exp(-d / row.L_km), color=col, lw=1.6, label=f"{lab}: $L$={row.L_km:.0f}\u00b1{row.L_se:.0f} km")
    ax.axhline(0, color=INK, lw=0.6); ax.set_xlabel("distance from $P$ (km)"); ax.set_ylabel(r"$\Delta^P_c$ ($10^{15}$)")
    ax.set_title("Decay with distance: unresolved"); ax.legend(fontsize=6.8, loc="upper right")
    subtitle(ax, "measured now.  A resolved plume would show $L\\lesssim 10$ km.")
    # panel c: placebo ranking
    ax = axes[2]
    pl = Dk[Dk.win == "all"].set_index("source").near_minus_far.sort_values()
    cols = [AMBER if i == "P" else GREY for i in pl.index]
    ax.barh(range(len(pl)), pl.values, color=cols, edgecolor="white")
    ax.set_yticks(range(len(pl))); ax.set_yticklabels([i.replace("placebo_", "placebo ") for i in pl.index], fontsize=7)
    ax.axvline(0, color=INK, lw=0.6); ax.set_xlabel(r"near ($\leq$6 km) minus far (15\u201325 km)  ($10^{15}$)")
    ax.set_title("Placebo ring: $P$ is not a sink, not a resolved source")
    subtitle(ax, "measured now.  NF$^P$ = +0.01; eight placebos negative.")
    fig.suptitle("Fig. 1  Where the NO$_2$ burden sits: corridor-scale, not gate-local", x=0.01, ha="left", fontsize=10.5, color=INK, fontweight="bold")
    save(fig, "fig1_field_geography")

# ---------- Fig 2: sector rose + dilution ----------
def fig2():
    R = pd.read_csv(D + "hh_sector_rose.csv"); S = pd.read_csv(D + "hh_increment_by_speed.csv")
    fig = plt.figure(figsize=(10.2, 3.9)); gs = fig.add_gridspec(1, 5, width_ratios=[1, 1, 1, 1, 1.25])
    axes = [fig.add_subplot(gs[0, i], projection="polar") for i in range(4)]
    for ax, s in zip(axes, ["ogeecheeton", "hudson", "woodville", "tybee"]):
        g = R[R.site == s].sort_values("sector_deg"); th = np.radians(g.sector_deg.values)
        colors = [CRIM if v > 0 else TEAL for v in g.anom]
        ax.bar(th, np.abs(g.anom), width=np.radians(28), bottom=0, color=colors, edgecolor="white", linewidth=0.5, alpha=0.9)
        ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_rlim(0, 1.8)
        ax.set_xticks(np.radians([0, 90, 180, 270])); ax.set_xticklabels(["N", "E", "S", "W"], fontsize=7); ax.set_yticks([0.5, 1.0, 1.5]); ax.set_yticklabels(["0.5", "1", "1.5"], fontsize=6)
        ax.grid(color=PARCH); ax.set_facecolor("white")
        if s != "tybee":
            b = {"ogeecheeton": 350, "hudson": 333, "woodville": 357}[s]
            ax.bar(np.radians(b), 1.8, width=np.radians(60), bottom=0, color=AMBER, alpha=0.12, linewidth=0)
        ax.set_title(LABEL[s], fontsize=9, color=TEAL, pad=8)
    axes[0].text(-0.1, -0.18, "bars: mean PM$_{2.5}$ anomaly by 30\u00b0 sector the wind blows from; crimson > 0, teal < 0 (\u00b5g m$^{-3}$).  Amber wedge: port sector $\\pm30\u00b0$ about the bearing to $P$.",
                 transform=axes[0].transAxes, fontsize=6.8, color=INK)
    ax = fig.add_subplot(gs[0, 4])
    order = ["1.5-3", "3-5", ">5"]; x = np.arange(3); w = 0.26
    for k, (s, col) in enumerate((("ogeecheeton", TEAL), ("hudson", CRIM), ("woodville", EMER))):
        g = S[S.site == s].set_index("speed_ms").reindex(order)
        ax.bar(x + (k - 1) * w, g.increment.values, w, color=col, label=LABEL[s], edgecolor="white")
        for xi_, v, n in zip(x + (k - 1) * w, g.increment.values, g.port_h.values):
            if np.isfinite(v): ax.text(xi_, v + (0.05 if v >= 0 else -0.12), f"{int(n)} h", ha="center", fontsize=5.8, color=GREY)
    ax.axhline(0, color=INK, lw=0.6); ax.set_xticks(x); ax.set_xticklabels([f"{o} m s$^{{-1}}$" for o in order], fontsize=7)
    ax.set_ylabel("port-sector increment of anomaly (\u00b5g m$^{-3}$)"); ax.set_title("Dilution: port signal only in light wind"); ax.legend(fontsize=7, loc="lower left")
    subtitle(ax, "measured now.  Scales as $1/u$; $>5$ m s$^{-1}$ is frontal northerly air.")
    fig.suptitle("Fig. 2  What the wind says now: the main PM$_{2.5}$ burden arrives from WSW\u2013W at every site (S7); the port is a light-wind, near-field signal", x=0.01, ha="left", fontsize=10.5, fontweight="bold")
    save(fig, "fig2_sector_signal")

# ---------- Fig 3: evidence ladder ----------
def fig3():
    M = pd.read_csv(D + "hh_hac_se_v1.csv"); N = pd.read_csv(D + "hh_no2_model_v1.csv")
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 4.0), gridspec_kw=dict(width_ratios=[1.25, 1, 1.15]))
    ax = axes[0]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee", "loo"):
            r = M[(M.site == s) & (M.xi == xi)].iloc[0]
            ax.plot([r.delta - 1.96 * r.se_DK3, r.delta + 1.96 * r.se_DK3], [y, y], color=col, lw=1.2, alpha=0.55)
            ax.plot([r.delta - 1.96 * r.se_daycluster, r.delta + 1.96 * r.se_daycluster], [y, y], color=col, lw=3.0)
            ax.plot(r.delta, y, "o", color=col, mec="white", ms=6)
            ax.text(1.35, y, f"P={r.P_neg_DK3:.3f}", va="center", fontsize=6.5, color=GREY)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}  \u03be={xi}"); y -= 1
        y -= 0.5
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=7); ax.set_xlim(-2.6, 1.9)
    ax.set_xlabel(r"$\hat\delta_s$ (\u00b5g m$^{-3}$), 95% CR1 (thick) and Driscoll\u2013Kraay L=3 (thin)")
    ax.set_title("PM$_{2.5}$ site model (S9)"); subtitle(ax, "measured now.  Ogeecheeton < 0 under every \u03be and both error models.")
    ax = axes[1]; y = 0; ticks, labs = [], []
    for s, col in (("ogeecheeton", TEAL), ("woodville", EMER), ("hudson", CRIM)):
        for xi in ("none", "tybee"):
            r = N[(N.site == s) & (N.xi == xi)].iloc[0]
            ax.plot([r.lo, r.hi], [y, y], color=col, lw=3.0); ax.plot(r.delta, y, "o", color=col, mec="white", ms=6)
            ax.text(0.55, y, f"P={r.P_neg:.2f}  n={int(r.port_post_scans)}", va="center", fontsize=6.5, color=GREY)
            ticks.append(y); labs.append(f"{LABEL[s][:3]}  \u03be={xi}"); y -= 1
        y -= 0.5
    ax.axvline(0, color=INK, lw=0.7); ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=7); ax.set_xlim(-1.6, 1.4)
    ax.set_xlabel(r"$\hat\delta^n_s$ ($10^{15}$ molec cm$^{-2}$), 95% CR1"); ax.set_title("NO$_2$ analogue (S12)")
    subtitle(ax, "measured now; suggested only.  38\u201352 port\u00d7post scans per site is the binding constraint.")
    ax = axes[2]; ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    rows = [("S1  port air carries more NO$_2$", TEAL, 1.0, False), ("S7  WSW\u2013W is the shared PM$_{2.5}$ burden", TEAL, 1.0, False),
            ("S9  og port PM$_{2.5}$ fell 0.5\u20131.0 \u00b5g m$^{-3}$", TEAL, 1.0, False), ("S10 NO$_2$ excess is corridor-scale", TEAL, 1.0, False),
            ("S11 og change is a ~4-week ramp", AMBER, 0.6, False), ("S12 port NO$_2$ lower post-opening", AMBER, 0.6, False),
            ("S4  trucks moved to the connector", GREY, 0.45, True), ("S6  a named measure is joint-gain", GREY, 0.3, True)]
    for i, (lab, col, wdt, pend) in enumerate(rows):
        yy = 0.93 - i * 0.115
        ax.add_patch(patches.Rectangle((0.03, yy - 0.04), wdt * 0.6, 0.075, fc=col if not pend else "white", ec=col, lw=1.2, hatch="////" if pend else None, alpha=0.9))
        ax.text(0.03 + wdt * 0.6 + 0.02, yy, lab, va="center", fontsize=7.2, color=INK)
    ax.text(0.03, 0.02, "solid = supported now;  amber = suggested;  hatched grey = open, needs GDOT counts + GPA gate series\n(DATA_REQUESTS.md).  Width is the share of the joint-gain argument each statement carries.", fontsize=6.4, color=INK, va="bottom")
    ax.set_title("Admissible statements: what route data buys")
    fig.suptitle("Fig. 3  The evidence ladder: measured effects (left), and the two rungs that only traffic data can fill (right)", x=0.01, ha="left", fontsize=10.5, fontweight="bold")
    save(fig, "fig3_evidence_ladder")

# ---------- Fig 4: DLM weekly path ----------
def fig4():
    Dl = pd.read_csv(D + "hh_dlm_v1.csv")
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.6), sharey=True)
    xs = [0.5, 2.5, 6.5, 9.5]; xl = ["wk 1", "wk 2\u20134", "wk 5\u20138", "wk 9\u201311"]
    for ax, s in zip(axes, ("ogeecheeton", "woodville")):
        for xi, col, ls in (("none", GREY, ":"), ("tybee", TEAL, "-"), ("loo", EMER, "--")):
            r = Dl[(Dl.site == s) & (Dl.xi == xi)].iloc[0]
            v = [r.d_wk1, r.d_wk2_4, r.d_wk5_8, r.d_wk9_11]
            ax.plot(xs, v, ls, color=col, lw=1.8, marker="o", ms=4, label=f"\u03be={xi}  (\u0394BIC$_{{28d}}$={r.dBIC_tau28:.1f})")
            if xi == "tybee": ax.fill_between(xs, np.array(v) - r.se_sm_post, np.array(v) + r.se_sm_post, color=col, alpha=0.12, linewidth=0)
        ax.axhline(0, color=INK, lw=0.7); ax.axvspan(0, 4, color=AMBER, alpha=0.08, lw=0)
        ax.text(2, 1.55, "4-week ramp window", ha="center", fontsize=7, color=AMBER)
        ax.set_xticks(xs); ax.set_xticklabels(xl); ax.set_title(LABEL[s]); ax.set_xlabel("weeks after 15 Jul 2026")
        subtitle(ax, "measured now: smoothed $\\delta_d$; shaded = \u00b11 se (\u03be=ty).  What is missing: an adoption curve from gate counts to regress on.", INK)
    axes[0].set_ylabel(r"smoothed $\delta_d$ (\u00b5g m$^{-3}$)"); axes[0].set_ylim(-2.1, 1.8)
    for ax in axes: ax.legend(fontsize=6.8, loc="lower left")
    for ax in axes:
        ax.plot([4, 11], [-1.9, -1.9], color=GREY, lw=6, alpha=0.35, solid_capstyle="butt"); ax.text(7.5, -1.75, "GPA turn-time / connector-use series would sit here (pending)", ha="center", fontsize=6.4, color=GREY)
    fig.suptitle("Fig. 4  Step or ramp: Ogeecheeton's decrement builds over about four weeks (S11); cause stays open until route data arrive (S4)", x=0.01, ha="left", fontsize=10.5, fontweight="bold")
    save(fig, "fig4_dlm_ramp")

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4()
