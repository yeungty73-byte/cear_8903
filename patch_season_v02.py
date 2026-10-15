"""patch_season_v02.py -- hh_tada_season.py v0.1.2 -> v0.2: beside each weekly-block interval (ctrl25, post26) writes the AR(1) effective-n
t interval (columns ctrl25_ar1lo/hi, post26_ar1lo/hi) from hh_ar1_interval.ar1_ci; same-line edit, indentation untouched. Refuses to run twice."""
F = "hh_tada_season.py"; t = open(F, encoding="utf-8").read()
if "ar1_ci" in t: raise SystemExit("already v0.2 -- nothing done")
old = 'if w in ("ctrl25", "post26"): r[w + "_lo"], r[w + "_hi"] = boot(x, rng)'
assert t.count(old) == 1, "anchor not found once"
t = t.replace(old, old + '; r[w + "_ar1lo"], r[w + "_ar1hi"] = (tuple(round(v, 0) for v in ar1_ci(x.values)) if len(x) >= 5 else (np.nan, np.nan))')
imp = "import sys, os, glob, numpy as np, pandas as pd"; assert t.count(imp) == 1
t = t.replace(imp, imp + "\nfrom hh_ar1_interval import ar1_ci  # v0.2: interval of record beside the weekly-block one", 1)
t = t.replace("hh_tada_season.py v0.1.2 --", "hh_tada_season.py v0.2 (ar1 interval columns) --", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_tada_season.py -> v0.2 (ar1lo/ar1hi columns beside the block intervals)")
