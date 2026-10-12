"""hh_style.py v0.1 -- 2026-10-11 CEAR v1.0.17. The one figure style for the repository (Palette 20 Denim, hh_figures.py v3.8).
Why this file exists: hh_figures.py v3.8 pins figure.facecolor and axes.facecolor to white and the grid to the denim wash (DDE3F2),
but hh_figures_v2.py v0.1.2 and hh_fig_met_equivalence.py v0.1 set only font and edge colours and so inherit whatever the environment's
matplotlibrc or a previously imported style sets -- which is how the v2 figures came out on a parchment ground. Every figure script now
imports this module first (directly or through its _run wrapper), so the ground is white, the grid is the wash, the text is ink, and
the PNG is 300 dpi, whatever the machine. apply() returns the rc keys it changed; audit() prints the rc file in effect and any
facecolor that is not white, so an override can be named rather than guessed.
Usage: import hh_style; hh_style.apply()      python hh_style.py  (audit only)
"""
import matplotlib
WHITE, INK, PARCH = "#FFFFFF", "#14141A", "#DDE3F2"
NAVY, RUST, SAGE, ORCHID, TEAL, GREY = "#2B3F7A", "#9C3B1E", "#4A6B3A", "#93286B", "#0A6458", "#8C8C86"
RC = {"figure.facecolor": WHITE, "axes.facecolor": WHITE, "savefig.facecolor": WHITE, "savefig.edgecolor": WHITE,
      "legend.facecolor": WHITE, "figure.edgecolor": WHITE, "savefig.transparent": False,
      "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif", "font.size": 7.5,
      "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
      "axes.titlesize": 8, "axes.titleweight": "bold", "axes.titlecolor": NAVY,
      "axes.grid": True, "grid.color": PARCH, "grid.linewidth": 0.9, "axes.axisbelow": True,
      "legend.frameon": False, "legend.fontsize": 7, "pdf.fonttype": 42, "savefig.dpi": 300,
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
