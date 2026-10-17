r"""hh_palette_v2.py v0.2 -- CEAR 8903 (2026-10-17). Roles sampled across the compliance palettes (P1, P5, P14, P17, P18, P19);
CIELAB analysis in METHOD_NOTES DW s.4.
  tracer pair  NO2 bbsky 2E8FB0 (P19, hue 237) <-> PM2.5 nciorange D9722E (P14, hue 56): hue gap 180 (complementary)
  site triad   og bbemerald 3E6B3E (P19, 141) | wv ncimagenta A8305E (P14, 1) | hh pwcobalt 4796D1 (P18, 261): gaps ~120
  reference    bbnavy 0F121B (P19), 18.7:1 on white; ink 14141A (P5) for all text
  zones        ttcream E8E2D0 (P17) agree-negative | ccparch EDE6D6 (P1) agree-positive | pwrose F57C86 (P18) a=.18 conflict
               ccgold C9A25E (P1) a=.20 timing-only | bbemerald a=.16 dose
  old method   same hue, lightness step (tint, +~28 L*); new method full strength.
Text never sits on a fill below 4.5:1; mid-tones (2.4-3.8:1) carry marks and rules only.
audit(fig): constrained layout assumed; checks every drawn text box (titles, axis labels, in-view tick labels, annotations,
legend, figure text) for (i) lying inside the page and (ii) pairwise overlap > 1 px; (iii) data lines clipped by the axis limits."""
import numpy as np
NO2, PM = "#2E8FB0", "#D9722E"
SITE = {"og": "#3E6B3E", "wv": "#A8305E", "hh": "#4796D1", "FEM": "#0F121B"}
INK, NAVY = "#14141A", "#0F121B"
CREAM, PARCH, ROSE, GOLD, EMER = "#E8E2D0", "#EDE6D6", "#F57C86", "#C9A25E", "#3E6B3E"
MARK = {"510649": "D", "510107": "s", "510129": "o"}
STATION = {"510649": "Louisville Rd", "510107": "Brampton Rd", "510129": "I-516"}
def tint(h, f=0.55):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(int(round(c + (255 - c) * f)) for c in (r, g, b))
def apply():
    import matplotlib as mpl
    mpl.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8, "xtick.labelsize": 7.5,
                         "ytick.labelsize": 7.5, "legend.fontsize": 7, "axes.edgecolor": INK, "axes.labelcolor": INK, "text.color": INK,
                         "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42, "mathtext.fontset": "dejavuserif",
                         "axes.spines.top": False, "axes.spines.right": False, "figure.constrained_layout.use": True,
                         "figure.constrained_layout.h_pad": 0.04, "figure.constrained_layout.w_pad": 0.04})
def _texts(fig):
    out = []
    for ax in fig.axes:
        if not ax.axison:
            if ax.get_legend(): out += list(ax.get_legend().get_texts())
            continue
        out += [ax.title, ax._left_title, ax._right_title, ax.xaxis.label, ax.yaxis.label] + list(ax.texts)
        lo, hi = sorted(ax.get_xlim()); out += [t for t, v in zip(ax.get_xticklabels(), ax.get_xticks()) if lo - 1e-9 <= v <= hi + 1e-9]
        lo, hi = sorted(ax.get_ylim()); out += [t for t, v in zip(ax.get_yticklabels(), ax.get_yticks()) if lo - 1e-9 <= v <= hi + 1e-9]
        if ax.get_legend(): out += list(ax.get_legend().get_texts())
    for L in fig.legends: out += list(L.get_texts())
    out += list(fig.texts)
    return [t for t in out if t.get_visible() and t.get_text().strip()]
def audit(fig):
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; bad, boxes = [], []
    for t in _texts(fig):
        b = t.get_window_extent(r)
        if b.x0 < -0.5 or b.y0 < -0.5 or b.x1 > W + 0.5 or b.y1 > H + 0.5:
            bad.append(f"off-page {t.get_text()[:36]!r} ({b.x0:.0f},{b.y0:.0f},{b.x1:.0f},{b.y1:.0f}) page ({W:.0f},{H:.0f})")
        boxes.append((t.get_text(), b))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            if min(a.x1, b.x1) - max(a.x0, b.x0) > 1 and min(a.y1, b.y1) - max(a.y0, b.y0) > 1:
                bad.append(f"overlap {boxes[i][0][:24]!r} x {boxes[j][0][:24]!r}")
    for ax in fig.axes:
        if not ax.axison: continue
        (xa, xb), (ya, yb) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
        for ln in ax.lines:
            if ln.get_transform() != ax.transData: continue
            xs, ys = np.asarray(ln.get_xdata(), float), np.asarray(ln.get_ydata(), float)
            if len(xs) == 2 and (xs[0] == xa and xs[1] == xb): continue
            if np.any(xs < xa - 1e-9) or np.any(xs > xb + 1e-9) or np.any(ys < ya - 1e-9) or np.any(ys > yb + 1e-9):
                bad.append(f"clipped data in {ax.get_title()[:24]!r}: x[{xs.min():.3g},{xs.max():.3g}] y[{ys.min():.3g},{ys.max():.3g}]")
    for L in list(fig.legends) + [ax.get_legend() for ax in fig.axes if ax.get_legend()]:
        lb = L.get_window_extent(r)
        for ax in fig.axes:
            if L in fig.legends and lb.overlaps(ax.get_window_extent(r)) and not (lb.y1 <= ax.get_window_extent(r).y0 + 1 or lb.x0 >= ax.get_window_extent(r).x1 - 1):
                bad.append("legend over axes")
    return bad
def save(fig, out):
    bad = audit(fig); fig.savefig(out); fig.savefig(out.replace(".pdf", ".png"), dpi=200)
    import matplotlib.pyplot as plt; plt.close(fig); return bad

def frame(w, h, ncols=1, width_ratios=None, legend_h=0.20):
    """Figure with ncols data axes over one legend row (an axis turned off), so constrained layout reserves the legend's space."""
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(w, h)); gs = fig.add_gridspec(2, ncols, height_ratios=[1, legend_h], width_ratios=width_ratios)
    axes = [fig.add_subplot(gs[0, i]) for i in range(ncols)]; lg = fig.add_subplot(gs[1, :]); lg.axis("off"); return fig, axes, lg
