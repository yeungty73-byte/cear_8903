"""patch_v19.py -- run inside ISYE6420_bayesian/credibility. Makes Figures 1 and 2 shorter (to bring the report back to 9 pages). Safe to run twice."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"; nb = json.load(io.open(NB, encoding="utf-8")); n = 0
for c in nb["cells"]:
    if c["cell_type"] != "code": continue
    s = "".join(c["source"])
    for head, old, new in (("# How well determined", "figsize=(7.2, 2.5)", "figsize=(7.2, 2.2)"), ("# Shrinkage and test-year intervals", "figsize=(7.2, 3.1)", "figsize=(7.2, 2.6)")):
        if s.startswith(head):
            if old in s: c["source"] = s.replace(old, new); n += 1
            elif new in s: n += 1
if n != 2: sys.exit("ABORT: found %d of the 2 figure cells" % n)
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1); print("OK: figure heights set")
