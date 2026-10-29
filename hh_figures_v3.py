"""hh_figures_v3.py v0.5 (fig_westside quarter-audit marks) -- 2026-10-12 CEAR v1.0.19 (patch_v1019a on v0.3.2). Figures 6-9 of hh_preliminary_analysis.tex under the one repository style.
  fig_gaq_resolution  (Fig 6)  met/gaq_cluster_resolution_v1.csv
  fig_mdm_510649_bf   (Fig 7)  Queen-Smith DLM of hh_network_mdm.py on the Drakewell daily files (any folder given by --tada, default
                               tada_raw/drakewell; station id matched anywhere in the file name, e.g. 000000510649-051-0649.csv)
  fig_sigma_theta     (Fig 8)  met/ksav_1min_hourly_v1.csv (scatter) + met/ksav_sigma_theta_v1.csv (class quantiles)
  fig_met_equivalence (Fig 9)  met/hh_met_equivalence_tv_v1.csv + met/hh_met_equivalence_marginals_v1.csv
Encoding (hh_figures.py v3.8 / hh_style, Palette 20 Denim): ink 14141A; indigo 2B3F7A measured / pre26 / night; rust 9C3B1E estimand /
post26 / tau / PM2.5 outcome; sage 4A6B3A meteorology / ctrl25; orchid 93286B satellite or cost; amber B4763C (Palette 5) day, the warm half
of the diurnal pair; grey 8C8C86 pending / history; denim wash DDE3F2 grid; white ground; DejaVu Serif; nothing under 7.5 pt; legends below
the axes. Every colour carries a role the caption uses; bar order is an argument (share, calendar), never file order.
v0.2 replaces v0.1.x (sage/grey day-night pair had no contrast; indigo/grey in Fig 6 duplicated the test line; Drakewell glob never matched).
QA (v3.8): text outside the canvas, text over text, or a legend over an axes withholds the file (exit 1).
Usage: python hh_figures_v3.py [gaq|mdm|sigma|met|all] [--tada DIR]      python hh_figures_v3.py --selftest
"""
import sys, os, re, glob, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import hh_style; hh_style.apply()   # v0.4: no silent fallback -- without it the host rc coloured tick labels #13343B and the page #F3F3EE
INK, IND, RUST, SAGE, ORCH, GREY, PARCH, AMBER = "#14141A", "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#8C8C86", "#DDE3F2", "#B4763C"
FS = 7.5
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "savefig.edgecolor": "white",
    "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif", "font.size": FS, "text.color": INK, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "xtick.labelcolor": INK, "ytick.labelcolor": INK, "axes.labelsize": FS, "xtick.labelsize": FS, "ytick.labelsize": FS,
    "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": IND, "axes.titlepad": 6, "axes.grid": True, "grid.color": PARCH,
    "grid.linewidth": 0.9, "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": FS, "pdf.fonttype": 42, "savefig.dpi": 300,
    "figure.autolayout": False, "figure.constrained_layout.use": False})
TAU = pd.Timestamp("2026-07-15")

def qa(fig, name, gap_px=6):
    """v0.4: a figure is withheld for (i) text outside the canvas, (ii) text over text, (iii) a legend over an axes, and (iv) two tick
    labels on one axis closer than gap_px (6 px at 100 dpi = 4.3 pt), which is the kerning defect the overlap test let through."""
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; bad = []
    legs = list(fig.legends) + [ax.get_legend() for ax in fig.axes if ax.get_legend()]
    legtxt = {id(t) for lg in legs for t in lg.get_texts()}
    texts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip() and (t.axes is not None or t in fig.texts or id(t) in legtxt)]
    bb = [(t, t.get_window_extent(r)) for t in texts]
    area = lambda a, b: max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))
    for t, b in bb:
        if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2: bad.append(f"out-of-figure: '{t.get_text()[:30]}'")
    for i in range(len(bb)):
        for j in range(i + 1, len(bb)):
            if area(bb[i][1], bb[j][1]) > 4: bad.append(f"overlap: '{bb[i][0].get_text()[:30]}' / '{bb[j][0].get_text()[:30]}'")
    for ax in fig.axes:
        for axis, horiz in ((ax.xaxis, True), (ax.yaxis, False)):
            lab = [t.get_window_extent(r) for t in axis.get_ticklabels() if t.get_visible() and t.get_text().strip()]
            lab.sort(key=lambda e: e.x0 if horiz else e.y0)
            for p, q in zip(lab, lab[1:]):
                gap = (q.x0 - p.x1) if horiz else (q.y0 - p.y1)
                if gap < gap_px: bad.append(f"tick labels {gap:.1f} px apart on {'x' if horiz else 'y'} axis of '{ax.get_title()[:25]}'")
    for lg in legs:
        lb = lg.get_window_extent(r)
        for ax in fig.axes:
            if area(lb, ax.get_window_extent(r)) > 4: bad.append("legend over axes")
    for m in bad: print(f"  QA {name}: {m}")
    return len(bad)

