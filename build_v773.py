"""build_v773.py -- apply build_v773_edits.json to hh_preliminary_analysis.tex v7.72 -> v7.73 (CEAR v1.0.13, 2026-10-10).
Every edit is an exact-anchor replacement asserted to occur exactly once; the build aborts on any mismatch. Edit set derived by
line-block diff of the QA'd v7.73 against v7.72, so the build is byte-reproducible by construction.
Usage: python build_v773.py hh_preliminary_analysis.tex   (in place; writes a .v772.bak first)
"""
import json, shutil, sys
src = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(src, encoding="utf8").read()
assert "prelim v7.72" in t, "input is not v7.72"
shutil.copy(src, src + ".v772.bak")
for e in json.load(open("build_v773_edits.json", encoding="utf8")):
    n = t.count(e["anchor"]); assert n == e["count"], (n, e["anchor"][:80])
    t = t.replace(e["anchor"], e["new"])
open(src, "w", encoding="utf8").write(t)
print("v7.73 written:", len(t), "chars")
