"""hh_figures_v2.py v0.2 -- CEAR CS 8903, 2026-10-11 (chat v1.0.17). Three figures from met/ tables under one semantic colour rule.
fig_placebo_grid : delta_s(tau') by fictitious first-of-month opening date, gamma = cm and ym, per receptor; the true date as a marker.
                   Inputs met/hh_placebo_grid_v1.csv, met/hh_model_ym_v1.csv (xi = tybee rows).
fig_port_trend   : (a) L&A monthly port-sector excess 2017-11..2026-08 with the 12-month centred mean and Dec-Feb marked; (b) the same
                   folded on calendar month, 2017-2025 grey and 2026 in the measured-series colour; (c) SO2 at 1002 by month, p99 and
                   share >= MDL. Inputs met/port_sector_trend_monthly_v1.csv (site L&A), met/so2_monthly_v1.csv.
fig_source_split : (a) monthly GCT- and OT-sector excess per receptor (met/hh_source_sector_monthly_v1.csv); (b) the 'lay' placebo grid for
                   both sectors (met/hh_source_split_grid_v1.csv) with the true 2025-09-11 estimate (met/hh_source_split_v1.csv).
COLOUR RULE (v0.2; replaces the per-site hues of v0.1.x). Colour encodes semantic distance, not identity: objects of one kind share one
family and differ by step; objects of different kinds differ by hue. Families are built from the document's Denim anchors
(indigo 2B3F7A 10.0:1 on white, rust 9C3B1E 6.9:1, sage 4A6B3A 6.1:1, ink 14141A 18.3:1; bureaucratic-compliance-palettes, Palette 20 Denim).
  MEASURED SERIES (sensors, FEM, sector anomalies, SO2 statistics) ........ indigo family: 2B3F7A (10.0:1), 556595 (5.7:1), 8A95B6 (3.0:1)
       -- three steps, every step >= 3:1 on white (WCAG 1.4.11 for lines and markers); the lightest is never used for text.
  THE ESTIMAND AND THE TREATMENT DATE (tau, the true-date marker, the connector line) ... rust 9C3B1E only.
  METEOROLOGY (Dec-Feb months, wind-conditioned objects) ..................... sage 4A6B3A.
  COMPARATORS AND HISTORY (other years, placebo bands, floors) ............... grey 8C8C86 lines, 0.86 fills; never a hue.
  UNCERTAINTY (intervals, error bars) ........................................ the series' own colour at alpha 0.12-0.18 for bands, ink for bars.
  A SECOND EVENT DATE (the lay berth) ........................................ ink, dashed -- a date, not an estimand.
  Receptors in one figure are steps of the indigo family in the order they are listed (og, wv, hh, la); the FEM takes the darkest step.
  Two sources in one panel (GCT, OT) are indigo dark and indigo light, since they are two instances of one kind (a terminal).
Ground and type come from hh_style (white ground, denim-wash grid, DejaVu Serif, ink text); hh_style.apply() is called on import.
Each figure is written as PDF and 300-dpi PNG in the working directory, where hh_preliminary_analysis.tex's \figfile looks.
QA: after drawing, non-tick text artists in each axes are tested for mutual overlap; a violation is printed and the figure is withheld (exit 1).
Usage: python hh_figures_v2.py [placebo|trend|split|all] | python hh_figures_v2.py selftest   (renders all three from synthetic tables)
"""
import os, sys, tempfile, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
try:
    import hh_style; hh_style.apply()
except ImportError:
    pass
IND = ["#2B3F7A", "#556595", "#8A95B6"]           # measured family, dark -> light; contrast on white 10.0 / 5.7 / 3.0
RUST, SAGE, INK, GREY, GREYFILL = "#9C3B1E", "#4A6B3A", "#14141A", "#8C8C86", "0.86"
TAU, LAY = pd.Timestamp("2026-07-15"), pd.Timestamp("2025-09-11")
SITE_LAB = {"ogeecheeton": "Ogeecheeton", "woodville": "Woodville", "hudson": "Hudson Hill", "la": "L&A T640"}
def site_col(sites):
    """Receptors take indigo steps in listed order; the FEM ('la') takes the darkest step when present."""
    order = [s for s in sites if s != "la"]; col = {s: IND[min(i, 2)] for i, s in enumerate(order)}
    if "la" in sites: col["la"] = IND[0]
    return col
def qa(fig, name):
    """Text-overlap test (the file is saved with bbox_inches='tight', so canvas overflow is not a defect): any two non-tick text artists
    in the same axes whose boxes overlap by more than 4 px^2 are a violation, printed with both strings."""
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
                    bad.append(f"overlap: '{bb[i][0].get_text()[:30]}' / '{bb[j][0].get_text()[:30]}'")
    for m in bad: print(f"  QA {name}: {m}")
    return len(bad)
