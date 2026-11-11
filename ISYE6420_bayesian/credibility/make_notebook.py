"""make_notebook.py -- run inside ISYE6420_bayesian/credibility. Writes ISYE6420_credibility_project.ipynb, which reruns the analysis and redraws the three
figures from klugman1992_dataset2_wc_frequency.csv. Each script in this folder becomes one code cell; outputs go to nb_out/ so the report's figs/ are untouched."""
import io, json, os, sys
need = ["credibility_ds2_figs.py", "credibility_ds2_depth.py", "credibility_ds2_addendum.py", "credibility_ds2.py", "klugman1992_dataset2_wc_frequency.csv"]
miss = [f for f in need if not os.path.exists(f)]
if miss: sys.exit("ABORT, nothing written: missing " + ", ".join(miss))
src = lambda f: io.open(f, encoding="utf-8").read().replace("\r\n", "\n")
md = lambda s: {"cell_type": "markdown", "metadata": {}, "source": s}
code = lambda s: {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s}
setup = ('import os, sys\nCSV = "klugman1992_dataset2_wc_frequency.csv"\nOUT = "nb_out"\nos.makedirs(OUT, exist_ok=True)\n'
         'for p in (".", os.path.join("..", "..")):\n    if os.path.exists(os.path.join(p, "hh_style.py")) and os.path.abspath(p) not in sys.path: sys.path.insert(0, os.path.abspath(p))\n'
         'print("data:", CSV, "| outputs:", OUT)')
cells = [md("# How Much Credibility?\n\nISYE 6420 course project, Fall 2026. Timothy Leung, gtID 904150400.\n\nThis notebook reruns every analysis in the report and redraws its three figures from the data file "
            "`klugman1992_dataset2_wc_frequency.csv` (Klugman 1992, Data Set 2: 133 classes by 7 years; columns `cl`, `yr`, `payroll`, `claims`). "
            "Requirements: numpy, pandas, scipy, matplotlib; `pdfplumber` and `hh_style.py` are needed only for the house-style figure audit. Total run time is about ten minutes."),
         code(setup),
         md("## 1. Baseline, M1, M2, S96: estimates, scores and the shrinkage figure\n\nSource: `credibility_ds2.py`. The script was written to transcribe the data from the book; here it reads the CSV instead."),
         code('import pandas as pd\n_ns = {"__name__": "credibility_ds2_nb"}\ntry:\n    exec(compile(open("credibility_ds2.py", encoding="utf-8").read(), "credibility_ds2.py", "exec"), _ns)\n'
              '    _ns["build"] = lambda _pdf: pd.read_csv(CSV)\n    _ns["main"](CSV, OUT)\nexcept Exception as ex:\n    print("section 1 not run:", type(ex).__name__, ex)'),
         md("## 2. M3, credibility constants, portfolio total, deletion of one cell\n\nSource: `credibility_ds2_addendum.py`."),
         code('sys.argv = ["credibility_ds2_addendum.py", CSV]\n' + src("credibility_ds2_addendum.py")),
         md("## 3. Score tests, influence on the moment estimate, trimming, posterior predictive checks, cross-subsidy\n\nSource: `credibility_ds2_depth.py`."),
         code('sys.argv = ["credibility_ds2_depth.py", CSV]\n' + src("credibility_ds2_depth.py")),
         md("## 4. Calibration figure and bootstrap figure\n\nSource: `credibility_ds2_figs.py`. The PDFs are written to `nb_out/`."),
         code('sys.argv = ["credibility_ds2_figs.py", CSV, OUT]\n' + src("credibility_ds2_figs.py")),
         code('print(sorted(os.listdir(OUT)))')]
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 4}
io.open("ISYE6420_credibility_project.ipynb", "w", encoding="utf-8", newline="\n").write(json.dumps(nb, indent=1))
print("OK: ISYE6420_credibility_project.ipynb written (%d cells)" % len(cells))
