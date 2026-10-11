"""hh_figures_v2.py v0.1.2 -- CEAR CS 8903, 2026-10-11 (chat v1.0.15). Three figures from met/ tables, palette of the TeX (v7.12-24 Denim).
fig_placebo_grid : delta_s by fictitious opening date, gamma = cm and ym, per receptor; the true date 2026-07-15 as a filled marker.
                   Inputs met/hh_placebo_grid_v1.csv, met/hh_model_ym_v1.csv (xi = tybee rows).
fig_port_trend   : (a) L&A monthly port-sector excess 2017-11..2026-08 with the 12-month centred mean and the Dec-Feb months marked;
                   (b) the same months folded on calendar month, every year grey and 2026 in rust, which is the envelope test of CHECKPOINT v15;
                   (c) SO2 at 1002 by month: p99 (left axis) and share of hours >= MDL (right axis).
                   Inputs met/port_sector_trend_monthly_v1.csv (site == L&A), met/so2_monthly_v1.csv.
fig_source_split : (a) monthly GCT- and OT-sector excess per receptor from met/hh_source_sector_monthly_v1.csv; (b) the 'lay' placebo grid for
                   both sectors from met/hh_source_split_grid_v1.csv with the true 2025-09-11 estimate from met/hh_source_split_v1.csv.
v0.1.1: fig_port_trend titles shortened, legends boxed, wider panel gap. v0.1.2: every panel title and the placebo-grid suptitle in notation
(a_wedge - a_rest; d(tau'), tau' < 2026-07-15; q_0.99; Pr(SO2 >= MDL)); the word 'fictitious' no longer appears in a figure.
Each figure is written as PDF and PNG (180 dpi) in the working directory, which is where hh_preliminary_analysis.tex's \figfile looks.
Usage: python hh_figures_v2.py [placebo|trend|split|all]   |   python hh_figures_v2.py selftest   (renders all three from synthetic tables in a temp dir)
Reading rule for the captions (written in the TeX, not here): a grid that excludes zero at many fictitious dates is evidence against the design;
a 2026 month inside the grey band of (b) is not a change; sector-excess series are descriptive and carry no interval.
"""
import os, sys, tempfile, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
NAVY, RUST, SAGE, ORCHID, TEAL, INK = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#0A6458", "#14141A"
PARCH, PALE, PALECRIM, PALESAT = "#DDE3F2", "#DCE9D3", "#F3DED6", "#EFD6EA"
SITE_LAB = {"ogeecheeton": "Ogeecheeton", "woodville": "Woodville", "hudson": "Hudson Hill", "la": "L&A T640"}
SITE_COL = {"ogeecheeton": NAVY, "woodville": SAGE, "hudson": ORCHID, "la": RUST}
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.titlesize": 8,
                     "axes.titleweight": "bold", "legend.fontsize": 7, "legend.frameon": False, "pdf.fonttype": 42})
def save(fig, name, outdir="."):
    for ext in ("pdf", "png"): fig.savefig(os.path.join(outdir, f"{name}.{ext}"), dpi=180, bbox_inches="tight")
    plt.close(fig); print("wrote", name)
