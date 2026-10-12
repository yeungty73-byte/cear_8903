"""hh_figures_v2_run.py v0.1 -- 2026-10-11 CEAR v1.0.17. Runs hh_figures_v2.py under hh_style (white ground, denim-wash grid, 300 dpi).
hh_figures_v2.py itself is unchanged (v0.1.2); its rcParams.update touches only font and edge keys, so the style pinned here stands.
Usage: python hh_figures_v2_run.py [placebo|trend|split|all]
"""
import sys, hh_style; hh_style.audit()
import hh_figures_v2 as F
what = sys.argv[1] if len(sys.argv) > 1 else "all"
if what in ("placebo", "all"): F.fig_placebo_grid()
if what in ("trend", "all"): F.fig_port_trend()
if what in ("split", "all"): F.fig_source_split()
