"""fix_pymc_cell_v15.py -- run inside ISYE6420_bayesian/credibility. Makes the PyMC cell read the posterior in a way that works with ArviZ 1.x (DataTree) and with older ArviZ."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"; nb = json.load(io.open(NB, encoding="utf-8")); n = 0
A = '_po = idata_pm.posterior.stack(s=("chain", "draw")); _th = _po["theta"].values.T; _dl = _po["delta"].values'
B = '_g = lambda v: np.asarray(idata_pm.posterior[v].values); _th = _g("theta").reshape(-1, int(G.k)); _dl = _g("delta").reshape(-1)'
for c in nb["cells"]:
    s = "".join(c["source"])
    if s.startswith("# PYMC-CROSSCHECK"):
        if A in s: s = s.replace(A, B).replace('np.median(_po["K"].values)', 'np.median(_g("K"))'); c["source"] = s; n += 1
        elif B in s: n += 1
if n != 1: sys.exit("ABORT: PyMC cell not found exactly once")
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1); print("OK: PyMC cell patched")
