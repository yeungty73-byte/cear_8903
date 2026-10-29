'Compatibility entry point for hh_figures_v3.fig_met;one implementation owns fig_met_equivalence output.'
import sys, os, pandas as pd, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import hh_style; hh_style.apply()
IND, RUST, SAGE, ORCH, INK, GREY = '#2B3F7A', '#9C3B1E', '#4A6B3A', '#93286B', '#14141A', '#8C8C86'
WCOL = {'ctrl25': SAGE, 'pre26': IND, 'post26': RUST}
PCOL = {'post26_vs_ctrl25': RUST, 'post26_vs_pre26': RUST, 'pre26_vs_ctrl25': IND}
PMK = {'post26_vs_ctrl25': 'o', 'post26_vs_pre26': 's', 'pre26_vs_ctrl25': 'o'}

def main(out='.'):
    from hh_figures_v3 import fig_met
    return fig_met(out=out)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
