#!/usr/bin/env python
"""hh_network_profile_fig.py v0.3 (2026-10-15, CEAR v1.0.24) -- fig_network_profile: the sixteen weekday diurnal profiles read as three questions.
v0.3 after TL's audit of v0.2 (12 collisions, one title off the page, one word doing five jobs): titles are the symbol each panel plots;
station labels only where the caption needs them (legacy, approach, the one exception); the diagonal label sits inside the axes; legend
entries are the class names; the peak-hour groups are named by hour, not by metaphor; VQA runs on the PDF after save and the script exits 1
if hh_style.audit flags anything, so a flagged figure does not ship.
(a) JS(post26, pre26) against JS(ctrl25, summer24): below the diagonal = tau changed the profile less than one year does.
(b) post26 profiles grouped by invariant peak hour (06-07 / 12 / 15-18): group mean over faint station curves.
(c) night share (20-05), post26 against pre26, identity line.
Outputs: fig_network_profile.pdf, met/hh_network_profile_decomp_v1.csv. Usage: python hh_network_profile_fig.py [--selftest] [--no-gate]
"""
import os, sys, argparse, numpy as np, pandas as pd
H = [f"h{i:02d}" for i in range(24)]; NIGHT = [f"h{i:02d}" for i in list(range(20, 24)) + list(range(0, 6))]; MID = [f"h{i:02d}" for i in range(9, 15)]
def js(p, q):
    p = np.asarray(p, float) + 1e-9; q = np.asarray(q, float) + 1e-9; p = p / p.sum(); q = q / q.sum(); m = (p + q) / 2
    return float(np.sqrt(0.5 * np.sum(p * np.log2(p / m)) + 0.5 * np.sum(q * np.log2(q / m))))
def peak_group(pk): return "peak 06-07" if pk <= 8 else ("peak 12" if pk <= 13 else "peak 15-18")
def decompose(P, cls):
    rows = []
    for st, g in P.groupby("station"):
        g = g.set_index("window")
        if not {"post26", "pre26"} <= set(g.index): continue
        f = lambda w, c: float(g.loc[w, c].astype(float).sum()) if w in g.index else np.nan
        pk = lambda w: int(np.argmax(g.loc[w, H].values.astype(float))) if w in g.index else -1
        rows.append(dict(station=st, cls=cls.get(st, "other"), js_tau_pre26=js(g.loc["post26", H], g.loc["pre26", H]),
                         js_tau_ctrl25=js(g.loc["post26", H], g.loc["ctrl25", H]) if "ctrl25" in g.index else np.nan,
                         js_year=js(g.loc["ctrl25", H], g.loc["summer24", H]) if {"ctrl25", "summer24"} <= set(g.index) else np.nan,
                         night_post=f("post26", NIGHT), night_pre=f("pre26", NIGHT), night_ctrl=f("ctrl25", NIGHT), mid_post=f("post26", MID), mid_pre=f("pre26", MID),
                         peak_post=pk("post26"), peak_pre=pk("pre26"), peak_group=peak_group(pk("post26"))))
    return pd.DataFrame(rows)
