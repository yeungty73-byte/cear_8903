"""hh_figures_v2_run.py v0.2 -- shim. hh_figures_v2.py v0.2 applies hh_style itself; this file only prints the rc audit and delegates.
Usage: python hh_figures_v2_run.py [placebo|trend|split|all]
"""
import sys, runpy, hh_style; hh_style.rc_audit()
sys.argv = ['hh_figures_v2.py'] + sys.argv[1:]; runpy.run_path('hh_figures_v2.py', run_name='__main__')