def save(fig, name, out="."):
    try:
        if qa(fig, name): raise ValueError("Layout QA failed: " + name)
        import hh_style
        hh_style.save_checked(fig, os.path.join(out,name))
        print("wrote", name)
        return True
    finally:
        plt.close(fig)

def figlegend(fig, handles, labels, ncol, y=0.01):
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(0.5, y), ncol=ncol, handlelength=2.0, columnspacing=1.4)

# ---------------- Fig 6
def fig_gaq(met="met", out="."):
    g = pd.read_csv(f"{met}/gaq_cluster_resolution_v1.csv").sort_values("share", ascending=False).reset_index(drop=True)
    lab = {"co": "CO", "no2": "NO$_2$", "so2": "SO$_2$", "pm25": "PM$_{2.5}$", "o3": "O$_3$", "pm10": "PM$_{10}$"}; x = np.arange(len(g))
    col = [RUST if p == "pm25" else (IND if q < 1e-3 else GREY) for p, q in zip(g.pollutant, g.p_greater_half)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw=dict(width_ratios=[1.3, 1], wspace=0.38, left=0.09, right=0.985, top=0.88, bottom=0.31))
    a.bar(x, g.share, color=col, width=0.62, zorder=2); a.errorbar(x, g.share, yerr=[g.share - g.lo, g.hi - g.share], fmt="none", ecolor=INK, lw=0.8, capsize=2, zorder=3)
    a.axhline(0.5, color=INK, lw=0.8, ls="--", zorder=1); a.text(len(g) - 0.55, 0.52, r"$\pi=1/2$", ha="right", va="bottom", fontsize=FS, color=INK)
    a.set_xticks(x); a.set_xticklabels([lab[p] for p in g.pollutant]); a.set_ylim(0, 1.08); a.set_ylabel(r"$\hat\pi$, share of hours resolved")
    a.set_title(r"(a) does the field tell og, hh and P apart?")
    rmax = g.loc[g.p_greater_half < 1e-3, "ratio"].max()
    b.bar(x, g.ratio.clip(lower=1e-4), color=col, width=0.62, zorder=2); b.set_yscale("log"); b.set_ylim(1e-4, 1)
    b.axhline(rmax, color=INK, lw=0.8, ls="--", zorder=1); b.text(len(g) - 0.55, rmax * 1.25, f"{rmax:.2f}", ha="right", va="bottom", fontsize=FS, color=INK)
    b.set_xticks(x); b.set_xticklabels([lab[p] for p in g.pollutant]); b.set_ylabel("spatial sd / hourly sd"); b.set_title("(b) and by how much, when it does")
    figlegend(fig, [Patch(fc=RUST), Patch(fc=IND), Patch(fc=GREY)], [r"PM$_{2.5}$, the outcome variable", r"gases resolved ($p<10^{-3}$)", "not resolved"], 3)
    return save(fig, "fig_gaq_resolution", out)

