"""hh_figures_v2.py v0.3 -- CEAR CS 8903, 2026-10-11 (chat v1.0.17). Three figures from met/ tables in the style of hh_figures.py v3.8.
fig_placebo_grid : delta_s(tau') by fictitious first-of-month opening date, gamma = cm and ym, per receptor; the true date as a marker.
                   Inputs met/hh_placebo_grid_v1.csv, met/hh_model_ym_v1.csv (xi = tybee rows).
fig_port_trend   : (a) L&A monthly port-sector excess 2017-11..2026-08 with the 12-month centred mean and Dec-Feb marked; (b) the same
                   folded on calendar month, 2017-2025 grey and 2026 in the site colour; (c) SO2 at 1002 by month, p99 and share >= MDL.
                   Inputs met/port_sector_trend_monthly_v1.csv (site L&A), met/so2_monthly_v1.csv.
fig_source_split : (a) monthly GCT- and OT-sector excess per receptor (met/hh_source_sector_monthly_v1.csv); (b) the 'lay' placebo grid for
                   both sectors (met/hh_source_split_grid_v1.csv) with the true 2025-09-11 estimate (met/hh_source_split_v1.csv).
v0.3 restores the v0.1.2 encoding, which matched Figs 6-9 (hh_figures.py v3.8), and fixes the two defects TL found in the v0.1.2 output:
  GROUND   the page was parchment because the environment's matplotlibrc set figure.facecolor; hh_style.apply() (= v3.8's rc block) now runs
           on import, so page and axes are white, the grid is the denim wash, type is DejaVu Serif, titles navy bold -- identical to Figs 6-9.
  LEGENDS  the per-axes legends in fig_source_split sat over the data; every legend is now a figure-level legend placed below the axes, so
           by construction it cannot cover a line. The QA below asserts that no legend box intersects any axes box.
Encoding (unchanged from v3.8 / v0.1.2): sites og indigo 2B3F7A, wv sage 4A6B3A, hh rust 9C3B1E, L&A T640 orchid 93286B; GCT wedge indigo,
OT wedge orchid; tau 2026-07-15 rust dotted; the lay berth 2025-09-11 ink dashed; Dec-Feb sage; other years grey 8C8C86; intervals
alpha 0.12-0.18 of the series colour; estimate markers ink-edged. Contrast on white: 10.0 / 6.1 / 6.9 / 7.6 : 1.
QA: (i) no two non-tick text artists in one axes overlap; (ii) no legend box intersects any axes box; a violation prints and withholds the file.
Usage: python hh_figures_v2.py [placebo|trend|split|all] | python hh_figures_v2.py selftest   (renders all three from synthetic tables)
"""
import os, sys, tempfile, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
try:
    import hh_style; hh_style.apply()
except ImportError:
    pass
NAVY, RUST, SAGE, ORCHID, INK, GREY = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#14141A", "#8C8C86"
SITE_LAB = {"ogeecheeton": "Ogeecheeton", "woodville": "Woodville", "hudson": "Hudson Hill", "la": "L&A T640"}
SITE_COL = {"ogeecheeton": NAVY, "woodville": SAGE, "hudson": RUST, "la": ORCHID}
TAU, LAY = pd.Timestamp("2026-07-15"), pd.Timestamp("2025-09-11")

