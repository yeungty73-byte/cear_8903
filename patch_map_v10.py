r"""patch_map_v10.py -- 2026-10-14 CEAR v1.0.22: hh_map.py v9 -> v10. Stylometry: the map now takes its rc from hh_style.apply() like every
other figure (DejaVu Serif, pinned text/tick colours, Palette 20 Denim), keeping only the map-specific layout pads and its larger label
sizes (FS 8.5, FL 10 on an 11 x 7.6 in canvas). Colour analysis of v9 is preserved, not undone: the four hue constants were already the
palette hexes under other names (TEAL=#2B3F7A is hh_style.NAVY, CRIM=#9C3B1E RUST, EMER=#4A6B3A SAGE, AMBER=#93286B ORCHID), so they are now
bound to hh_style by name and the lighter corridor tint AMBER_L (#D9A93A, contrast-measured on the veiled imagery) stays as the one map-only
colour. The pdf audit of hh_style runs after the save, so the map is held to the same word-box QA as the rest. Anchored on three v9 lines.
"""
P = "hh_map.py"; t = open(P, encoding="utf-8").read()
A1 = 'INK, TEAL, CRIM, EMER, AMBER, AMBER_L, PARCH, GREY = "#14141A", "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#D9A93A", "#DDE3F2", "#8C8C86"'
A2 = ('plt.rcParams["figure.autolayout"] = False; plt.rcParams["figure.dpi"] = 100\n'
      'plt.rcParams.update({"figure.constrained_layout.use": False, "font.family": "DejaVu Sans", "font.size": FS, "text.color": INK, "axes.edgecolor": INK,\n'
      '    "axes.labelpad": 4, "xtick.major.pad": 3, "ytick.major.pad": 3, "axes.titlepad": 6, "figure.facecolor": "white", "pdf.fonttype": 42, "mathtext.fontset": "dejavusans"})')
A3 = '    fig.savefig(D + out + ".pdf"); fig.savefig(D + out + ".png", dpi=250); print(f"wrote {out} | basemap:", got or "none", "| roads:", list(roads) if roads else "none", f"| QA violations: {n}")'
for a in (A1, A2, A3): assert t.count(a) == 1, f"anchor not found once: {a[:60]!r}"
assert "hh_map.py v9" in t and "import hh_style" not in t
t = t.replace(A1, 'import hh_style\nINK, TEAL, CRIM, EMER, AMBER, PARCH, GREY = hh_style.INK, hh_style.NAVY, hh_style.RUST, hh_style.SAGE, hh_style.ORCHID, hh_style.PARCH, hh_style.GREY\nAMBER_L = "#D9A93A"  # corridor tint, contrast-measured on the veiled imagery (v9 docstring); the one map-only colour')
t = t.replace(A2, 'hh_style.apply()  # v10: one rc for every figure; the map keeps only its pads and sizes\nplt.rcParams.update({"figure.autolayout": False, "figure.dpi": 100, "font.size": FS, "axes.labelpad": 4, "xtick.major.pad": 3, "ytick.major.pad": 3, "axes.titlepad": 6, "axes.grid": False})')
t = t.replace(A3, A3 + '\n    hh_style.audit([D + out + ".pdf"])')
t = t.replace("hh_map.py v9 --", "hh_map.py v10 (v9 + hh_style rc; 2026-10-14) --", 1)
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_map.py -> v10: hh_style rc, palette bound by name, pdf audit after save")
