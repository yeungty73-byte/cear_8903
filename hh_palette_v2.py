r"""hh_palette_v2.py -- CEAR 8903 (2026-10-17). Roles sampled across the compliance palettes (P1, P5, P14, P17, P18, P19),
chosen by CIELAB analysis (met/palette_roles_v2.csv: L*, chroma, hue, WCAG contrast on white):
  tracer pair  NO2 bbsky 2E8FB0 (P19, hue 237)  <->  PM2.5 nciorange D9722E (P14, hue 56): hue gap 180 (complementary)
  site triad   og bbemerald 3E6B3E (P19, 141) | wv ncimagenta A8305E (P14, 1) | hh pwcobalt 4796D1 (P18, 261): gaps ~120
  reference    bbnavy 0F121B (P19), contrast 18.7; ink 14141A (P5) for all text
  region fills ttcream E8E2D0 (P17) agree-negative | ccparch EDE6D6 (P1) agree-positive | pwrose F57C86 (P18) at 0.18 = sign conflict
               ccgold C9A25E (P1) at 0.20 = timing-only strip | bbemerald at 0.16 = dose zone
  old method   same hue, lightness step (tint, +55 % toward white); new method full strength.
Text never sits on a fill below 4.5:1; mid-tones (contrast 2.4-3.8) carry marks and rules only.
audit(fig): every text artist inside the figure and no two text boxes overlapping; returns the list of faults."""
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
                         "axes.spines.top": False, "axes.spines.right": False})
def audit(fig):
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; boxes, bad, seen = [], [], set()
    for ax in fig.axes:
        x0, x1 = sorted(ax.get_xlim()); y0, y1 = sorted(ax.get_ylim())
        for t, v in [(t, t.get_position()[0]) for t in ax.get_xticklabels()] + [(t, t.get_position()[1]) for t in ax.get_yticklabels()]:
            lo, hi = (x0, x1) if t in ax.get_xticklabels() else (y0, y1)
            if not (lo - 1e-9 <= v <= hi + 1e-9): seen.add(id(t))
    for t in fig.findobj(lambda a: hasattr(a, "get_text") and hasattr(a, "get_window_extent")):
        if id(t) in seen: continue
        seen.add(id(t))
        try: s = t.get_text()
        except Exception: continue
        if not s or not t.get_visible(): continue
        b = t.get_window_extent(r)
        if b.width == 0: continue
        key = (s, round(b.x0), round(b.y0))
        if key in seen: continue
        seen.add(key)
        if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > H + 1:
            bad.append(f"off-figure: {s[:40]!r} at ({b.x0:.0f},{b.y0:.0f},{b.x1:.0f},{b.y1:.0f}) of ({W:.0f},{H:.0f})")
        boxes.append((s, b))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            if min(a.x1, b.x1) - max(a.x0, b.x0) > 1 and min(a.y1, b.y1) - max(a.y0, b.y0) > 1:
                bad.append(f"overlap: {boxes[i][0][:30]!r} x {boxes[j][0][:30]!r}")
    return bad
