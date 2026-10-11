"""build_v775.py -- derive hh_preliminary_analysis.tex v7.75 from v7.74 (284,719 B) by the asserted edit set in build_v775_edits.json.
Usage: python build_v775.py hh_preliminary_analysis.tex   (reads the v7.74 file in place, writes v7.75 over it; asserts each anchor occurs exactly once)."""
import json, sys
p = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"; t = open(p, encoding="utf-8").read(); n0 = len(t)
for e in json.load(open("build_v775_edits.json", encoding="utf-8")):
    c = t.count(e["old"]); assert c == e["count"], (c, e["old"][:80]); t = t.replace(e["old"], e["new"])
open(p, "w", encoding="utf-8", newline="\n").write(t); print(f"v7.74 {n0} -> v7.75 {len(t)} chars")