def fig_placebo_grid(met="met", outdir="."):
    g = pd.read_csv(f"{met}/hh_placebo_grid_v1.csv"); tr = pd.read_csv(f"{met}/hh_model_ym_v1.csv"); tr = tr[tr.xi == "tybee"]
    g["tau"] = pd.to_datetime(g.tau); sites = [s for s in SITE_LAB if s in set(g.site)]
    fig, axes = plt.subplots(1, len(sites), figsize=(7.0, 2.3), sharey=True)
    for ax, s in zip(np.atleast_1d(axes), sites):
        for gm, ls, mk in (("cm", "-", "o"), ("ym", "--", "s")):
            d = g[(g.site == s) & (g.gamma == gm)].sort_values("tau")
            if not len(d): continue
            ax.fill_between(d.tau, d.lo, d.hi, color=SITE_COL[s], alpha=0.10 if gm == "cm" else 0.18, linewidth=0)
            ax.plot(d.tau, d.delta, ls, color=SITE_COL[s], marker=mk, ms=2.5, lw=1, label=f"$\\gamma^{{\\mathrm{{{gm}}}}}$, $\\tau^{{\\prime}}$ grid")
            t = tr[(tr.site == s) & (tr.gamma == gm)]
            if len(t): ax.errorbar(pd.Timestamp("2026-07-15"), t.delta.iloc[0], yerr=1.96 * t.se.iloc[0], fmt=mk, color=INK, mfc=SITE_COL[s] if gm == "cm" else "white", ms=4.5, capsize=2, lw=1, zorder=5)
        ax.axhline(0, color=INK, lw=0.5); ax.axvline(pd.Timestamp("2026-07-15"), color=RUST, lw=0.6, ls=":"); ax.set_title(SITE_LAB[s])
        ax.tick_params(axis="x", rotation=90, labelsize=6); ax.set_xticks(pd.date_range("2024-09-01", "2026-07-01", freq="6MS"))
        ax.set_xticklabels([t.strftime("%Y-%m") for t in pd.date_range("2024-09-01", "2026-07-01", freq="6MS")])
    np.atleast_1d(axes)[0].set_ylabel("$\\hat\\delta_s(\\tau')$, $\\mu$g m$^{-3}$"); np.atleast_1d(axes)[0].legend(loc="lower left")
    fig.suptitle("$\\hat\\delta_s(\\tau^{\\prime})$ for first-of-month $\\tau^{\\prime}$ on $t<\\tau$; markers at right: $\\tau$ = 2026-07-15", fontsize=8, color=NAVY, y=1.04)
    save(fig, "fig_placebo_grid", outdir)
def fig_port_trend(met="met", outdir="."):
    p = pd.read_csv(f"{met}/port_sector_trend_monthly_v1.csv"); p = p[p.site.str.replace("\\\\", "", regex=False).str.contains("L&A|LA|L\\&A", regex=True)].copy()
    p["m"] = pd.to_datetime(p.month); so2 = pd.read_csv(f"{met}/so2_monthly_v1.csv"); so2["m"] = pd.to_datetime(so2.month); so2 = so2[so2.n_h >= 100]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.5), gridspec_kw={"width_ratios": [2.2, 1.3, 1.6], "wspace": 0.42})
    a = axes[0]; a.axhline(0, color=INK, lw=0.5)
    cool = p.m.dt.month.isin([12, 1, 2])
    a.bar(p.m[~cool], p.excess[~cool], width=20, color=NAVY, alpha=0.55, label="monthly excess"); a.bar(p.m[cool], p.excess[cool], width=20, color=TEAL, alpha=0.8, label="Dec--Feb")
    a.plot(p.m, p.excess_12m, color=RUST, lw=1.4, label="12-month centred mean"); a.axvline(pd.Timestamp("2025-09-11"), color=ORCHID, lw=0.7, ls="--"); a.axvline(pd.Timestamp("2026-07-15"), color=RUST, lw=0.7, ls=":")
    a.set_title("(a) L\\&A: $\\bar y_{\\mathrm{port}}-\\bar y_{\\mathrm{other}}$ by month"); a.set_ylabel("$\\mu$g m$^{-3}$"); a.legend(loc="upper left", fontsize=6, frameon=True, framealpha=0.85, edgecolor="none")
    b = axes[1]; p["yr"] = p.m.dt.year; p["mon"] = p.m.dt.month
    for yr, d in p.groupby("yr"):
        d = d.sort_values("mon"); b.plot(d.mon, d.excess, color="#B8BCC8" if yr < 2026 else RUST, lw=0.8 if yr < 2026 else 1.8, marker="o" if yr == 2026 else None, ms=3, zorder=3 if yr == 2026 else 1, label="2026" if yr == 2026 else ("2017--2025" if yr == 2017 else None))
    b.axhline(0, color=INK, lw=0.5); b.set_xticks(range(1, 13)); b.set_xticklabels(list("JFMAMJJASOND"), fontsize=6); b.set_title("(b) by calendar month"); b.legend(loc="lower left", fontsize=6, frameon=True, framealpha=0.85, edgecolor="none")
    c = axes[2]; c.plot(so2.m, so2.p99, color=RUST, lw=1.2, label="p99, ppb"); c.set_ylabel("$q_{0.99}$, ppb", color=RUST, labelpad=1); c2 = c.twinx()
    c2.plot(so2.m, so2.share_ge_mdl, color=NAVY, lw=1.0, ls="--", label="share of hours $\\geq$ MDL"); c2.set_ylabel("$\\Pr(\\mathrm{SO}_2\\geq\\mathrm{MDL})$", color=NAVY, labelpad=2); c2.set_ylim(0, 1)
    c.axvline(pd.Timestamp("2025-09-11"), color=ORCHID, lw=0.7, ls="--"); c.axvline(pd.Timestamp("2026-07-15"), color=RUST, lw=0.7, ls=":"); c.set_title("(c) SO$_2$, AQS 1002")
    for ax in (a, c): ax.tick_params(axis="x", rotation=90, labelsize=6)
    save(fig, "fig_port_trend", outdir)
