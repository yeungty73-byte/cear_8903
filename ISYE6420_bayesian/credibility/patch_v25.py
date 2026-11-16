"""patch_v25.py -- run inside ISYE6420_bayesian/credibility. Two changes to the Figure 1 cell of the notebook: Klugman's posterior constant 111.34 is marked on the first row,
and the year-7 error of the linear formula is computed with K free (with and without class 89), so that the report can say what "smoothed too much" means on these data."""
import io, json, sys
ADD = r'''
# [V25] How much is "too much" shrinkage? The linear formula with K free, scored on year 7; and Klugman's posterior constant (1992, p. 126) for Figure 1.
def _lin(Kv):
    Z = G.Wv / (G.Wv + Kv); m = (Z * G.xi).sum() / Z.sum(); return Z * G.xi + (1 - Z) * m, m
def _err(Kv, keep=None):
    e = (G.p7 * _lin(Kv)[0][G.hi] - G.y) ** 2 / G.p7; return float(e.sum() if keep is None else e[keep].sum())
def _slope(Kv):
    r, m = _lin(Kv); x = r[G.hi] - m; return float((G.p7 * x * (G.y / G.p7 - m)).sum() / (G.p7 * x * x).sum())   # 1 = year-7 rates as far from the mean as predicted; above 1 = further
_no89 = G.cls[G.hi] != 89; _Ks = dict(M1=float(K1.mean()), M3=float(K3.mean()), klugman=111.34, moment=float(K0)); _grid = np.exp(np.linspace(0, np.log(3000), 600)); _e = np.array([_err(v) for v in _grid])
FIGNUM["toomuch"] = dict(K=_Ks, err={n: _err(v) for n, v in _Ks.items()}, err_no89={n: _err(v, _no89) for n, v in _Ks.items()}, slope={n: _slope(v) for n, v in _Ks.items()},
                         K_best=float(_grid[_e.argmin()]), err_best=float(_e.min()), rising=bool(np.all(np.diff(_e[_grid >= _Ks["M1"]]) > 0)))
print("linear formula with K free, year-7 error:", {n: (round(_Ks[n], 1), round(v, 2)) for n, v in FIGNUM["toomuch"]["err"].items()}, "| without class 89:", {n: round(v, 2) for n, v in FIGNUM["toomuch"]["err_no89"].items()})
print("   slope of year-7 rates on predictions:", {n: round(v, 3) for n, v in FIGNUM["toomuch"]["slope"].items()}, "| error is least at K = %.0f (%.2f) and rises with K from the M1 constant upward: %s" % (FIGNUM["toomuch"]["K_best"], FIGNUM["toomuch"]["err_best"], FIGNUM["toomuch"]["rising"]))
'''
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V25]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v25 changes"); sys.exit(0)
idx = [i for i in range(len(cells)) if "[FIG1-V20]" in get(i)]
if len(idx) != 1: stop("%d cells contain [FIG1-V20]" % len(idx))
s = get(idx[0]); old = 'ax.plot([K0], [0], "D", color=INK, ms=4);'
if s.count(old) != 1 or "def dump_numbers()" not in s: stop("Figure 1 cell is not in its v20 form")
s = s.replace(old, old + ' ax.plot([111.34], [0], "^", mfc=WHITE, mec=INK, mew=.9, ms=4.5);').rstrip("\n") + "\n" + ADD
cells[idx[0]]["source"] = s.splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: Figure 1 cell patched for v25")
