"""hh_fig_met_equivalence_run.py v0.1 -- 2026-10-11 CEAR v1.0.17. Runs hh_fig_met_equivalence.py v0.1 under hh_style.
Usage: python hh_fig_met_equivalence_run.py [outdir]
"""
import sys, hh_style; hh_style.audit()
import hh_fig_met_equivalence as M
M.main(sys.argv[1] if len(sys.argv) > 1 else ".")
