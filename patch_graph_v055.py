r"""patch_graph_v055.py -- 2026-10-20 CEAR v1.0.32. hh_reading_graph v0.5.4 -> v0.5.5: a seed or --terms phrase is never dropped as a
template clique. Witness (graph_ais86b_stdout.txt and its ais86a predecessor): the seed 'navigational status' and the given phrase 'speed over
ground' were dropped because each co-occurs only with its own component words (status; navigational), which the >= 3 never-apart rule treats
as boilerplate. v0.5.5 keeps the protected phrase and drops only the unprotected members of the clique.
v1.0.32 turn 3: idempotent (TL's 09:30 run hit 'anchor not found' because another session had already applied the patch; that is the
'already' case, not a failure). Run: python patch_graph_v055.py && python hh_reading_graph.py --selftest
"""
import re
p = "hh_reading_graph.py"; s = open(p, encoding="utf-8").read()
old = """        if len(g) >= 3: boiler.append(";".join(g)); continue
        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]"""
new = """        if len(g) >= 3:
            prot = [t for t in g if V.get(t) in ("seed", "given")]
            if not prot: boiler.append(";".join(g)); continue
            boiler.append(";".join(t for t in g if t not in prot) + " (kept: " + ";".join(prot) + ")"); g = sorted(prot, key=lambda t: (len(t), t))
            if len(g) == 1: S2[g[0]] = S[g[0]]; kind[g[0]] = V[g[0]]; continue
        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]"""
if new in s: print("already v0.5.5"); raise SystemExit
assert old in s, "anchor not found and v0.5.5 block absent: inspect merge_twins_and_strip by hand"
s = s.replace(old, new).replace("hh_reading_graph.py v0.5.4", "hh_reading_graph.py v0.5.5 (seed/given phrases exempt from the template-clique drop; v0.5.4", 1)
open(p, "w", encoding="utf-8").write(s); print("patched -> v0.5.5")
