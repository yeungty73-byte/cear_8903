"""patch_graph_v051.py -- hh_reading_graph.py v0.5 -> v0.5.1: the v0.4 selftest compared the seeded run's PageRank of 'chassis' with the unseeded run's,
but v0.5 adds local candidates only when seeded, so the two graphs differ and the 2x rule no longer applies across runs; the test is now the lift
within the seeded run (chassis lift > 2), which is what the seed must achieve."""
F = "hh_reading_graph.py"; t = open(F, encoding="utf-8").read()
old = 'assert N2.loc["chassis", "pagerank"] > 2 * N.loc["chassis", "pagerank"], "seeded PageRank did not lift the seed"'
new = 'assert N2.loc["chassis", "lift"] > 2, "seeded PageRank did not lift the seed (lift <= 2 within the seeded run)"'
if new in t: raise SystemExit("already v0.5.1")
assert t.count(old) == 1, "anchor not found"
t = t.replace(old, new).replace("hh_reading_graph.py v0.5 (", "hh_reading_graph.py v0.5.1 (selftest lift rule; ", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_graph.py -> v0.5.1")
