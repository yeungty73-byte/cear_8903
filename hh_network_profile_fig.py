#!/usr/bin/env python
"""hh_network_profile_fig.py v0.2 (2026-10-15, CEAR v1.0.24) -- fig_network_profile: the 16 diurnal profiles read as three questions, not 16 panels.
Input: met/drakewell_profile_v1.csv (weekday all-vehicle hourly shares by station x window; hh_drakewell_compact.py v0.1.1) and
met/drakewell_station_geometry_v1.csv (class). Questions, one panel each:
 (a) Did the opening change any station's clock? JS distance post26 vs pre26 (y) against the between-year yardstick ctrl25 vs summer24 (x);
     below the diagonal = tau moved the shape less than one year does. Focal panel.
 (b) What clocks does the network keep? Stations grouped by their invariant peak hour (identical in pre26 and post26 at every station):
     morning (06-07), midday (12), evening (16-17) -- mean profile per group, so three curves stand for sixteen.
 (c) Did night (20-05) share move at tau? post26 against pre26 on the identity line.
Outputs: fig_network_profile.pdf (no PNG; the repository keeps PDF figures and the script that draws them) and
met/hh_network_profile_decomp_v1.csv (per station: JS distances, night/midday shares, peak hours, clock group).
Style: hh_style.apply() (Palette 20 Denim); class hues legacy = rust, approach = sage, interstate/far field = navy, arterial = orchid, I-516 corridor = grey.
Usage: python hh_network_profile_fig.py [--selftest]
"""
import os, sys, argparse, numpy as np, pandas as pd
H = [f"h{i:02d}" for i in range(24)]; NIGHT = [f"h{i:02d}" for i in list(range(20, 24)) + list(range(0, 6))]; MID = [f"h{i:02d}" for i in range(9, 15)]
def js(p, q):
    p = np.asarray(p, float) + 1e-9; q = np.asarray(q, float) + 1e-9; p = p / p.sum(); q = q / q.sum(); m = (p + q) / 2
    return float(np.sqrt(0.5 * np.sum(p * np.log2(p / m)) + 0.5 * np.sum(q * np.log2(q / m))))
def clock(pk): return "morning (06-07)" if pk <= 8 else ("midday (10-13)" if pk <= 13 else "evening (15-18)")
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
                         peak_post=pk("post26"), peak_pre=pk("pre26"), clock=clock(pk("post26"))))
    return pd.DataFrame(rows)