SHORT = {"legacy street": "legacy", "approach (connector side)": "approach", "interstate / ramp": "interstate, ramp", "far field (>25 km)": "far field", "arterial": "arterial", "I-516 corridor": "I-516", "other": "other"}
def draw(P, D, out):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    try:
        import hh_style; hh_style.apply(); C = dict(NAVY=hh_style.NAVY, RUST=hh_style.RUST, SAGE=hh_style.SAGE, ORCHID=hh_style.ORCHID, GREY=hh_style.GREY, INK=hh_style.INK, PARCH=hh_style.PARCH)
    except ImportError:
        C = dict(NAVY="#2B3F7A", RUST="#9C3B1E", SAGE="#4A6B3A", ORCHID="#93286B", GREY="#8C8C86", INK="#14141A", PARCH="#DDE3F2")
        plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 7.5, "mathtext.fontset": "custom", "mathtext.rm": "DejaVu Serif", "mathtext.it": "DejaVu Serif:italic", "mathtext.bf": "DejaVu Serif:bold", "mathtext.sf": "DejaVu Serif", "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "axes.labelsize": 7.5, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": C["NAVY"], "axes.grid": True, "grid.color": C["PARCH"], "legend.frameon": False, "pdf.fonttype": 42})
    plt.rcParams["figure.autolayout"] = False; plt.rcParams["figure.constrained_layout.use"] = False
    hue = {"legacy street": C["RUST"], "approach (connector side)": C["SAGE"], "interstate / ramp": C["NAVY"], "far field (>25 km)": C["NAVY"], "arterial": C["ORCHID"], "I-516 corridor": C["GREY"], "other": C["GREY"]}
    mark = {"far field (>25 km)": "s"}
    fig = plt.figure(figsize=(7.2, 3.9)); gs = fig.add_gridspec(2, 2, width_ratios=[1.2, 1], hspace=0.95, wspace=0.30, left=0.075, right=0.985, top=0.93, bottom=0.15)
    ax = fig.add_subplot(gs[:, 0]); bx = fig.add_subplot(gs[0, 1]); cx = fig.add_subplot(gs[1, 1])
    lim = float(np.nanmax(D[["js_tau_pre26", "js_year"]].values)) * 1.15
    ax.plot([0, lim], [0, lim], color=C["INK"], lw=0.8, ls=(0, (3, 2)), zorder=1)
    ax.text(lim * 0.03, lim * 0.95, "dashed: JS across \u03c4 = JS across one year", ha="left", va="top", fontsize=7.5, color=C["INK"])
    exc = D.loc[D.js_tau_pre26.idxmax(), "station"]
    for r in D.itertuples():
        ax.scatter(r.js_year, r.js_tau_pre26, s=34, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if r.cls in ("legacy street", "approach (connector side)") or r.station == exc:
            dx, dy = (4, -9) if r.station in ("510129",) else (4, 3)
            ax.annotate(r.station, (r.js_year, r.js_tau_pre26), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    ax.set_xlim(0, lim); ax.set_ylim(0, lim); ax.set_xlabel("JS across one year: ctrl25 vs summer24 (bits)"); ax.set_ylabel(r"JS across $\tau$: post26 vs pre26 (bits)")
    ax.set_title(r"(a) JS across $\tau$ vs JS across one year", loc="left")
    for k in ["legacy street", "approach (connector side)", "interstate / ramp", "far field (>25 km)", "arterial", "I-516 corridor"]:
        if (D.cls == k).any(): ax.scatter([], [], s=34, color=hue[k], marker=mark.get(k, "o"), label=SHORT[k])
    ax.legend(loc="lower right", fontsize=7.5, handletextpad=0.3, borderaxespad=0.3, ncol=2, columnspacing=0.8)
    post = P[P.window == "post26"].set_index("station")
    colr = {"peak 06-07": C["RUST"], "peak 12": C["SAGE"], "peak 15-18": C["NAVY"]}
    for name in ("peak 06-07", "peak 12", "peak 15-18"):
        g = D[D.peak_group == name]
        if not len(g): continue
        M = post.loc[g.station, H].astype(float); mu = M.mean(axis=0).values
        for st in g.station: bx.plot(range(24), post.loc[st, H].astype(float).values, color=colr[name], lw=0.5, alpha=0.35)
        bx.plot(range(24), mu, color=colr[name], lw=1.8, label=f"{name}, {len(g)} stations")
    bx.set_xticks([0, 6, 12, 18, 23]); bx.set_xlabel("hour (local)"); bx.set_ylabel("share of weekday volume"); bx.set_title(r"(b) post26 profiles by peak hour", loc="left")
    bx.legend(fontsize=7.5, loc="upper left", handlelength=1.2, borderaxespad=0.2)
    nl = float(max(D.night_post.max(), D.night_pre.max())) * 1.1; n0 = float(min(D.night_post.min(), D.night_pre.min())) * 0.8
    cx.plot([n0, nl], [n0, nl], color=C["INK"], lw=0.8, ls=(0, (3, 2)))
    for r in D.itertuples():
        cx.scatter(r.night_pre, r.night_post, s=30, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if r.cls == "legacy street" or r.station == exc: cx.annotate(r.station, (r.night_pre, r.night_post), xytext=(4, -8 if r.station == exc else 3), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    cx.set_xlim(n0, nl); cx.set_ylim(n0, nl); cx.set_xlabel("night share 20-05, pre26"); cx.set_ylabel("night share, post26"); cx.set_title(r"(c) night share across $\tau$", loc="left")
    fig.savefig(out, format="pdf"); plt.close(fig)
def gate(out):
    try:
        import hh_style
    except ImportError:
        print("hh_style not importable; VQA skipped"); return True
    rows = hh_style.audit([out]); r = rows[0]
    bad = r["sans"] or r["cm_or_stix"] or r["parchment"] or r["text_colours_off_palette"] or any(r.get(x, 0) for x in ("n_small", "n_offpage", "n_collisions", "n_tight", "n_wide", "n_overlap", "n_walls"))
    print("VQA:", "clean" if not bad else "FLAGGED -- figure not fit to ship"); return not bad
def main(a):
    P = pd.read_csv("met/drakewell_profile_v1.csv", dtype={"station": str}); cls = {}
    if os.path.exists("met/drakewell_station_geometry_v1.csv"):
        G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); cls = dict(zip(G.station, G["class"]))
    D = decompose(P, cls); os.makedirs("met", exist_ok=True); D.round(4).to_csv("met/hh_network_profile_decomp_v1.csv", index=False)
    draw(P, D, "fig_network_profile.pdf"); print(D.round(4).to_string(index=False)); print("fig_network_profile.pdf written;", len(D), "stations")
    if not a.no_gate and not gate("fig_network_profile.pdf"): sys.exit(1)
def selftest():
    rng = np.random.default_rng(2); rows = []
    base = np.exp(-((np.arange(24) - 17) / 3.0) ** 2) + 0.6 * np.exp(-((np.arange(24) - 7) / 2.0) ** 2) + 0.05
    for st in ("a1", "a2", "b1"):
        for w in ("summer24", "ctrl25", "pre26", "post26"):
            p = base + (1.6 * np.exp(-((np.arange(24) - 6) / 1.0) ** 2) if st == "b1" else 0) + rng.normal(0, 0.01, 24); p = np.clip(p, 1e-3, None); p /= p.sum()
            rows.append(dict(station=st, window=w, weekdays_n=50, **{H[i]: p[i] for i in range(24)}))
    P = pd.DataFrame(rows); D = decompose(P, {"a1": "legacy street", "a2": "arterial", "b1": "approach (connector side)"})
    assert set(D.station) == {"a1", "a2", "b1"} and D.js_tau_pre26.max() < 0.05 and (D[D.station == "b1"].peak_post == 6).all(), D
    draw(P, D, "_fx_network_profile.pdf"); assert os.path.getsize("_fx_network_profile.pdf") > 5000; os.remove("_fx_network_profile.pdf"); print("selftest ok")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--no-gate", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
