r"""patch_radius_v011.py -- 2026-10-20 CEAR v1.0.32 (turn 5). hh_reading_radius v0.1 -> v0.1.1 after the first real runs (ais86c, ipr86a).
Witnesses. ais86c: seeds given to the graph were seven, the radius header lists four -- 'at anchor' had been merged into its twin 'anchor',
'pollutant standard' and 'sample duration' likewise, and the radius tool took kind == 'seed' from the nodes table, where the twin survivor
carries the survivor's kind. ipr86a: 'port call' merged into 'call'; and the radius set admitted 'been', 'identified' (kind local, lift 1.5)
because they sit in the one paragraph that holds the seed -- co-location in a two-paragraph corpus is not association.
R6 seeds are resolved through the twin column (a seed that survives only as a twin of another phrase is replaced by the survivor), and
   seeds absent from the nodes are printed, never silently dropped.
R7 a phrase of kind 'local' enters the radius only if grep_ok is true (df below the cap and at least three sentences) and it is not in the
   auxiliary stoplist STOP2 (been, being, has, have, had, were, also, within, during, total, number, file, data, dataset, million).
Run: python patch_radius_v011.py && python hh_reading_radius.py --selftest
"""
p = "hh_reading_radius.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "STOP2" in s: raise SystemExit("already at v0.1.1; nothing to do")
a1 = "import numpy as np, pandas as pd\n"
b1 = a1 + 'STOP2 = set("been being has have had were also within during total number file data dataset million".split())  # R7\n'
a2 = '    N = N.copy(); N["dist"] = N.phrase.map(lambda p: dist.get(p, np.inf)); N["in_radius"] = (N.dist <= R) & ((N.lift >= minlift) | N.phrase.isin(seeds))\n'
b2 = ('    N = N.copy(); N["dist"] = N.phrase.map(lambda p: dist.get(p, np.inf)); N["in_radius"] = (N.dist <= R) & ((N.lift >= minlift) | N.phrase.isin(seeds))\n'
      '    if "kind" in N: N["in_radius"] &= ~(N.kind.eq("local") & (~N.get("grep_ok", True).astype(bool) | N.phrase.isin(STOP2)))  # R7\n')
a3 = '        if not seeds: seeds = list(N[N.kind == "seed"].phrase)\n'
b3 = ('        if not seeds: seeds = list(N[N.kind == "seed"].phrase)\n'
      '        tw = {str(t): ph for ph, t in zip(N.phrase, N.twin.fillna("")) if str(t)}; seeds = [tw.get(x, x) for x in seeds]  # R6\n'
      '        gone = [x for x in seeds if x not in set(N.phrase)]\n'
      '        if gone: print("R6: seeds absent from the nodes table (not in the text, or dropped by the graph):", gone)\n'
      '        seeds = [x for x in seeds if x in set(N.phrase)]\n')
for a in (a1, a2, a3):
    if a not in s: raise SystemExit("anchor not found: " + a[:60])
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace(a3, b3, 1).replace("hh_reading_radius.py v0.1 --", "hh_reading_radius.py v0.1.1 (R6 twin-resolved seeds, R7 local filter) -- v0.1 --", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_reading_radius v0.1.1")