# ---------------- Fig 7
def mdm_path(tada="tada_raw/drakewell", child="510649", parent="510107"):
    import hh_network_mdm as M
    H = {}
    for f in sorted(glob.glob(os.path.join(tada, "*.csv")) + glob.glob(os.path.join(tada, "**", "*.csv"), recursive=True)):
        m = re.search(r"(51\d{4})", os.path.basename(f))
        if not m or m.group(1) not in (child, parent): continue
        g = M.load(f)
        if g is not None and len(g): H[m.group(1)] = pd.concat([H.get(m.group(1), pd.Series(dtype=float)), g]).groupby(level=0).sum()
    if child not in H or parent not in H:
        print(f"  fig_mdm_510649_bf: found {sorted(H)} under {tada}; need {child} and {parent}; skipped (pass --tada DIR)"); return None
    df = pd.concat({child: H[child], parent: H[parent]}, axis=1).dropna(); df = df[(df > 0).all(axis=1)]
    X = np.column_stack([np.ones(len(df)), df[parent].values]); y = df[child].values
    Mf, Cs, S, lpd, es = M.dlm_reg(y, X, 0.98); _, _, _, lpd0, _ = M.dlm_reg(y, X, 1.0)
    return pd.DataFrame(dict(date=df.index, alpha=Mf[:, 1], sd=Cs[:, 1], lbf=lpd - lpd0, e=es))

def fig_mdm(path=None, out=".", tada="tada_raw/drakewell"):
    p = path if path is not None else mdm_path(tada)
    if p is None: return True
    p = p.copy(); p["date"] = pd.to_datetime(p.date)
    fig, axes = plt.subplots(3, 1, figsize=(7.0, 4.6), sharex=True, gridspec_kw=dict(hspace=0.45, left=0.09, right=0.92, top=0.93, bottom=0.17, height_ratios=[1.3, 1, 0.9]))
    a, b, c = axes
    a.fill_between(p.date, p.alpha - 1.96 * p.sd, p.alpha + 1.96 * p.sd, color=IND, alpha=0.15, lw=0); a.plot(p.date, p.alpha, color=IND, lw=1.3)
    a.axhline(0, color=INK, lw=0.5); a.set_ylabel(r"$\alpha_{B,t}$"); a.set_title(r"(a) filtered $\alpha_{B,t}$: Louisville Rd heavy count per Brampton Rd heavy count, $\delta=0.98$")
    b.bar(p.date, p.lbf, width=1.0, color=GREY, lw=0); b2 = b.twinx(); b2.plot(p.date, p.lbf.cumsum(), color=RUST, lw=1.2); b2.grid(False)
    b.set_ylabel(r"daily $\log\mathrm{BF}$"); b2.set_ylabel("cumulative", color=RUST); b2.tick_params(axis="y", colors=RUST); b.set_title(r"(b) evidence for time variation, day by day and accrued")
    c.plot(p.date, p.e, color=INK, lw=0.7); c.axhline(0, color=INK, lw=0.5); c.set_ylabel(r"$e_t/\sqrt{Q_t}$"); c.set_title("(c) standardised one-step forecast error")
    for ax in axes: ax.axvline(TAU, color=RUST, lw=0.9, ls=":")
    figlegend(fig, [Line2D([], [], color=IND, lw=1.3), Patch(fc=IND, alpha=0.15), Patch(fc=GREY), Line2D([], [], color=RUST), Line2D([], [], color=RUST, ls=":")],
              [r"$\alpha_{B,t}$", "95% band", r"daily $\log\mathrm{BF}$", r"cumulative $\log\mathrm{BF}$", r"$\tau$ = 2026-07-15"], 5)
    return save(fig, "fig_mdm_510649_bf", out)