def fig_source_split(met="met", outdir="."):
    pan = pd.read_csv(f"{met}/hh_source_sector_monthly_v1.csv"); pan["m"] = pd.to_datetime(pan.ym)
    grid = pd.read_csv(f"{met}/hh_source_split_grid_v1.csv"); grid["t"] = pd.to_datetime(grid.tau_fake); tru = pd.read_csv(f"{met}/hh_source_split_v1.csv"); tru = tru[tru.spec == "lay"]
    sites = [s for s in ("ogeecheeton", "woodville", "la") if s in set(pan.site)]
    fig, axes = plt.subplots(2, len(sites), figsize=(7.2, 4.0), sharex="row")
    axes = np.atleast_2d(axes)
    for j, s in enumerate(sites):
        d = pan[pan.site == s].sort_values("m"); a = axes[0, j]
        a.axhline(0, color=INK, lw=0.5); a.plot(d.m, d.gct_excess, color=NAVY, lw=1.1, marker="o", ms=2, label="Garden City wedge"); a.plot(d.m, d.ot_excess, color=ORCHID, lw=1.1, marker="s", ms=2, label="Ocean Terminal wedge")
        a.axvline(pd.Timestamp("2025-09-11"), color=ORCHID, lw=0.7, ls="--"); a.axvline(pd.Timestamp("2026-07-15"), color=RUST, lw=0.7, ls=":"); a.set_title(f"{SITE_LAB[s]}: $\\bar a_{{\\mathrm{{wedge}}}}-\\bar a_{{\\mathrm{{rest}}}}$")
        g = grid[grid.site == s].sort_values("t"); b = axes[1, j]; b.axhline(0, color=INK, lw=0.5)
        for col, c, lab in (("gctXpost1", NAVY, "GCT$\\times$post($\\tau'$)"), ("otXpost1", ORCHID, "OT$\\times$post($\\tau'$)")):
            b.fill_between(g.t, g[col + "_lo"], g[col + "_hi"], color=c, alpha=0.12, lw=0); b.plot(g.t, g[col], color=c, lw=1, marker="o", ms=2, label=lab)
        t = tru[tru.site == s]
        if len(t):
            for col, c in (("gctXpost1", NAVY), ("otXpost1", ORCHID)):
                b.errorbar(pd.Timestamp("2025-09-11"), t[col].iloc[0], yerr=1.96 * t[col + "_se"].iloc[0], fmt="D", color=INK, mfc=c, ms=4.5, capsize=2, lw=1, zorder=5)
        b.axvline(pd.Timestamp("2025-09-11"), color=ORCHID, lw=0.7, ls="--"); b.set_title("$\\hat d(\\tau^{\\prime})$, $\\tau^{\\prime}<$ 2026-07-15")
        for ax in (a, b): ax.tick_params(axis="x", rotation=90, labelsize=6)
    axes[0, 0].set_ylabel("anomaly, $\\mu$g m$^{-3}$"); axes[1, 0].set_ylabel("$\\hat d(\\tau')$, $\\mu$g m$^{-3}$"); axes[0, 0].legend(loc="lower left"); axes[1, 0].legend(loc="lower left")
    fig.tight_layout(); save(fig, "fig_source_split", outdir)
