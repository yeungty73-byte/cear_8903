# patch_graph_v056.py -- 2026-10-20 CEAR v1.0.32 (turn 11). hh_reading_graph v0.5.5 -> v0.5.6. Witness graph_mcd86a_stdout.txt: the clique
# filter printed "(kept: nais;status;class a;transceiver;vessel type;navigation status;speed over ground)" and the node table then held only
# 'nais' -- v0.5.5 kept the protected list but fell through to the twin-merge branch, which keeps g[0] and merges or drops the rest, so six
# protected seeds vanished and the radius reported "seeds absent". v0.5.6 rule: when two or more protected phrases sit in one clique, each
# survives as its own node (no merge, no drop); the unprotected members are still dropped and listed.
# Run: python patch_graph_v056.py && python hh_reading_graph.py --selftest
p = "hh_reading_graph.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "v0.5.6" in s: raise SystemExit("already at v0.5.6; nothing to do")
old = "            if len(g) == 1: S2[g[0]] = S[g[0]]; kind[g[0]] = V[g[0]]; continue\n"
new = "            for t in g: S2[t] = S[t]; kind[t] = V[t]\n            continue\n"
if old not in s: raise SystemExit("anchor not found (is v0.5.5 applied?)")
s = s.replace(old, new, 1).replace("hh_reading_graph.py v0.5.5", "hh_reading_graph.py v0.5.6 (protected clique members each survive; v0.5.5", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> v0.5.6")