def draw(P, D, out):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    try:
        import hh_style; hh_style.apply(); C = dict(NAVY=hh_style.NAVY, RUST=hh_style.RUST, SAGE=hh_style.SAGE, ORCHID=hh_style.ORCHID, GREY=hh_style.GREY, INK=hh_style.INK, PARCH=hh_style.PARCH)
    except ImportError:
        C = dict(NAVY="#2B3F7A", RUST="#9C3B1E", SAGE="#4A6B3A", ORCHID="#93286B", GREY="#8C8C86", INK="#14141A", PARCH="#DDE3F2")
        plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 7.5, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": C["NAVY"], "axes.grid": True, "grid.color": C["PARCH"], "legend.frameon": False, "pdf.fonttype": 42})
    hue = {"legacy street": C["RUST"], "approach (connector side)": C["SAGE"], "interstate / ramp": C["NAVY"], "far field (>25 km)": C["NAVY"], "arterial": C["ORCHID"], "I-516 corridor": C["GREY"], "other": C["GREY"]}
    mark = {"far field (>25 km)": "s"}; short = {"legacy street": "legacy street", "approach (connector side)": "approach, connector side", "interstate / ramp": "interstate, ramp", "far field (>25 km)": "far field (>25 km, square)", "arterial": "arterial", "I-516 corridor": "I-516 corridor"}
    fig = plt.figure(figsize=(7.2, 3.9)); gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1], height_ratios=[1, 1], wspace=0.32, hspace=0.55, left=0.07, right=0.99, top=0.91, bottom=0.12)
    ax = fig.add_subplot(gs[:, 0]); bx = fig.add_subplot(gs[0, 1]); cx = fig.add_subplot(gs[1, 1])
    lim = float(np.nanmax(D[["js_tau_pre26", "js_year"]].values)) * 1.12
    ax.plot([0, lim], [0, lim], color=C["INK"], lw=0.8, ls=(0, (3, 2)), zorder=1); ax.text(lim * 0.97, lim * 0.99, "$\\tau$ = one year", ha="right", va="bottom", fontsize=7.5, color=C["INK"])
    for r in D.itertuples():
        ax.scatter(r.js_year, r.js_tau_pre26, s=34, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if r.cls in ("legacy street", "approach (connector side)") or r.js_tau_pre26 > 0.8 * r.js_year or r.js_tau_pre26 > 0.04:
            ax.annotate(r.station, (r.js_year, r.js_tau_pre26), xytext=(4, 2), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    ax.set_xlim(0, lim); ax.set_ylim(0, lim); ax.set_xlabel("JS distance, 2025 control vs summer 2024 (one year apart)"); ax.set_ylabel("JS distance, post-opening vs pre-opening 2026 (across $\\tau$)")
    ax.set_title("(a) Did the opening change any station's clock?", loc="left")
    for i, k in enumerate(["legacy street", "approach (connector side)", "interstate / ramp", "far field (>25 km)", "arterial", "I-516 corridor"]):
        if (D.cls == k).any(): ax.scatter([], [], s=34, color=hue[k], marker=mark.get(k, "o"), label=short[k])
    ax.legend(loc="lower right", fontsize=7.5, handletextpad=0.3, borderaxespad=0.2)
    post = P[P.window == "post26"].set_index("station"); clocks = D.groupby("clock")
    colr = {"morning (06-07)": C["RUST"], "midday (10-13)": C["SAGE"], "evening (15-18)": C["NAVY"]}
    for name, g in clocks:
        M = post.loc[g.station, H].astype(float); mu = M.mean(0).values
        for st in g.station: bx.plot(range(24), post.loc[st, H].astype(float).values, color=colr[name], lw=0.5, alpha=0.35)
        bx.plot(range(24), mu, color=colr[name], lw=1.8, label=f"{name}: {', '.join(g.station)}" if len(g) <= 4 else f"{name}: {len(g)} stations")
    bx.set_xticks([0, 6, 12, 18, 23]); bx.set_xlabel("hour (local)"); bx.set_ylabel("share of weekday volume"); bx.set_title("(b) Three clocks, post-opening; peak hour unchanged at every station", loc="left", fontsize=8.5)
    bx.legend(fontsize=7.5, loc="upper left", handlelength=1.2)
    nl = float(max(D.night_post.max(), D.night_pre.max())) * 1.1
    cx.plot([0, nl], [0, nl], color=C["INK"], lw=0.8, ls=(0, (3, 2)))
    for r in D.itertuples():
        cx.scatter(r.night_pre, r.night_post, s=30, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if abs(r.night_post - r.night_pre) > 0.01 or r.cls == "legacy street": cx.annotate(r.station, (r.night_pre, r.night_post), xytext=(4, -2), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    cx.set_xlim(0.04, nl); cx.set_ylim(0.04, nl); cx.set_xlabel("night share (20-05), pre-opening 2026"); cx.set_ylabel("night share, post-opening"); cx.set_title("(c) Night share across $\\tau$", loc="left")
    plt.rcParams["figure.autolayout"] = False; fig.savefig(out, format="pdf"); plt.close(fig)
def main(a):
    P = pd.read_csv("met/drakewell_profile_v1.csv", dtype={"station": str}); cls = {}
    if os.path.exists("met/drakewell_station_geometry_v1.csv"):
        G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); cls = dict(zip(G.station, G["class"]))
    D = decompose(P, cls); os.makedirs("met", exist_ok=True); D.round(4).to_csv("met/hh_network_profile_decomp_v1.csv", index=False)
    draw(P, D, "fig_network_profile.pdf"); print(D.round(4).to_string(index=False)); print("fig_network_profile.pdf written;", len(D), "stations")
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
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args(); selftest() if a.selftest else main(a)
