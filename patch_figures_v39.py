r"""patch_figures_v39.py -- 2026-10-14 CEAR v1.0.22: hh_figures.py v3.8 -> v3.9, stylometry only (content changes are FIGURE_PROGRAMME_v4).
(1) rc: hh_style.apply() replaces the private rcParams.update; the module keeps only its layout pins (autolayout, dpi, pads).
(2) VQA: hh_style.audit() runs on the written PDF inside save(), so fig_rose/field/ladder/dlm are held to the same word-box QA as Figs 6-18.
(3) The rose note wall becomes its symbols. Anchored on three v3.8 strings; refuses v3.9.
"""
P = "hh_figures.py"; t = open(P, encoding="utf-8").read()
assert "hh_figures.py v3.8" in t and "import hh_style" not in t, "input is not hh_figures.py v3.8"
A2 = 'plt.rcParams.update({"figure.constrained_layout.use": False, "font.family": "DejaVu Serif", "font.size": FS, "axes.edgecolor": INK, "axes.labelcolor": INK,'
i = t.find(A2); assert i > 0, "rc block not found"
j = t.find("})", i) + 2
t = t[:i] + 'import hh_style; hh_style.apply()  # v3.9: one rc for every figure\nplt.rcParams.update({"figure.autolayout": False, "figure.dpi": 100, "font.size": FS})' + t[j:]
A3 = '    fig.savefig(D + name + ".pdf"); fig.savefig(D + name + ".png", dpi=300); plt.close(fig); print("wrote", name); return True'
assert t.count(A3) == 1, "save() line not found once"
t = t.replace(A3, '    fig.savefig(D + name + ".pdf"); fig.savefig(D + name + ".png", dpi=300); plt.close(fig); print("wrote", name)\n    import hh_style; hh_style.audit([D + name + ".pdf"]); return True')
A4 = 'Bars: mean PM$_{2.5}$ anomaly (\\u00b5g m$^{-3}$) by 30\\u00b0 sector the wind blows from; rust above the seasonal mean, indigo below; ring = 1 \\u00b5g m$^{-3}$. Orchid wedge: port sector, \\u00b130\\u00b0 about the bearing to the terminal. Measured now.'
assert t.count(A4) == 1, "rose note not found once"
t = t.replace(A4, 'bars $\\\\bar a_s(\\\\theta)$ by $30^\\\\circ$ sector (from), rust $>0$, indigo $<0$; ring $=1\\\\,\\\\mu$g m$^{-3}$; wedge $\\\\mathrm{Port}_s=\\\\{\\\\theta:|\\\\theta-\\\\beta_{sP}|\\\\le30^\\\\circ\\\\}$')
t = t.replace("hh_figures.py v3.8", "hh_figures.py v3.9 (v3.8 + hh_style rc, pdf audit, symbolic rose note; 2026-10-14)", 1)
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_figures.py -> v3.9")
