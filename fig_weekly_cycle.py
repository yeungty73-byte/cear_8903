# Delegates to the existing HM53 non-stacked display of unchanged legacy summaries.
# No new refit or posterior claim. Shared print QA precedes file replacement.
import sys, os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, hh_style
def tint(hexcol, t):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5)); return "#%02X%02X%02X" % tuple(int(round(c + (255 - c) * t)) for c in (r, g, b))
def draw(A, E, out='fig_weekly_cycle.pdf'):
    from pathlib import Path
    from hm53_weekly_figure import draw as draw_nonstacked
    A=A.copy(); E=E.copy()
    A['series']=A['series'].astype(str);E['road']=E['road'].astype(str)
    draw_nonstacked(A,E,Path(out))
    return out
def gate(out):
    """F4: the repository hh_style.audit row judged by hh_style.flagged; a sandbox copy without flagged() falls back to the count columns."""
    row = hh_style.audit([out])[0]
    bad = hh_style.flagged(row) if hasattr(hh_style, "flagged") else any(v for k, v in row.items() if k not in ("fig", "w_in", "h_in", "fonts", "text_colours_off_palette", "sans", "cm_or_stix", "parchment"))
    print("VQA:", "FLAGGED" if bad else "clean"); return not bad
if __name__ == "__main__":
    A = pd.read_csv("met/weekly_amplitude_v1_abclean.csv"); E = pd.read_csv("met/weekly_structure_e6_v1.csv"); out = draw(A, E); print("wrote", out)
    if not gate(out): sys.exit(1)