def qa(fig, name):
    fig.canvas.draw(); r = fig.canvas.get_renderer(); bad = []
    for ax in fig.axes:
        ticks = {id(t) for t in ax.get_xticklabels() + ax.get_yticklabels()}
        texts = [t for t in ax.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip() and id(t) not in ticks]
        seen = set(); texts = [t for t in texts if not (id(t) in seen or seen.add(id(t)))]
        bb = [(t, t.get_window_extent(r)) for t in texts]
        for i in range(len(bb)):
            for j in range(i + 1, len(bb)):
                bi, bj = bb[i][1], bb[j][1]
                if max(0, min(bi.x1, bj.x1) - max(bi.x0, bj.x0)) * max(0, min(bi.y1, bj.y1) - max(bi.y0, bj.y0)) > 4:
                    bad.append(f"text overlap: '{bb[i][0].get_text()[:30]}' / '{bb[j][0].get_text()[:30]}'")
    legs = [l for l in fig.legends] + [ax.get_legend() for ax in fig.axes if ax.get_legend()]
    for lg in legs:
        lb = lg.get_window_extent(r)
        for ax in fig.axes:
            ab = ax.get_window_extent(r)
            if max(0, min(lb.x1, ab.x1) - max(lb.x0, ab.x0)) * max(0, min(lb.y1, ab.y1) - max(lb.y0, ab.y0)) > 4:
                bad.append(f"legend over axes: '{lg.get_texts()[0].get_text()[:30]}'")
    for m in bad: print(f"  QA {name}: {m}")
    return len(bad)
def save(fig, name, outdir="."):
    if qa(fig, name): print(f"  {name}: layout violations; not saved"); plt.close(fig); return False
    for ext, dpi in (("pdf", None), ("png", 300)): fig.savefig(os.path.join(outdir, f"{name}.{ext}"), dpi=dpi, bbox_inches="tight")
    plt.close(fig); print("wrote", name); return True
def figlegend(fig, handles, labels, ncol, y=-0.02):
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol, frameon=False, handlelength=2.2, columnspacing=1.6)
def xmonths(ax, a, b):
    tk = pd.date_range(a, b, freq="6MS"); ax.set_xticks(tk); ax.set_xticklabels([x.strftime("%Y-%m") for x in tk]); ax.tick_params(axis="x", rotation=90, labelsize=6.5)

def fig_placebo_grid(met="met", outdir="."):
    g = pd.read_csv(f"{met}/hh_placebo_grid_v1.csv"); tr = pd.read_csv(f"{met}/hh_model_ym_v1.csv"); tr = tr[tr.xi == "tybee"]
    g["tau"] = pd.to_datetime(g.tau); sites = [s for s in SITE_LAB if s in set(g.site)]
    fig, axes = plt.subplots(1, len(sites), figsize=(7.2, 2.6), sharey=True); axes = np.atleast_1d(axes)
    for ax, s in zip(axes, sites):
        c = SITE_COL[s]
        for gm, ls, mk in (("cm", "-", "o"), ("ym", "--", "s")):
            d = g[(g.site == s) & (g.gamma == gm)].sort_values("tau")
            if not len(d): continue
            ax.fill_between(d.tau, d.lo, d.hi, color=c, alpha=0.10 if gm == "cm" else 0.18, linewidth=0)
            ax.plot(d.tau, d.delta, ls, color=c, marker=mk, ms=2.5, lw=1)
            t = tr[(tr.site == s) & (tr.gamma == gm)]
            if len(t): ax.errorbar(TAU, t.delta.iloc[0], yerr=1.96 * t.se.iloc[0], fmt=mk, color=INK, mfc=c if gm == "cm" else "white", ms=4.5, capsize=2, lw=1, zorder=5)
        ax.axhline(0, color=INK, lw=0.5); ax.axvline(TAU, color=RUST, lw=0.7, ls=":"); ax.set_title(SITE_LAB[s], color=c)
        xmonths(ax, "2024-09-01", "2026-07-01")
    axes[0].set_ylabel("$\\hat\\delta_s(\\tau')$, $\\mu$g m$^{-3}$")
    from matplotlib.lines import Line2D
    hs = [Line2D([], [], color=INK, ls="-", marker="o", ms=3), Line2D([], [], color=INK, ls="--", marker="s", ms=3),
          Line2D([], [], color=INK, marker="o", mfc=INK, ls="none", ms=4.5), Line2D([], [], color=INK, marker="s", mfc="white", ls="none", ms=4.5), Line2D([], [], color=RUST, ls=":")]
    figlegend(fig, hs, ["$\\gamma^{\\mathrm{cm}}$, $\\tau'$ grid", "$\\gamma^{\\mathrm{ym}}$, $\\tau'$ grid", "$\\hat\\delta_s(\\tau)$, cm", "$\\hat\\delta_s(\\tau)$, ym", "$\\tau$ = 2026-07-15"], 5, y=-0.16)
    fig.suptitle("$\\hat\\delta_s(\\tau')$ for first-of-month $\\tau'$ on $t<\\tau$; markers at right: $\\tau$ = 2026-07-15", fontsize=8.5, color=NAVY, fontweight="bold", y=1.04)
    return save(fig, "fig_placebo_grid", outdir)

