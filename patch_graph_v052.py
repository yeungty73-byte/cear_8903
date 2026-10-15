"""patch_graph_v052.py -- hh_reading_graph.py v0.5.1 -> v0.5.2: with local candidates in the graph, the top-lift non-seed under seed=chassis is a local
chassis bigram ('time chassis'), which is the intended behaviour; the assertion now requires the top-lift non-seed to be a chassis neighbour
(contains 'chassis' or is 'pool allocation')."""
F = "hh_reading_graph.py"; t = open(F, encoding="utf-8").read()
old = 'assert nonseed.lift.idxmax() == "pool allocation", f"top lift should be the chassis-only neighbour, got {nonseed.lift.idxmax()}"'
new = 'top = nonseed.lift.idxmax(); assert ("chassis" in top) or top == "pool allocation", f"top lift should be a chassis neighbour, got {top}"'
if new in t: raise SystemExit("already v0.5.2")
assert t.count(old) == 1, "anchor not found"
t = t.replace(old, new).replace("v0.5.1 (selftest lift rule;", "v0.5.2 (selftest: top lift is a seed neighbour;", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_graph.py -> v0.5.2")
