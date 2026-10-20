r"""patch_graph_v055b.py -- 2026-10-20 CEAR v1.0.32 (turn 3). Re-issue of patch_graph_v055 for a CRLF working copy (the git pull warned
"CRLF will be replaced by LF" on hh_reading_graph.py, and the LF anchor of v055 was not found). Same change: a seed or --terms phrase is never
dropped as a template clique; only the unprotected members of the clique are dropped. Witness that the patch is needed: graph_selftest_v055_stdout.txt
(the seeded run still dropped 'pool;allocation;chassis pool;pool allocation' and 'time;turn;turn time', so v0.5.4 was still in force).
Run: python patch_graph_v055b.py && python hh_reading_graph.py --selftest
"""
import re
p = "hh_reading_graph.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "prot = [t for t in g if V.get(t) in" in s: raise SystemExit("already at v0.5.5; nothing to do")
old = '        if len(g) >= 3: boiler.append(";".join(g)); continue\n        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]'
new = ('        if len(g) >= 3:\n'
       '            prot = [t for t in g if V.get(t) in ("seed", "given")]\n'
       '            if not prot: boiler.append(";".join(g)); continue\n'
       '            boiler.append(";".join(t for t in g if t not in prot) + " (kept: " + ";".join(prot) + ")"); g = sorted(prot, key=lambda t: (len(t), t))\n'
       '            if len(g) == 1: S2[g[0]] = S[g[0]]; kind[g[0]] = V[g[0]]; continue\n'
       '        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]')
if old not in s:
    m = re.search(r"\n( *)if len\(g\) >= 3: boiler\.append\(.*?\n( *)keep = g\[0\].*?\n", s)
    raise SystemExit("anchor not found; the two lines near 'if len(g) >= 3' are:\n" + (m.group(0) if m else "(no match either)"))
s = s.replace(old, new).replace("hh_reading_graph.py v0.5.4", "hh_reading_graph.py v0.5.5 (seed/given phrases exempt from the template-clique drop; v0.5.4", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print(f"patched -> v0.5.5 (line endings kept as {'CRLF' if eol == chr(13)+chr(10) else 'LF'})")
