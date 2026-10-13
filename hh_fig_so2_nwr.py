"""hh_fig_so2_nwr.py v0.3 -- 2026-10-12 CEAR v1.0.18. Figure for the Henry et al. (2009) kernel-regression apportionment of SO2 at AQS 1002.
Reads  met/so2_nwr_sector_v1.csv  (hh_so2_nwr.py: period x 30-deg sector centred on each degree; S ppb, share of period mean,
sd eq 11, sd day-block bootstrap) and so2_nwr_stdout.txt (Henry eq-12 z of peak minus background) when present.  Writes fig_so2_nwr.pdf/.png.
(a) S(Theta)/C-bar by bearing of the sector centre, one line per period; 1-sigma eq-11 band on `source on' and `floor';
    the Garden City and Ocean Terminal wedges (hh_source_geometry_v1, half-width 30 deg) as denim-wash spans.
(b) S at the peak sector by period, 1-sigma bootstrap, with bearing and z written beside each bar.
Encoding = hh_figures.py v3.8 / hh_style.py (Palette 20 Denim): indigo 2B3F7A measured, rust 9C3B1E estimand/episode, sage 4A6B3A
meteorology-quiet, orchid 93286B lay-berth month, grey 8C8C86 pending/floor, ink 14141A, denim wash DDE3F2; white ground; DejaVu Serif;
nothing below 7.5 pt; no grey text on colour; legend below the axes, never over data.  hh_style.apply() runs on import when importable
and the same keys are pinned here, so the machine's matplotlibrc cannot change the ground.
VQA (as v3.8): every text artist is tested for lying outside the canvas and for overlapping any other text artist; a legend box may
not intersect an axes box; a violation prints and withholds the file (exit 1).
Usage: python hh_fig_so2_nwr.py            -> fig_so2_nwr.pdf/.png      python hh_fig_so2_nwr.py --selftest -> fig_so2_nwr_selftest.*
"""
import sys, os, re
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
try:
    import hh_style; hh_style.apply()
except Exception:
    pass
INK, NAVY, RUST, SAGE, ORCHID, GREY, PARCH = "#14141A", "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#8C8C86", "#DDE3F2"
FS = 7.5
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "savefig.edgecolor": "white",
    "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif", "font.size": FS, "text.color": INK, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.labelsize": FS, "xtick.labelsize": FS, "ytick.labelsize": FS,
    "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": NAVY, "axes.titlepad": 6, "axes.grid": True, "grid.color": PARCH,
    "grid.linewidth": 0.9, "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": FS, "pdf.fonttype": 42, "savefig.dpi": 300,
    "figure.autolayout": False, "figure.constrained_layout.use": False})
PERIODS = [("quiet_pre", "quiet before", SAGE, "-", 1.0), ("episode", "episode", RUST, "-", 1.0), ("quiet_post", "quiet after", SAGE, "--", 1.0),
           ("layberth", "lay-berth month", ORCHID, "-", 1.0), ("source_on", "source on", NAVY, "-", 1.6), ("floor", "floor", GREY, "-", 1.6)]
GCT, OT, HALF = 342.303, 85.333, 30.0

def angd(a, b): return (a - b + 180.0) % 360.0 - 180.0

def peaks_from_stdout(path="so2_nwr_stdout.txt"):
    z = {}
    if not os.path.exists(path): return z
    names = {p[0] for p in PERIODS}
    for line in open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"\s*(\w+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+(\d+)\s+([\d.]+)\s*$", line)
        if m and m.group(1) in names and m.group(1) not in z:
            z[m.group(1)] = (int(m.group(2)), float(m.group(3)), float(m.group(4)), int(m.group(5)), float(m.group(6)))
    return z

def table_peaks(df):
    out = {}
    for p, *_ in PERIODS:
        d = df[df.period == p].sort_values("centre_deg")
        if d.empty: continue
        i, j = d.S_ppb.values.argmax(), d.S_ppb.values.argmin()
        sd = lambda k: d.sd_S_boot.values[k] if np.isfinite(d.sd_S_boot.values[k]) else d.sd_S_eq11.values[k]
        out[p] = (int(d.centre_deg.values[i]), float(d.S_ppb.values[i]), float(d.share_of_mean.values[i]), int(d.centre_deg.values[j]),
                  float((d.S_ppb.values[i] - d.S_ppb.values[j]) / np.sqrt(sd(i) ** 2 + sd(j) ** 2)))
    return out

def qa(fig, name):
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
    for lg in legs:
        lb = lg.get_window_extent(r)
        for ax in fig.axes:
            if area(lb, ax.get_window_extent(r)) > 4: bad.append("legend over axes")
    for m in bad: print(f"  QA {name}: {m}")
    return len(bad)

