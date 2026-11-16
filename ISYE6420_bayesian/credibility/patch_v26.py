"""patch_v26.py -- run inside ISYE6420_bayesian/credibility. Adds to the Figure 1 cell the numbers that say on which classes the credibility constant decides anything,
and what classes 89 and 125 are (rates by year, weights under each constant, share of the high-rate third)."""
import io, json, sys
ADD = r'''
# [V26] The classes on which the credibility constant decides anything (Klugman 1992, p. 134: far from the mean, moderate exposure), and classes 89 and 125 described.
_b, _q = _lin(_Ks["moment"])[0], _lin(_Ks["M3"])[0]; _pb, _pq = G.p7 * _b[G.hi], G.p7 * _q[G.hi]; _gap = (_pb - G.y) ** 2 / G.p7 - (_pq - G.y) ** 2 / G.p7; _turn = np.abs(_pb - _pq) >= 1
_i89 = int(np.where(G.cls == 89)[0][0]); _i125 = int(np.where(G.cls == 125)[0][0]); _r89 = G.Yij[G.ci == _i89] / G.Pij[G.ci == _i89]; _mom = _lin(_Ks["moment"])[1]
_e3 = M3["th"].mean(0)[G.hi] * G.p7; _eB = eb[G.hi] * G.p7; _hi3 = pd.qcut(M3["th"].mean(0)[G.hi], 3, labels=False) == 2; _t89 = G.cls[G.hi] == 89
FIGNUM["classes"] = dict(n_turn=int(_turn.sum()), gap_turn=float(_gap[_turn].sum()), gap_all=float(_gap.sum()), closer=int((_gap[_turn] > 0).sum()), gap89=float(_gap[_t89].sum()),
    r89=[float(_r89.min()), float(_r89.max())], mult89=float(G.xi[_i89] / _mom), Z89=[float(G.Wv[_i89] / (G.Wv[_i89] + v)) for v in (_Ks["moment"], _Ks["M3"])], W125=float(G.Wv[_i125]),
    Z125=float(G.Wv[_i125] / (G.Wv[_i125] + _Ks["moment"])), high_diff=float(_e3[_hi3].sum() - _eB[_hi3].sum()), high_diff89=float(_e3[_t89].sum() - _eB[_t89].sum()))
dump_numbers(); print("classes whose year-7 count turns on K by a claim or more:", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in FIGNUM["classes"].items()})
'''
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V26]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v26 changes"); sys.exit(0)
idx = [i for i in range(len(cells)) if "[V25]" in get(i)]
if len(idx) != 1: stop("%d cells contain [V25] (run_v25.cmd must have been run first)" % len(idx))
s = get(idx[0])
for name in ("def _lin(", "_Ks = dict(", "def dump_numbers()"):
    if name not in s: stop("%r not found in the Figure 1 cell" % name)
cells[idx[0]]["source"] = (s.rstrip("\n") + "\n" + ADD).splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: Figure 1 cell patched for v26")
