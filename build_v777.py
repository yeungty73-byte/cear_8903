"""build_v777.py -- derive hh_preliminary_analysis.tex v7.77 from v7.76 (298,695 B) by the asserted edit set in build_v777_edits.json.
Usage: python build_v777.py hh_preliminary_analysis.tex   (reads the v7.76 file in place, writes v7.77 over it; asserts each anchor occurs exactly once)."""
import json, sys
p = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"; t = open(p, encoding="utf-8").read(); n0 = len(t)
for e in json.load(open("build_v777_edits.json", encoding="utf-8")):
    c = t.count(e["old"]); assert c == e["count"], (c, e["old"][:80]); t = t.replace(e["old"], e["new"])
open(p, "w", encoding="utf-8", newline="\n").write(t); print(f"v7.76 {n0} -> v7.77 {len(t)} chars")