def draw(df, out="fig_so2_nwr", zsrc=None):
    """(a) is the shape: every period peaks at the same bearing. (b) is that bearing through time: S at the peak sector for the four
    regimes and the floor in calendar order, so the eye reads rise, fall, return, collapse left to right; the `source on' aggregate is
    the dashed reference level, not a bar. One colour per period in both panels; the peak bearing is ticked in (a) where (b) measures it."""
    ORDER = ["quiet_pre", "episode", "quiet_post", "layberth", "floor"]; P = {p[0]: p for p in PERIODS}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw=dict(width_ratios=[1.7, 1], wspace=0.38, left=0.08, right=0.985, top=0.90, bottom=0.30))
    for lo, hi in [((GCT - HALF) % 360, (GCT + HALF) % 360), ((OT - HALF) % 360, (OT + HALF) % 360)]:
        if lo < hi: ax.axvspan(lo, hi, color=PARCH, alpha=0.8, lw=0)
        else: ax.axvspan(lo, 360, color=PARCH, alpha=0.8, lw=0); ax.axvspan(0, hi, color=PARCH, alpha=0.8, lw=0)
    hs = [Patch(fc=PARCH, label="terminal wedges")]
    pk = zsrc or table_peaks(df)
    for p, lab, col, ls, lw in PERIODS:
        d = df[df.period == p].sort_values("centre_deg")
        if d.empty: continue
        ax.plot(d.centre_deg, d.share_of_mean, color=col, ls=ls, lw=lw); hs.append(Line2D([], [], color=col, ls=ls, lw=lw, label=lab))
        if p == "source_on":
            ax.fill_between(d.centre_deg, (d.S_ppb - d.sd_S_eq11) / d.mean_c_ppb, (d.S_ppb + d.sd_S_eq11) / d.mean_c_ppb, color=col, alpha=0.15, lw=0)
    if "source_on" in pk: ax.axvline(pk["source_on"][0], color=INK, lw=0.6, ls=":"); ax.text(pk["source_on"][0] + 4, ax.get_ylim()[1] * 0.97, f"{pk['source_on'][0]}$^\\circ$", fontsize=FS, va="top", color=INK)
    ax.set_xlim(0, 359); ax.set_ylim(0, None); ax.set_xticks(range(0, 360, 45)); ax.set_xticklabels(["N", "NE", "E", "SE", "S", "SW", "W", "NW"])
    ax.set_xlabel("sector centre, wind from"); ax.set_ylabel("$S(\\Theta)/\\bar C$"); ax.set_title("(a) one bearing in every period")
    rows = []
    for p in ORDER:
        d = df[df.period == p].sort_values("centre_deg").set_index("centre_deg")
        if d.empty or p not in pk: continue
        deg, S, share, bg, z = pk[p]; sd = d.sd_S_boot.get(float(deg), np.nan)
        if not np.isfinite(sd): sd = d.sd_S_eq11.get(float(deg), np.nan)
        rows.append((P[p][1], deg, S, sd, z, P[p][2]))
    x = np.arange(len(rows)); ymax = max(r[2] + r[3] for r in rows)
    bx.bar(x, [r[2] for r in rows], yerr=[r[3] for r in rows], color=[r[5] for r in rows], width=0.62, error_kw=dict(ecolor=INK, lw=0.8, capsize=2), zorder=2)
    if "source_on" in pk: bx.axhline(pk["source_on"][1], color=NAVY, lw=0.9, ls="--", zorder=1)
    for xi, r in zip(x, rows): bx.text(xi, r[2] + r[3] + 0.03 * ymax, f"z {r[4]:.1f}", ha="center", va="bottom", fontsize=FS, color=INK)
    bx.set_xticks(x); bx.set_xticklabels([r[0].replace(" ", "\n") for r in rows]); bx.set_ylim(0, ymax * 1.25)
    bx.set_ylabel("$S$ at the peak sector, ppb"); bx.set_title("(b) that bearing through time")
    hs.append(Line2D([], [], color=NAVY, ls="--", lw=0.9, label="source-on level"))
    fig.legend(handles=hs, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.01), handlelength=2.2, columnspacing=1.4)
    n = qa(fig, out)
    if n: print(f"  {out}: {n} layout violations; not saved"); plt.close(fig); return False
    fig.savefig(out + ".pdf"); fig.savefig(out + ".png", dpi=300); plt.close(fig); print("wrote", out); return True

def selftest():
    rng = np.random.default_rng(8905); rows = []
    for p, *_ in PERIODS:
        amp = 0.04 if p == "floor" else 0.45; cbar = 0.24 if p == "floor" else 0.92
        for c in range(360):
            S = 0.015 + amp * np.exp(-0.5 * (angd(c, 25) / 9.0) ** 2) + 0.03 * np.exp(-0.5 * (angd(c, 255) / 9.0) ** 2) + rng.normal(0, 0.001)
            rows.append((p, float(c), S, S / cbar, 0.003 + 0.08 * S, 0.004 + 0.1 * S, cbar, 10000))
    df = pd.DataFrame(rows, columns=["period", "centre_deg", "S_ppb", "share_of_mean", "sd_S_eq11", "sd_S_boot", "mean_c_ppb", "n_h"])
    ok = draw(df, out="fig_so2_nwr_selftest"); pk = table_peaks(df)
    assert ok and all(abs(angd(v[0], 25)) <= 3 for v in pk.values()), (ok, pk)
    print("selftest ok: peaks", {k: v[0] for k, v in pk.items()})

if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit(0)
    df = pd.read_csv("met/so2_nwr_sector_v1.csv"); z = peaks_from_stdout()
    sys.exit(0 if draw(df, zsrc=z or None) else 1)