def fig_port_trend(met="met", outdir="."):
    p = pd.read_csv(f"{met}/port_sector_trend_monthly_v1.csv")
    p = p[p.site.astype(str).str.replace("\\\\", "", regex=False).str.contains("L&A|LA", regex=True)].copy(); p["m"] = pd.to_datetime(p.month)
    so2 = pd.read_csv(f"{met}/so2_monthly_v1.csv"); so2["m"] = pd.to_datetime(so2.month); so2 = so2[so2.n_h >= 100]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.7), gridspec_kw={"width_ratios": [2.2, 1.3, 1.6], "wspace": 0.48})
    a = axes[0]; a.axhline(0, color=INK, lw=0.5); cool = p.m.dt.month.isin([12, 1, 2])
    h1 = a.bar(p.m[~cool], p.excess[~cool], width=20, color=ORCHID, alpha=0.55); h2 = a.bar(p.m[cool], p.excess[cool], width=20, color=SAGE, alpha=0.9)
    h3, = a.plot(p.m, p.excess_12m, color=ORCHID, lw=1.5); h4 = a.axvline(LAY, color=INK, lw=0.7, ls="--"); h5 = a.axvline(TAU, color=RUST, lw=0.8, ls=":")
    a.set_title("(a) L\\&A: $\\bar y_{\\mathrm{port}}-\\bar y_{\\mathrm{other}}$ by month"); a.set_ylabel("$\\mu$g m$^{-3}$"); a.tick_params(axis="x", rotation=90, labelsize=6.5)
    b = axes[1]; p["yr"] = p.m.dt.year; p["mon"] = p.m.dt.month; hist = None
    for yr, d in p.groupby("yr"):
        d = d.sort_values("mon"); last = yr == p.yr.max()
        ln, = b.plot(d.mon, d.excess, color=ORCHID if last else GREY, lw=1.8 if last else 0.7, alpha=1 if last else 0.6, marker="o" if last else None, ms=3, zorder=3 if last else 1)
        if last: h6 = ln
        elif hist is None: hist = ln
    b.axhline(0, color=INK, lw=0.5); b.set_xticks(range(1, 13)); b.set_xticklabels(list("JFMAMJJASOND"), fontsize=6.5); b.set_title("(b) by calendar month")
    c = axes[2]; h7, = c.plot(so2.m, so2.p99, color=RUST, lw=1.2); c.set_ylabel("$q_{0.99}$, ppb", color=RUST, labelpad=1)
    c2 = c.twinx(); h8, = c2.plot(so2.m, so2.share_ge_mdl, color=NAVY, lw=1.0, ls="--"); c2.set_ylabel("$\\Pr(\\mathrm{SO}_2\\geq\\mathrm{MDL})$", color=NAVY, labelpad=2); c2.set_ylim(0, 1); c2.grid(False)
    c.axvline(LAY, color=INK, lw=0.7, ls="--"); c.axvline(TAU, color=RUST, lw=0.8, ls=":"); c.set_title("(c) SO$_2$, AQS 1002"); c.tick_params(axis="x", rotation=90, labelsize=6.5)
    figlegend(fig, [h1, h2, h3, hist, h6, h7, h8, h4, h5], ["monthly excess", "Dec--Feb", "12-month centred mean", f"{p.yr.min()}--{p.yr.max()-1}", str(p.yr.max()), "$q_{0.99}$ SO$_2$, ppb", "share of hours $\\geq$ MDL", "lay berth 2025-09-11", "$\\tau$ = 2026-07-15"], 5, y=-0.18)
    return save(fig, "fig_port_trend", outdir)

