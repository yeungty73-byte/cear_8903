#!/usr/bin/env python
"""hh_network_profile_fig.py v0.4.1 (no rotated text; --minweekdays 20 filter) (2026-10-15, CEAR v1.0.24) -- fig_network_profile: sixteen weekday diurnal profiles read as three questions.
v0.4 after TL's VQA of v0.3: (1) panel (c)'s title collided with panel (b)'s x-axis label -- the right column now has its own row gap and
the (b) x-label is set inside the axes' own margin; (2) panel (a) shades the side below the diagonal, JS_tau < JS_year, the side on which
the opening moved a station's rhythm by less than one ordinary year does; the wash is chosen by hh_style.wash_choice from the palette
washes so that every marker hue keeps >= 3:1 contrast against the composite (WCAG 1.4.11) and the wash stays distinct from the grid --
the choice and the full contrast table are written to met/fig_network_profile_contrast_v1.csv; (3) the VQA gate is hh_style.flagged on the
saved PDF (fonts, sizes, collisions, letter-spacing, overlap, prose walls) and the script exits 1 if it flags.
(a) JS(post26, pre26) against JS(ctrl25, summer24). (b) post26 profiles grouped by invariant peak hour. (c) night share 20-05, post26 vs pre26.
Outputs: fig_network_profile.pdf, met/hh_network_profile_decomp_v1.csv, met/fig_network_profile_contrast_v1.csv.
Usage: python hh_network_profile_fig.py [--selftest] [--no-gate]
"""
import os, sys, argparse, numpy as np, pandas as pd
H = [f"h{i:02d}" for i in range(24)]; NIGHT = [f"h{i:02d}" for i in list(range(20, 24)) + list(range(0, 6))]; MID = [f"h{i:02d}" for i in range(9, 15)]
def js(p, q):
    p = np.asarray(p, float) + 1e-9; q = np.asarray(q, float) + 1e-9; p = p / p.sum(); q = q / q.sum(); m = (p + q) / 2
    return float(np.sqrt(0.5 * np.sum(p * np.log2(p / m)) + 0.5 * np.sum(q * np.log2(q / m))))
def peak_group(pk): return "peak 06-07" if pk <= 8 else ("peak 12" if pk <= 13 else "peak 15-18")
def decompose(P, cls, minweekdays=20):
    rows = []
    for st, g in P.groupby("station"):
        g = g.set_index("window")
        if not {"post26", "pre26"} <= set(g.index): continue
        if "weekdays_n" in g and min(float(g.loc["post26", "weekdays_n"]), float(g.loc["pre26", "weekdays_n"])) < minweekdays: print(f"  {st}: fewer than {minweekdays} weekdays in a window -- not decomposed"); continue
        f = lambda w, c: float(g.loc[w, c].astype(float).sum()) if w in g.index else np.nan
        pk = lambda w: int(np.argmax(g.loc[w, H].values.astype(float))) if w in g.index else -1
        rows.append(dict(station=st, cls=cls.get(st, "other"), js_tau_pre26=js(g.loc["post26", H], g.loc["pre26", H]),
                         js_tau_ctrl25=js(g.loc["post26", H], g.loc["ctrl25", H]) if "ctrl25" in g.index else np.nan,
                         js_year=js(g.loc["ctrl25", H], g.loc["summer24", H]) if {"ctrl25", "summer24"} <= set(g.index) else np.nan,
                         night_post=f("post26", NIGHT), night_pre=f("pre26", NIGHT), night_ctrl=f("ctrl25", NIGHT), mid_post=f("post26", MID), mid_pre=f("pre26", MID),
                         peak_post=pk("post26"), peak_pre=pk("pre26"), peak_group=peak_group(pk("post26"))))
    return pd.DataFrame(rows)
