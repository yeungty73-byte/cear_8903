"""patch_align_v012.py -- hh_diurnal_align.py v0.1.1 -> v0.1.2 (2026-10-15). The port predicate columns are fromport_ogeecheeton / _hudson /
_woodville; the search required a name starting with `port'. v0.1.2 matches any column containing `port' and the receptor's long name.
Content-anchored; refuses to run twice."""
import sys
F = "hh_diurnal_align.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.2" in t: sys.exit("already v0.1.2 -- nothing done")
A1 = 'pcol = next((c for c in g.columns if c.lower().startswith("port") and (s in c.lower() or {"og": "ogeechee", "hh": "hudson", "wv": "woodville"}[s] in c.lower())), None)'
A2 = 'hh_diurnal_align.py v0.1.1 ('
for a in (A1, A2): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, 'pcol = next((c for c in g.columns if "port" in c.lower() and ({"og": "ogeechee", "hh": "hudson", "wv": "woodville"}[s] in c.lower() or c.lower().endswith("_" + s))), None)')
t = t.replace(A2, 'hh_diurnal_align.py v0.1.2 (fromport_* predicate found) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_diurnal_align.py -> v0.1.2")