def save(fig, name, outdir="."):
    if qa(fig, name): print(f"  {name}: layout violations; not saved"); plt.close(fig); return False
    for ext, dpi in (("pdf", None), ("png", 300)): fig.savefig(os.path.join(outdir, f"{name}.{ext}"), dpi=dpi, bbox_inches="tight")
    plt.close(fig); print("wrote", name); return True
def xmonths(ax, a, b, step="6MS"):
    tk = pd.date_range(a, b, freq=step); ax.set_xticks(tk); ax.set_xticklabels([x.strftime("%Y-%m") for x in tk]); ax.tick_params(axis="x", rotation=90, labelsize=6)

def fig_placebo_grid(met="met", outdir="."):
    g = pd.read_csv(f"{met}/hh_placebo_grid_v1.csv"); tr = pd.read_csv(f"{met}/hh_model_ym_v1.csv"); tr = tr[tr.xi == "tybee"]
    g["tau"] = pd.to_datetime(g.tau); sites = [s for s in SITE_LAB if s in set(g.site)]
    fig, axes = plt.subplots(1, len(sites), figsize=(7.0, 2.4), sharey=True); axes = np.atleast_1d(axes)
    for ax, s in zip(axes, sites):
        for gm, ls, mk, step in (("cm", "-", "o", 0), ("ym", "--", "s", 1)):
            d = g[(g.site == s) & (g.gamma == gm)].sort_values("tau")
            if not len(d): continue
            ax.fill_between(d.tau, d.lo, d.hi, color=IND[step], alpha=0.14, linewidth=0)
            ax.plot(d.tau, d.delta, ls, color=IND[step], marker=mk, ms=2.5, lw=1, label=f"$\\gamma^{{\\mathrm{{{gm}}}}}$, $\\tau'$ grid")
            t = tr[(tr.site == s) & (tr.gamma == gm)]
            if len(t): ax.errorbar(TAU, t.delta.iloc[0], yerr=1.96 * t.se.iloc[0], fmt=mk, color=INK, mfc=RUST if gm == "cm" else "white", mec=RUST, ms=4.5, capsize=2, lw=1, zorder=5)
        ax.axhline(0, color=INK, lw=0.5); ax.axvline(TAU, color=RUST, lw=0.7, ls=":"); ax.set_title(SITE_LAB[s])
        xmonths(ax, "2024-09-01", "2026-07-01")
    axes[0].set_ylabel("$\\hat\\delta_s(\\tau')$, $\\mu$g m$^{-3}$"); axes[0].legend(loc="lower left")
    fig.suptitle("$\\hat\\delta_s(\\tau')$, first-of-month $\\tau'$ on $t<\\tau$;  rust marker: $\\tau$ = 2026-07-15", fontsize=8, color=INK, y=1.03)
    return save(fig, "fig_placebo_grid", outdir)

def fig_port_trend(met="met", outdir="."):
    p = pd.read_csv(f"{met}/port_sector_trend_monthly_v1.csv")
    p = p[p.site.astype(str).str.replace("\\\\", "", regex=False).str.contains("L&A|LA", regex=True)].copy(); p["m"] = pd.to_datetime(p.month)
    so2 = pd.read_csv(f"{met}/so2_monthly_v1.csv"); so2["m"] = pd.to_datetime(so2.month); so2 = so2[so2.n_h >= 100]
    fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.5), gridspec_kw={"width_ratios": [2.2, 1.3, 1.6], "wspace": 0.45})
    a = axes[0]; a.axhline(0, color=INK, lw=0.5); cool = p.m.dt.month.isin([12, 1, 2])
    a.bar(p.m[~cool], p.excess[~cool], width=20, color=IND[2], label="monthly excess")
    a.bar(p.m[cool], p.excess[cool], width=20, color=SAGE, label="Dec--Feb")
    a.plot(p.m, p.excess_12m, color=IND[0], lw=1.4, label="12-month centred mean")
    a.axvline(LAY, color=INK, lw=0.7, ls="--"); a.axvline(TAU, color=RUST, lw=0.8, ls=":")
    a.set_title("(a) L\\&A: $\\bar y_{\\mathrm{port}}-\\bar y_{\\mathrm{other}}$ by month"); a.set_ylabel("$\\mu$g m$^{-3}$")
    a.legend(loc="upper left", fontsize=6, frameon=True, framealpha=0.9, edgecolor="none"); a.tick_params(axis="x", rotation=90, labelsize=6)
    b = axes[1]; p["yr"] = p.m.dt.year; p["mon"] = p.m.dt.month
    for yr, d in p.groupby("yr"):
        d = d.sort_values("mon"); last = yr == p.yr.max()
        b.plot(d.mon, d.excess, color=IND[0] if last else GREY, lw=1.8 if last else 0.7, alpha=1 if last else 0.6, marker="o" if last else None, ms=3,
               zorder=3 if last else 1, label=str(yr) if last else (f"{p.yr.min()}--{p.yr.max()-1}" if yr == p.yr.min() else None))
    b.axhline(0, color=INK, lw=0.5); b.set_xticks(range(1, 13)); b.set_xticklabels(list("JFMAMJJASOND"), fontsize=6); b.set_title("(b) by calendar month")
    b.legend(loc="lower left", fontsize=6, frameon=True, framealpha=0.9, edgecolor="none")
    c = axes[2]; c.plot(so2.m, so2.p99, color=IND[0], lw=1.2); c.set_ylabel("$q_{0.99}$, ppb", color=IND[0], labelpad=1)
    c2 = c.twinx(); c2.plot(so2.m, so2.share_ge_mdl, color=IND[1], lw=1.0, ls="--"); c2.set_ylabel("$\\Pr(\\mathrm{SO}_2\\geq\\mathrm{MDL})$", color=IND[1], labelpad=2); c2.set_ylim(0, 1); c2.grid(False)
    c.axvline(LAY, color=INK, lw=0.7, ls="--"); c.axvline(TAU, color=RUST, lw=0.8, ls=":"); c.set_title("(c) SO$_2$, AQS 1002"); c.tick_params(axis="x", rotation=90, labelsize=6)
    return save(fig, "fig_port_trend", outdir)

