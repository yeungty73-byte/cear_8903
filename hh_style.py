"""hh_style.py v0.1 -- 2026-10-11 CEAR v1.0.17. The one figure style for the repository = hh_figures.py v3.8's rc block (Palette 20 Denim).
apply() pins: white page and axes, denim-wash grid DDE3F2, DejaVu Serif, ink text, navy bold titles, legend frameless, 300-dpi PNG.
audit() names the matplotlibrc in effect and any non-white facecolor it had to override (the parchment ground came from such a file).
Usage: import hh_style; hh_style.apply()      python hh_style.py  (audit only)
"""
import matplotlib
WHITE, INK, PARCH = "#FFFFFF", "#14141A", "#DDE3F2"
NAVY, RUST, SAGE, ORCHID, TEAL, GREY = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#0A6458", "#8C8C86"
RC = {"figure.facecolor": WHITE, "axes.facecolor": WHITE, "savefig.facecolor": WHITE, "savefig.edgecolor": WHITE,
      "legend.facecolor": WHITE, "figure.edgecolor": WHITE, "savefig.transparent": False,
      "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif", "font.size": 7.5,
      "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
      "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": NAVY, "axes.titlepad": 6,
      "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True,
      "legend.frameon": False, "legend.fontsize": 7.5, "pdf.fonttype": 42, "savefig.dpi": 300,
      "figure.autolayout": False, "figure.constrained_layout.use": False}
def apply():
    import matplotlib.pyplot as plt
    plt.rcdefaults(); changed = {}
    for k, v in RC.items():
        if plt.rcParams.get(k) != v: changed[k] = (plt.rcParams.get(k), v); plt.rcParams[k] = v
    return changed
def audit():
    import matplotlib.pyplot as plt
    print("matplotlibrc in effect:", matplotlib.matplotlib_fname())
    bad = {k: plt.rcParams[k] for k in ("figure.facecolor", "axes.facecolor", "savefig.facecolor") if str(plt.rcParams[k]).lower() not in ("white", "#ffffff", "w", "1.0", "(1.0, 1.0, 1.0, 1.0)")}
    print("non-white facecolors before apply():", bad or "none")
    ch = apply(); print("keys changed by apply():", sorted(ch))
if __name__ == "__main__":
    audit()