# ---------------- Fig 8
def fig_sigma(met="met", out=".", hourly=None):
    q = pd.read_csv(f"{met}/ksav_sigma_theta_v1.csv"); q = q[q.U_class != "ALL"].copy(); q["day"] = q.day.astype(str).isin(["True", "1", "day"])
    cls = ["0.5-1.5", "1.5-3", "3-5", ">5"]; x = np.arange(4); DAY, NIGHT = AMBER, IND
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.8), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.36, left=0.09, right=0.985, top=0.88, bottom=0.30))
    h = hourly if hourly is not None else (pd.read_csv(f"{met}/ksav_1min_hourly_v1.csv", parse_dates=["hour"]) if os.path.exists(f"{met}/ksav_1min_hourly_v1.csv") else None)
    if h is not None:
        h = h[(h.n_valid >= 30) & (h.ws_scalar < 60)].copy(); lt = h["hour"].dt.tz_convert("America/New_York") if h["hour"].dt.tz is not None else h["hour"]
        h["day"] = lt.dt.hour.between(8, 17); h["U"] = h.ws_vector * 0.5144; h = h[h.U > 0.5]
        for dy, col in ((False, NIGHT), (True, DAY)):
            d = h[h.day == dy]; a.scatter(d.U, d.sigma_theta, s=3, alpha=0.35, color=col, lw=0, rasterized=True)
    for thr in (22.5, 17.5, 12.5, 7.5, 3.8): a.axhline(thr, color=INK, lw=0.5, ls=":")
    a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(0.5, 15); a.set_ylim(1, 110); a.set_xlabel(r"$U$, m s$^{-1}$"); a.set_ylabel(r"$\sigma_\theta$, deg")
    a.set_title(r"(a) $\sigma_\theta$ against $U$, hour by hour")
    for dy, col, dx in ((True, DAY, -0.12), (False, NIGHT, 0.12)):
        m = q[q.day == dy].set_index("U_class").reindex(cls)
        b.errorbar(x + dx, m.p50, yerr=[m.p50 - m.p10, m.p90 - m.p50], fmt="o", ms=4.5, color=col, mec="white", mew=0.6, capsize=2, lw=1.2)
    b.set_xticks(x); b.set_xticklabels(cls); b.set_yscale("log"); b.set_ylim(2, 100); b.set_xlabel(r"$U$ class, m s$^{-1}$"); b.set_ylabel(r"$\sigma_\theta$, deg")
    b.set_title("(b) by class: median, p10--p90")
    figlegend(fig, [Line2D([], [], marker="o", color=DAY, ls="none", ms=5), Line2D([], [], marker="o", color=NIGHT, ls="none", ms=5), Line2D([], [], color=INK, ls=":", lw=0.5)],
              ["day, 08--17 LT", "night", "Pasquill cuts A|B..E|F: 22.5, 17.5, 12.5, 7.5, 3.8$^\\circ$"], 3)
    return save(fig, "fig_sigma_theta", out)

# ---------------- Fig 9
def fig_met(met="met", out="."):
    tv = pd.read_csv(f"{met}/hh_met_equivalence_tv_v1.csv").set_index("pair"); mg = pd.read_csv(f"{met}/hh_met_equivalence_marginals_v1.csv")
    WCOL = {"ctrl25": SAGE, "pre26": IND, "post26": RUST}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.42, left=0.14, right=0.985, top=0.88, bottom=0.33))
    pairs = ["post26_vs_ctrl25", "post26_vs_pre26", "pre26_vs_ctrl25"]; lab = {"post26_vs_ctrl25": "post26, ctrl25", "post26_vs_pre26": "post26, pre26", "pre26_vs_ctrl25": "pre26, ctrl25"}
    PCOL = {"post26_vs_ctrl25": RUST, "post26_vs_pre26": RUST, "pre26_vs_ctrl25": IND}; PMK = {"post26_vs_ctrl25": "o", "post26_vs_pre26": "s", "pre26_vs_ctrl25": "o"}
    y = np.arange(len(pairs))[::-1]; h = tv.loc["consecutive_years_2008-2025"]; nf = tv.loc["sampling_noise_floor_ctrl25"]
    a.axvspan(h.tv_lo, h.tv_hi, color=PARCH, lw=0, zorder=0); a.axvline(h.tv_mean, color=GREY, lw=0.8); a.axvline(nf.tv_mean, color=GREY, ls="--", lw=0.9)
    for yi, p in zip(y, pairs):
        r = tv.loc[p]; a.errorbar(r.tv_mean, yi, xerr=[[r.tv_mean - r.tv_lo], [r.tv_hi - r.tv_mean]], fmt=PMK[p], color=PCOL[p], mec="white", mew=0.6, ms=5.5, capsize=2, lw=1.1, zorder=3)
        if pd.notna(r.pct_among_all_hist_pairs): a.text(r.tv_hi + 0.01, yi, f"pct {r.pct_among_all_hist_pairs:.2f}", va="center", fontsize=FS, color=INK)
    a.set_yticks(y); a.set_yticklabels([lab[p] for p in pairs]); a.set_xlim(0.05, 0.47); a.set_ylim(-0.7, len(pairs) - 0.3)
    a.set_xlabel(r"$\mathrm{TV}(W_a,W_b)$, $K=86$"); a.set_title(r"(a) $\mathrm{TV}$ of window pairs")
    vars_ = ["port", "onshore_pm", "calm", "stab_S", "stab_N", "stab_U"]; vlab = {"port": "Port", "onshore_pm": "onshore", "calm": "calm", "stab_S": "stable", "stab_N": "neutral", "stab_U": "unstable"}
    wins = ["ctrl25", "pre26", "post26"]; off = {"ctrl25": -0.24, "pre26": 0.0, "post26": 0.24}; x = np.arange(len(vars_))
    pb = mg[(mg.window == "placebo_2008-2025") & (mg["var"] == "port")].iloc[0]
    b.add_patch(plt.Rectangle((x[0] - 0.42, pb.lo), 0.84, pb.hi - pb.lo, color=PARCH, lw=0, zorder=0))
    for w in wins:
        d = mg[(mg.window == w) & (mg["var"].isin(vars_))].set_index("var").loc[vars_]
        b.bar(x + off[w], d.value, width=0.22, color=WCOL[w], edgecolor="white", lw=0.6, zorder=2)
        b.errorbar(x + off[w], d.value, yerr=[d.value - d.lo, d.hi - d.value], fmt="none", ecolor=INK, lw=0.6, capsize=1.5, zorder=3)
    b.set_xticks(x); b.set_xticklabels([vlab[v] for v in vars_]); b.set_ylabel(r"$\Pr(\cdot\mid W)$"); b.set_ylim(0, 0.64); b.set_title(r"(b) marginal shares by window")
    figlegend(fig, [Patch(fc=SAGE), Patch(fc=IND), Patch(fc=RUST), Line2D([], [], marker="s", color=RUST, ls="none", mec="white"), Patch(fc=PARCH), Line2D([], [], color=GREY, ls="--")],
              ["ctrl25", "pre26", "post26", "post26 vs pre26", "2008--2025 band", "sampling floor"], 6)
    return save(fig, "fig_met_equivalence", out)