def fig_source_split(met="met", outdir="."):
    pan = pd.read_csv(f"{met}/hh_source_sector_monthly_v1.csv"); pan["m"] = pd.to_datetime(pan.ym)
    grid = pd.read_csv(f"{met}/hh_source_split_grid_v1.csv"); grid["t"] = pd.to_datetime(grid.tau_fake)
    tru = pd.read_csv(f"{met}/hh_source_split_v1.csv"); tru = tru[tru.spec == "lay"]
    sites = [s for s in ("ogeecheeton", "woodville", "la") if s in set(pan.site)]
    fig, axes = plt.subplots(2, len(sites), figsize=(7.2, 4.1), sharex="row"); axes = np.atleast_2d(axes)
    for j, s in enumerate(sites):
        d = pan[pan.site == s].sort_values("m"); a = axes[0, j]; a.axhline(0, color=INK, lw=0.5)
        a.plot(d.m, d.gct_excess, color=IND[0], lw=1.1, marker="o", ms=2, label="Garden City wedge")
        a.plot(d.m, d.ot_excess, color=IND[2], lw=1.1, marker="s", ms=2, label="Ocean Terminal wedge")
        a.axvline(LAY, color=INK, lw=0.7, ls="--"); a.axvline(TAU, color=RUST, lw=0.8, ls=":")
        a.set_title(f"{SITE_LAB[s]}: $\\bar a_{{\\mathrm{{wedge}}}}-\\bar a_{{\\mathrm{{rest}}}}$")
        g = grid[grid.site == s].sort_values("t"); b = axes[1, j]; b.axhline(0, color=INK, lw=0.5)
        for col, c, lab in (("gctXpost1", IND[0], "GCT$\\times$post($\\tau'$)"), ("otXpost1", IND[2], "OT$\\times$post($\\tau'$)")):
            b.fill_between(g.t, g[col + "_lo"], g[col + "_hi"], color=c, alpha=0.14, lw=0); b.plot(g.t, g[col], color=c, lw=1, marker="o", ms=2, label=lab)
        t = tru[tru.site == s]
        if len(t):
            for col, c in (("gctXpost1", IND[0]), ("otXpost1", IND[2])):
                b.errorbar(LAY, t[col].iloc[0], yerr=1.96 * t[col + "_se"].iloc[0], fmt="D", color=INK, mfc=c, mec=RUST, ms=4.5, capsize=2, lw=1, zorder=5)
        b.axvline(LAY, color=INK, lw=0.7, ls="--"); b.set_title("$\\hat d(\\tau')$, $\\tau'<$ 2026-07-15")
        for ax in (a, b): ax.tick_params(axis="x", rotation=90, labelsize=6)
    axes[0, 0].set_ylabel("anomaly, $\\mu$g m$^{-3}$"); axes[1, 0].set_ylabel("$\\hat d(\\tau')$, $\\mu$g m$^{-3}$"); axes[0, 0].legend(loc="lower left"); axes[1, 0].legend(loc="lower left")
    fig.tight_layout(); return save(fig, "fig_source_split", outdir)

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