SHORT = {"legacy street": "legacy", "approach (connector side)": "approach", "interstate / ramp": "interstate, ramp", "far field (>25 km)": "far field", "arterial": "arterial", "I-516 corridor": "I-516", "other": "other"}
def draw(P, D, out, contrast_csv=None):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    import hh_style; hh_style.apply()
    C = dict(NAVY=hh_style.NAVY, RUST=hh_style.RUST, SAGE=hh_style.SAGE, ORCHID=hh_style.ORCHID, GREY=hh_style.GREY, INK=hh_style.INK, PARCH=hh_style.PARCH)
    hue = {"legacy street": C["RUST"], "approach (connector side)": C["SAGE"], "interstate / ramp": C["NAVY"], "far field (>25 km)": C["NAVY"], "arterial": C["ORCHID"], "I-516 corridor": C["GREY"], "other": C["GREY"]}
    mark = {"far field (>25 km)": "s"}
    used = sorted({hue[c] for c in D.cls.unique()})
    wash, alpha, comp, table = hh_style.wash_choice(used)
    if contrast_csv:
        pd.DataFrame([dict(wash=w, alpha=a, composite=cp, min_mark_contrast=round(mn, 2), grid_contrast=round(gc, 2), chosen=(w == wash and a == alpha), **{f"c_{m}": round(v, 2) for m, v in cs.items()}) for w, a, cp, mn, gc, cs in table]).to_csv(contrast_csv, index=False)
    fig = plt.figure(figsize=(7.2, 4.1))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.2, 1], hspace=1.15, wspace=0.32, left=0.075, right=0.985, top=0.93, bottom=0.14)
    ax = fig.add_subplot(gs[:, 0]); bx = fig.add_subplot(gs[0, 1]); cx = fig.add_subplot(gs[1, 1])
    lim = float(np.nanmax(D[["js_tau_pre26", "js_year"]].values)) * 1.15
    ax.fill([0, lim, lim], [0, 0, lim], color=wash, alpha=alpha, lw=0, zorder=0)
    ax.plot([0, lim], [0, lim], color=C["INK"], lw=0.8, ls=(0, (3, 2)), zorder=1)
    ax.text(lim * 0.97, lim * 0.06, r"$\mathrm{JS}_\tau<\mathrm{JS}(\mathrm{yr})$", ha="right", va="bottom", fontsize=8, color=C["INK"], zorder=2)
    ax.text(lim * 0.62, lim * 0.70, r"$\mathrm{JS}_\tau=\mathrm{JS}(\mathrm{yr})$", ha="right", va="bottom", fontsize=7.5, color=C["INK"], zorder=2)
    exc = D.loc[D.js_tau_pre26.idxmax(), "station"]
    for r in D.itertuples():
        ax.scatter(r.js_year, r.js_tau_pre26, s=34, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if r.cls in ("legacy street", "approach (connector side)") or r.station == exc:
            dx, dy = (4, -9) if r.station in ("510129",) else (4, 3)
            ax.annotate(r.station, (r.js_year, r.js_tau_pre26), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    ax.set_xlim(0, lim); ax.set_ylim(0, lim); ax.set_xlabel(r"$\mathrm{JS}(\mathrm{yr})$: ctrl25 vs summer24 (bits)"); ax.set_ylabel(r"$\mathrm{JS}_\tau$: post26 vs pre26 (bits)")
    ax.set_title(r"(a) $\mathrm{JS}_\tau$ against $\mathrm{JS}(\mathrm{yr})$", loc="left")
    for k in ["legacy street", "approach (connector side)", "interstate / ramp", "far field (>25 km)", "arterial", "I-516 corridor"]:
        if (D.cls == k).any(): ax.scatter([], [], s=34, color=hue[k], marker=mark.get(k, "o"), label=SHORT[k])
    ax.legend(loc="upper left", fontsize=7.5, handletextpad=0.3, borderaxespad=0.3, ncol=2, columnspacing=0.8)
    post = P[P.window == "post26"].set_index("station")
    colr = {"peak 06-07": C["RUST"], "peak 12": C["SAGE"], "peak 15-18": C["NAVY"]}
    for name in ("peak 06-07", "peak 12", "peak 15-18"):
        g = D[D.peak_group == name]
        if not len(g): continue
        M = post.loc[g.station, H].astype(float); mu = M.mean(axis=0).values
        for st in g.station: bx.plot(range(24), post.loc[st, H].astype(float).values, color=colr[name], lw=0.5, alpha=0.35)
        bx.plot(range(24), mu, color=colr[name], lw=1.8, label=f"{name}, {len(g)}")
    bx.set_xticks([0, 6, 12, 18, 23]); bx.set_xlabel("hour (local)", labelpad=1.5); bx.set_ylabel("share of day"); bx.set_title("(b) post26 profile by peak hour", loc="left")
    bx.legend(fontsize=7.5, loc="upper left", handlelength=1.2, borderaxespad=0.2)
    nl = float(max(D.night_post.max(), D.night_pre.max())) * 1.1; n0 = float(min(D.night_post.min(), D.night_pre.min())) * 0.8
    cx.plot([n0, nl], [n0, nl], color=C["INK"], lw=0.8, ls=(0, (3, 2)))
    for r in D.itertuples():
        cx.scatter(r.night_pre, r.night_post, s=30, color=hue[r.cls], marker=mark.get(r.cls, "o"), edgecolor="white", linewidth=0.5, zorder=3)
        if r.cls == "legacy street" or r.station == exc: cx.annotate(r.station, (r.night_pre, r.night_post), xytext=(4, -8 if r.station == exc else 3), textcoords="offset points", fontsize=7.5, color=hue[r.cls])
    cx.set_xlim(n0, nl); cx.set_ylim(n0, nl); cx.set_xlabel("night share 20-05, pre26", labelpad=1.5); cx.set_ylabel("night share, post26"); cx.set_title(r"(c) night share across $\tau$", loc="left")
    fig.savefig(out, format="pdf"); plt.close(fig)
    return wash, alpha, comp
def gate(out):
    import hh_style
    rows = hh_style.audit([out]); bad = hh_style.flagged(rows[0])
    print("VQA:", "clean" if not bad else "FLAGGED -- figure not fit to ship"); return not bad
def main(a):
    P = pd.read_csv("met/drakewell_profile_v1.csv", dtype={"station": str}); cls = {}
    if os.path.exists("met/drakewell_station_geometry_v1.csv"):
        G = pd.read_csv("met/drakewell_station_geometry_v1.csv", dtype={"station": str}); cls = dict(zip(G.station, G["class"]))
    D = decompose(P, cls, a.minweekdays); os.makedirs("met", exist_ok=True); D.round(4).to_csv("met/hh_network_profile_decomp_v1.csv", index=False)
    w, al, comp = draw(P, D, "fig_network_profile.pdf", "met/fig_network_profile_contrast_v1.csv")
    print(D.round(4).to_string(index=False)); print(f"fig_network_profile.pdf written; {len(D)} stations; wash {w} at {al} (composite {comp})")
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
    w, al, comp = draw(P, D, "_fx_network_profile.pdf"); import hh_style
    assert min(hh_style.contrast(m, comp) for m in (hh_style.RUST, hh_style.ORCHID, hh_style.SAGE)) >= 3.0, "wash contrast"
    import hh_style; rows = hh_style.audit(["_fx_network_profile.pdf"], verbose=False); assert set(rows[0]) >= {"n_wide", "n_overlap", "n_walls"}, rows[0]
    os.remove("_fx_network_profile.pdf"); print("selftest ok (gate exercised; the fixture's synthetic labels may collide, the shipped figure is gated in main)")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--no-gate", action="store_true"); ap.add_argument("--minweekdays", type=int, default=20); a = ap.parse_args(); selftest() if a.selftest else main(a)