# ---------------- Fig 11
def fig_femrecon(met="met", out="."):
    """(a) window-mean excess over Tybee, post26 - ctrl25, from met/aqs_fem_vs_receptors_v1.csv (day bootstrap);
    (b) delta_s under xi = 0 and xi = a_ty from met/hh_model_basis_sensitivity_v1.csv (corrected basis for the PurpleAir units, raw
    for the T640, which needs none). Site colours as everywhere: og indigo, hh rust, wv sage, T640 orchid."""
    a_ = pd.read_csv(f"{met}/aqs_fem_vs_receptors_v1.csv").set_index("series"); b_ = pd.read_csv(f"{met}/hh_model_basis_sensitivity_v1.csv")
    rows = [("FEM_1002", "fem1002", "pm25", "LA T640", ORCH), ("og", "ogeecheeton", "pm25loc", "og", IND), ("hh", "hudson", "pm25loc", "hh", RUST), ("wv", "woodville", "pm25loc", "wv", SAGE)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.7), gridspec_kw=dict(wspace=0.12, left=0.10, right=0.985, top=0.88, bottom=0.30), sharey=True)
    y = np.arange(len(rows))[::-1]
    for yi, (ka, kb, basis, lab, col) in zip(y, rows):
        r = a_.loc[ka]; a.errorbar(r.d_post_ctrl, yi, xerr=[[r.d_post_ctrl - r.lo], [r.hi - r.d_post_ctrl]], fmt="o", color=col, mec="white", ms=6, capsize=2, lw=1.2)
        d = b_[(b_.site == kb) & (b_.basis == basis)].set_index("xi")
        b.errorbar(d.loc["none", "delta"], yi + 0.15, xerr=1.96 * d.loc["none", "se"], fmt="o", color=col, mec="white", ms=6, capsize=2, lw=1.2)
        b.errorbar(d.loc["tybee", "delta"], yi - 0.15, xerr=1.96 * d.loc["tybee", "se"], fmt="s", color=col, mfc="white", mec=col, mew=1.4, ms=6, capsize=2, lw=1.2)
    for ax in (a, b): ax.axvline(0, color=INK, lw=0.7); ax.set_ylim(-0.7, len(rows) - 0.3)
    a.set_yticks(y); a.set_yticklabels([r[3] for r in rows]); a.set_xlabel(r"$\Delta\bar e$, post26 $-$ ctrl25, $\mu$g m$^{-3}$"); a.set_title("(a) window mean over Tybee")
    b.set_xlabel(r"$\delta_s$, $\mu$g m$^{-3}$"); b.set_title("(b) port-sector hours")
    figlegend(fig, [Line2D([], [], marker="o", color=INK, ls="none", ms=6), Line2D([], [], marker="s", color=INK, mfc="white", ls="none", ms=6, mew=1.4), Line2D([], [], color=INK, lw=1.2)],
              [r"$\xi=0$", r"$\xi=a_{\mathrm{ty}}$", "95%: day bootstrap (a), CR1 (b)"], 3)
    return save(fig, "fig_femrecon", out)