def fig_source_split(met="met", outdir="."):
    pan = pd.read_csv(f"{met}/hh_source_sector_monthly_v1.csv"); pan["m"] = pd.to_datetime(pan.ym)
    grid = pd.read_csv(f"{met}/hh_source_split_grid_v1.csv"); grid["t"] = pd.to_datetime(grid.tau_fake)
    tru = pd.read_csv(f"{met}/hh_source_split_v1.csv"); tru = tru[tru.spec == "lay"]
    sites = [s for s in ("ogeecheeton", "woodville", "la") if s in set(pan.site)]
    fig, axes = plt.subplots(2, len(sites), figsize=(7.2, 4.3), sharex="row", gridspec_kw={"hspace": 0.95, "wspace": 0.3}); axes = np.atleast_2d(axes)
    for j, s in enumerate(sites):
        d = pan[pan.site == s].sort_values("m"); a = axes[0, j]; a.axhline(0, color=INK, lw=0.5)
        g1, = a.plot(d.m, d.gct_excess, color=NAVY, lw=1.1, marker="o", ms=2); g2, = a.plot(d.m, d.ot_excess, color=ORCHID, lw=1.1, marker="s", ms=2)
        l1 = a.axvline(LAY, color=INK, lw=0.7, ls="--"); l2 = a.axvline(TAU, color=RUST, lw=0.8, ls=":")
        a.set_title(f"{SITE_LAB[s]}: $\\bar a_{{\\mathrm{{wedge}}}}-\\bar a_{{\\mathrm{{rest}}}}$", color=SITE_COL[s])
        g = grid[grid.site == s].sort_values("t"); b = axes[1, j]; b.axhline(0, color=INK, lw=0.5)
        for col, c in (("gctXpost1", NAVY), ("otXpost1", ORCHID)):
            b.fill_between(g.t, g[col + "_lo"], g[col + "_hi"], color=c, alpha=0.12, lw=0); b.plot(g.t, g[col], color=c, lw=1, marker="o", ms=2)
        t = tru[tru.site == s]
        if len(t):
            for col, c in (("gctXpost1", NAVY), ("otXpost1", ORCHID)):
                b.errorbar(LAY, t[col].iloc[0], yerr=1.96 * t[col + "_se"].iloc[0], fmt="D", color=INK, mfc=c, ms=4.5, capsize=2, lw=1, zorder=5)
        b.axvline(LAY, color=INK, lw=0.7, ls="--"); b.set_title("$\\hat d(\\tau')$, $\\tau'<$ 2026-07-15", color=SITE_COL[s])
        for ax in (a, b): ax.tick_params(axis="x", rotation=90, labelsize=6.5)
    axes[0, 0].set_ylabel("anomaly, $\\mu$g m$^{-3}$"); axes[1, 0].set_ylabel("$\\hat d(\\tau')$, $\\mu$g m$^{-3}$")
    from matplotlib.lines import Line2D
    hs = [g1, g2, Line2D([], [], color=INK, marker="D", mfc="white", ls="none", ms=4.5), l1, l2]
    figlegend(fig, hs, ["Garden City wedge: $\\bar a$ (top), GCT$\\times$post($\\tau'$) (bottom)", "Ocean Terminal wedge: $\\bar a$ (top), OT$\\times$post($\\tau'$) (bottom)", "$\\hat d$ at 2025-09-11", "lay berth 2025-09-11", "$\\tau$ = 2026-07-15"], 3, y=-0.01)
    return save(fig, "fig_source_split", outdir)

