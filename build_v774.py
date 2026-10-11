"""build_v774.py -- apply build_v774_edits.json to hh_preliminary_analysis.tex v7.73 -> v7.74 (exact-anchor replacements, each asserted once)."""
import json, sys
src = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(src, encoding="utf-8").read(); n0 = len(t)
for e in json.load(open("build_v774_edits.json", encoding="utf-8")):
    assert t.count(e["old"]) == 1, e["old"][:80]
    t = t.replace(e["old"], e["new"], 1)
open(src, "w", encoding="utf-8", newline="\n").write(t); print(f"v7.73 {n0} -> v7.74 {len(t)} chars")