# ---------------- Fig 12 (v0.5: quarter-audit marks from met/hh_westside_year_flags_v1.csv)
def fig_westside(met="met", out="."):
    """Annual means at the west-side regulatory sites. v0.5: years the quarter audit marks are drawn differently -- a hard flag (two quarters
    or fewer, a method splice, a year in progress, or a quarter-balanced mean more than 0.5 from the plain mean) is a hollow marker; a soft flag
    (one quarter under 75% of an assumed 1-in-3 or daily schedule) is a half-tone marker; unflagged years are solid. Flags come from
    met/hh_westside_year_flags_v1.csv (hh_aggregation_audit.py --part B on the 1999-2026 daily pull); if the file is absent every year is solid
    and the legend says so. v0.3.2 layout kept: wide left margin, legend on its own rows, closure labels in white boxes."""
    w = pd.read_csv(f"{met}/aqs_westside_annual_1999_2026_v1.csv"); cols = [c for c in w.columns if c != "y"]
    fp = f"{met}/hh_westside_year_flags_v1.csv"; F = pd.read_csv(fp) if os.path.exists(fp) else None
    style = {"0017": ("o", RUST, "0017 Market St (FRM)"), "0091": ("s", SAGE, "0091 Mercer (FRM)"), "T640": ("^", IND, "1002 L&A T640 (24 h)"), "1002_LA_FRM": ("D", ORCH, "1002 L&A FRM")}
    fig, ax = plt.subplots(figsize=(7.0, 3.2), gridspec_kw=dict(left=0.11, right=0.985, top=0.89, bottom=0.41)); hs = []
    for c in cols:
        key = next((k for k in style if k in c), None)
        if key is None: continue
        mk, col, lab = style[key]; d = w[["y", c]].dropna(); ax.plot(d.y, d[c], color=col, lw=1.2, zorder=2)
        tier = pd.Series("none", index=d.y.values)
        if F is not None:
            f = F[F.series == c].set_index("year").tier; tier.loc[tier.index.isin(f.index)] = f.reindex(tier.index[tier.index.isin(f.index)]).values
        for t, kw in (("none", dict(mfc=col, mec=col, alpha=1.0)), ("soft", dict(mfc=col, mec=col, alpha=0.45)), ("hard", dict(mfc="white", mec=col, mew=1.3, alpha=1.0))):
            m = tier == t
            if m.any(): ax.plot(d.y[m.values], d[c][m.values], marker=mk, ls="none", ms=4.2 if t == "hard" else 3.6, zorder=3, **kw)
        hs.append(Line2D([], [], marker=mk, color=col, lw=1.2, label=lab))
    ymax = float(np.nanmax(w[cols].values)); ax.set_ylim(4, ymax * 1.08)
    for x, lab in [(2012.5, "0017 closed"), (2019.5, "0091 closed"), (2026.54, r"$\tau$")]:
        ax.axvline(x, color=INK, lw=0.7, ls="--"); ax.text(x + 0.15, ymax * 1.04, lab, fontsize=FS, color=INK, va="top", bbox=dict(fc="white", ec="none", pad=1.0))
    ax.set_xlim(1998.5, 2027.3); ax.set_xlabel("year"); ax.set_ylabel(r"annual mean PM$_{2.5}$, $\mu$g m$^{-3}$"); ax.set_title("west-side regulatory record: three sites to one")
    hs2 = [Line2D([], [], marker="o", color=INK, ls="none", ms=3.6, label="four quarters, schedule met"), Line2D([], [], marker="o", color=INK, ls="none", ms=3.6, alpha=0.45, label="a quarter under 75% of schedule"),
           Line2D([], [], marker="o", mfc="white", mec=INK, mew=1.3, ls="none", ms=4.2, label="hard flag: few quarters, splice, in progress, shift > 0.5" if F is not None else "no flag file found")]
    fig.legend(hs, [h.get_label() for h in hs], loc="lower center", bbox_to_anchor=(0.5, 0.10), ncol=4, handlelength=2.0, columnspacing=1.4)
    fig.legend(hs2, [h.get_label() for h in hs2], loc="lower center", bbox_to_anchor=(0.5, 0.01), ncol=3, handlelength=1.6, columnspacing=0.9, fontsize=hh_style.MIN_PT)
    return save(fig, "fig_westside_frm", out)

