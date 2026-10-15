"""patch_graph_v053.py -- hh_reading_graph.py v0.5.2 -> v0.5.3: with local candidates, 'pool allocation' merges into the pool/allocation template clique and is
dropped, so the demotion assertion keyed on it raises KeyError; the assertion now reads: 'diesel' has lift < 1 and some non-seed node has lift > 1.2."""
F = "hh_reading_graph.py"; t = open(F, encoding="utf-8").read()
old = 'assert N2.loc["diesel", "lift"] < 1.0 and N2.loc["pool allocation", "lift"] > 1.2, "lift did not demote the ubiquitous word"'
new = 'assert N2.loc["diesel", "lift"] < 1.0 and nonseed.lift.max() > 1.2, "lift did not demote the ubiquitous word or lift any neighbour"'
if new in t: raise SystemExit("already v0.5.3")
assert t.count(old) == 1, "anchor not found"
t = t.replace(old, new).replace("v0.5.2 (selftest: top lift is a seed neighbour;", "v0.5.3 (selftest tolerant of clique merges;", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_graph.py -> v0.5.3")