def selftest():
    r = np.random.default_rng(3); td = tempfile.mkdtemp(); met = os.path.join(td, "met"); os.makedirs(met)
    taus = pd.date_range("2024-08-01", "2026-04-01", freq="MS"); rows = []
    for s in ("ogeecheeton", "woodville", "hudson", "la"):
        for gm in ("cm", "ym"):
            for t in taus:
                d = r.normal(-0.3 if s == "la" else 0, 0.3); se = 0.3; rows.append(dict(site=s, xi="tybee", gamma=gm, tau=str(t.date()), delta=d, se=se, lo=d - 1.96 * se, hi=d + 1.96 * se, kind="placebo_pre_only"))
    pd.DataFrame(rows).to_csv(f"{met}/hh_placebo_grid_v1.csv", index=False)
    pd.DataFrame([dict(site=s, xi="tybee", gamma=gm, tau="2026-07-15", delta=-0.5, se=0.27) for s in ("ogeecheeton", "woodville", "hudson", "la") for gm in ("cm", "ym")]).to_csv(f"{met}/hh_model_ym_v1.csv", index=False)
    ms = pd.date_range("2017-11-01", "2026-08-01", freq="MS"); ex = r.normal(0, 1.2, len(ms)) - 1.0 * np.isin(ms.month, [12, 1, 2])
    pd.DataFrame(dict(site="L&A", month=ms.strftime("%Y-%m"), excess=ex, excess_12m=pd.Series(ex).rolling(12, center=True).mean())).to_csv(f"{met}/port_sector_trend_monthly_v1.csv", index=False)
    sm = pd.date_range("2024-01-01", "2026-08-01", freq="MS"); pd.DataFrame(dict(month=sm.strftime("%Y-%m"), n_h=700, p99=np.where(sm < "2025-10-01", 15, 2.5), share_ge_mdl=np.where(sm < "2025-10-01", 0.17, 0.02), mdl_ppb=2.0)).to_csv(f"{met}/so2_monthly_v1.csv", index=False)
    ym = pd.date_range("2024-06-01", "2026-09-01", freq="MS")
    pd.DataFrame([dict(site=s, ym=m.strftime("%Y-%m"), gct_excess=r.normal(0, 1.5), ot_excess=r.normal(-1, 1.5)) for s in ("ogeecheeton", "woodville", "hudson", "la") for m in ym]).to_csv(f"{met}/hh_source_sector_monthly_v1.csv", index=False)
    gr = []
    for s in ("ogeecheeton", "woodville", "hudson", "la"):
        for t in pd.date_range("2024-09-01", "2026-04-01", freq="MS"):
            row = dict(site=s, tau_fake=str(t.date()))
            for col in ("gctXpost1", "otXpost1"): v = r.normal(0, 0.3); row.update({col: v, col + "_se": 0.3, col + "_lo": v - 0.6, col + "_hi": v + 0.6})
            gr.append(row)
    pd.DataFrame(gr).to_csv(f"{met}/hh_source_split_grid_v1.csv", index=False)
    pd.DataFrame([dict(site=s, spec="lay", gctXpost1=-0.4, gctXpost1_se=0.25, otXpost1=0.1, otXpost1_se=0.27) for s in ("ogeecheeton", "woodville", "hudson", "la")]).to_csv(f"{met}/hh_source_split_v1.csv", index=False)
    fig_placebo_grid(met, td); fig_port_trend(met, td); fig_source_split(met, td)
    sizes = {f: os.path.getsize(os.path.join(td, f)) for f in os.listdir(td) if f.startswith("fig_")}; assert len(sizes) == 6 and min(sizes.values()) > 5000, sizes
    print("selftest ok", {k: v for k, v in sorted(sizes.items())})
if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "selftest": selftest()
    else:
        if what in ("placebo", "all"): fig_placebo_grid()
        if what in ("trend", "all"): fig_port_trend()
        if what in ("split", "all"): fig_source_split()