# ---------------- Fig 16: two-site SO2 change point (v0.4)
def fig_so2cp(met="met", out="."):
    """(a) monthly p99 of hourly SO2 at 1002 (indigo: the receptor of record, 1.6 km from the mill) and 0021 (grey: the comparator,
    7.9 km), log scale, the 8-K shutdown window 2025-08-20..09-30 as a rust wash, each site's modal break as a dashed line in its colour;
    (b) single-break posterior over the first month of the new regime, p99 statistic, both sites; the open rust marker is the share>=MDL
    mode at 1002 (2025-03), which dates the February re-zero and not the source. Colour carries hierarchy (Bertin's value variable):
    the measured series is dark, the foil it is read against is light; the pair is not two states of one variable, so no hue opposition.
    Reads met/so2_monthly_0021_1002_v1.csv and met/so2_cp_two_sites_v1.csv."""
    m = pd.read_csv(f"{met}/so2_monthly_0021_1002_v1.csv"); cp = pd.read_csv(f"{met}/so2_cp_two_sites_v1.csv")
    m["t"] = pd.to_datetime(m.ym + "-15"); cp["t"] = pd.to_datetime(cp.first_month_new_regime + "-01")
    S = {"051-1002": (IND, "1002, record, 1.6 km", "o", 1.1), "051-0021": (GREY, "0021, comparator, 7.9 km", "s", 0.9)}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw=dict(width_ratios=[2.2, 1], wspace=0.26, left=0.075, right=0.985, top=0.87, bottom=0.36))
    w0, w1 = pd.Timestamp("2025-08-20"), pd.Timestamp("2025-09-30")
    a.axvspan(w0, w1, color=RUST, alpha=0.18, lw=0, zorder=1)
    for site, (col, lab, mk, lw) in S.items():
        g = m[m.site == site].sort_values("t"); a.plot(g.t, g.p99.clip(lower=0.3), color=col, lw=lw, marker=mk, ms=2.2, zorder=3 if col == IND else 2)
        q = cp[(cp.site == site) & (cp.stat == "p99")]; mode = q.loc[q.posterior.idxmax(), "t"]
        a.axvline(mode, color=col, lw=0.9, ls="--", zorder=2)
        b.bar(q.t, q.posterior, width=24, color=col, zorder=3 if col == IND else 2)
    a.set_yscale("log"); a.set_ylim(0.3, 80); a.set_yticks([0.3, 1, 2, 5, 10, 20, 50]); a.set_yticklabels(["0.3", "1", "2", "5", "10", "20", "50"])
    a.axhline(2.0, color=INK, lw=0.6, ls=":", zorder=1); a.text(pd.Timestamp("2017-02-01"), 2.25, "MDL 2 ppb", fontsize=FS, color=INK, va="bottom")
    a.text(w0 - pd.Timedelta(days=20), 60, "8-K window", fontsize=FS, color=RUST, ha="right", va="top")
    a.set_xlim(pd.Timestamp("2017-01-01"), pd.Timestamp("2026-09-30")); a.set_ylabel("monthly p99 of hourly SO$_2$, ppb"); a.set_title("(a) monthly p99: the autumn peak recurs until 2025")
    sm = cp[(cp.site == "051-1002") & (cp.stat == "share_ge_mdl")]; sm_mode = sm.loc[sm.posterior.idxmax(), "t"]
    b.plot([sm_mode], [1.0], marker="o", mfc="white", mec=RUST, mew=1.4, ms=6, ls="none", zorder=4)
    b.set_xlim(pd.Timestamp("2025-01-01"), pd.Timestamp("2026-02-01")); b.set_ylim(0, 1.08); b.set_ylabel("posterior, first month of new regime")
    b.set_title("(b) break month")
    b.xaxis.set_major_locator(matplotlib.dates.MonthLocator(bymonth=[1, 7])); b.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y-%m"))
    b.xaxis.set_minor_locator(matplotlib.dates.MonthLocator()); b.tick_params(axis="x", which="minor", length=2)
    figlegend(fig, [Line2D([], [], color=IND, marker="o", ms=3, lw=1.1), Line2D([], [], color=GREY, marker="s", ms=3, lw=0.9), Patch(color=RUST, alpha=0.18),
                    Line2D([], [], color=INK, ls="--", lw=0.9), Line2D([], [], marker="o", mfc="white", mec=RUST, mew=1.4, ms=6, ls="none")],
              [S["051-1002"][1], S["051-0021"][1], "8-K shutdown 2025-08-20..09-30", "modal break, p99", r"share$\geq$MDL mode: the re-zero"], 3)
    return save(fig, "fig_so2cp", out)