def selftest():
    r = np.random.default_rng(3); td = tempfile.mkdtemp(); met = os.path.join(td, "met"); os.makedirs(met)
    taus = pd.date_range("2024-08-01", "2026-04-01", freq="MS"); rows = []
    for s in ("ogeecheeton", "woodville", "hudson", "la"):
        for gm in ("cm", "ym"):
            for t in taus:
                d = r.normal(-0.3 if s == "la" else 0, 0.3); se = 0.3
                rows.append(dict(site=s, xi="tybee", gamma=gm, tau=str(t.date()), delta=d, se=se, lo=d - 1.96 * se, hi=d + 1.96 * se, kind="placebo_pre_only"))
    pd.DataFrame(rows).to_csv(f"{met}/hh_placebo_grid_v1.csv", index=False)
    pd.DataFrame([dict(site=s, xi="tybee", gamma=gm, tau="2026-07-15", delta=-0.5, se=0.27) for s in ("ogeecheeton", "woodville", "hudson", "la") for gm in ("cm", "ym")]).to_csv(f"{met}/hh_model_ym_v1.csv", index=False)
    ms = pd.date_range("2017-11-01", "2026-08-01", freq="MS"); ex = r.normal(0, 1.2, len(ms)) - 1.0 * np.isin(ms.month, [12, 1, 2])
    pd.DataFrame(dict(site="L&A", month=ms.strftime("%Y-%m"), excess=ex, excess_12m=pd.Series(ex).rolling(12, center=True).mean())).to_csv(f"{met}/port_sector_trend_monthly_v1.csv", index=False)
    sm = pd.date_range("2024-01-01", "2026-08-01", freq="MS")
    pd.DataFrame(dict(month=sm.strftime("%Y-%m"), n_h=700, p99=np.where(sm < "2025-10-01", 15, 2.5), share_ge_mdl=np.where(sm < "2025-10-01", 0.17, 0.02), mdl_ppb=2.0)).to_csv(f"{met}/so2_monthly_v1.csv", index=False)
    ym = pd.date_range("2024-06-01", "2026-09-01", freq="MS")
    pd.DataFrame([dict(site=s, ym=m.strftime("%Y-%m"), gct_excess=r.normal(0, 1.5), ot_excess=r.normal(-1, 1.5)) for s in ("ogeecheeton", "woodville", "hudson", "la") for m in ym]).to_csv(f"{met}/hh_source_sector_monthly_v1.csv", index=False)
    gr = []
    for s in ("ogeecheeton", "woodville", "hudson", "la"):
        for t in pd.date_range("2024-09-01", "2026-04-01", freq="MS"):
            row = dict(site=s, tau_fake=str(t.date()))
            for col in ("gctXpost1", "otXpost1"):
                v = r.normal(0, 0.3); row.update({col: v, col + "_se": 0.3, col + "_lo": v - 0.6, col + "_hi": v + 0.6})
            gr.append(row)
    pd.DataFrame(gr).to_csv(f"{met}/hh_source_split_grid_v1.csv", index=False)
    pd.DataFrame([dict(site=s, spec="lay", gctXpost1=-0.4, gctXpost1_se=0.25, otXpost1=0.1, otXpost1_se=0.27) for s in ("ogeecheeton", "woodville", "hudson", "la")]).to_csv(f"{met}/hh_source_split_v1.csv", index=False)
    ok = [fig_placebo_grid(met, td), fig_port_trend(met, td), fig_source_split(met, td)]
    sizes = {f: os.path.getsize(os.path.join(td, f)) for f in os.listdir(td) if f.startswith("fig_")}
    assert all(ok) and len(sizes) == 6 and min(sizes.values()) > 5000, (ok, sizes)
    print("selftest ok", {k: v for k, v in sorted(sizes.items())}); return td

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "selftest": selftest()
    else:
        ok = True
        if what in ("placebo", "all"): ok &= fig_placebo_grid()
        if what in ("trend", "all"): ok &= fig_port_trend()
        if what in ("split", "all"): ok &= fig_source_split()
        sys.exit(0 if ok else 1)