def selftest(out="."):
    rng = np.random.default_rng(8905); ok = []
    days = pd.bdate_range("2026-01-05", "2026-10-01"); al = 0.68 + 0.22 / (1 + np.exp(-(np.arange(len(days)) - 135) / 10)) + rng.normal(0, 0.01, len(days))
    ok.append(fig_mdm(pd.DataFrame(dict(date=days, alpha=al, sd=0.22 - 0.0003 * np.arange(len(days)), lbf=rng.normal(0.03, 0.25, len(days)) + 0.05 * (days > TAU), e=rng.normal(0, 1, len(days)))), out=out))
    q = pd.DataFrame([dict(U_class=c, day=d, p10=p10, p50=p50, p90=p90) for c, p10, p50, p90, d in
                      [("0.5-1.5", 9, 25, 55, True), ("1.5-3", 7, 16, 35, True), ("3-5", 6, 11, 22, True), (">5", 5, 8, 15, True),
                       ("0.5-1.5", 4, 12, 40, False), ("1.5-3", 3.5, 8, 22, False), ("3-5", 3, 6, 14, False), (">5", 3, 5, 10, False)]])
    hours = pd.date_range("2025-01-01", periods=3000, freq="h", tz="UTC"); day = pd.Series(hours).dt.tz_convert("America/New_York").dt.hour.between(8, 17).values
    hh = pd.DataFrame(dict(hour=hours, n_valid=60, ws_scalar=rng.uniform(1, 20, 3000), ws_vector=rng.uniform(1, 20, 3000)))
    hh["sigma_theta"] = np.exp(np.log(30) - 0.5 * np.log(hh.ws_vector * 0.5144) + 0.5 * day + rng.normal(0, 0.4, 3000))
    tmp = os.path.join(out, "_selftest_met"); os.makedirs(tmp, exist_ok=True); q.to_csv(f"{tmp}/ksav_sigma_theta_v1.csv", index=False)
    ok.append(fig_sigma(met=tmp, out=out, hourly=hh))
    assert all(ok), ok; print("selftest ok", len(ok), "figures")

if __name__ == "__main__":
    args = sys.argv[1:]; tada = "tada_raw/drakewell"
    if "--tada" in args: tada = args[args.index("--tada") + 1]; args = [a for a in args if a not in ("--tada", tada)]
    what = args[0] if args else "all"
    if what == "--selftest": selftest(); sys.exit(0)
    ok = True
    if what in ("gaq", "all"): ok &= fig_gaq()
    if what in ("mdm", "all"): ok &= fig_mdm(tada=tada)
    if what in ("sigma", "all"): ok &= fig_sigma()
    if what in ("met", "all"): ok &= fig_met()
    if what in ("femrecon", "all"): ok &= fig_femrecon()
    if what in ("westside", "all"): ok &= fig_westside()
    if what in ("so2cp", "all"): ok &= fig_so2cp()
    sys.exit(0 if ok else 1)
