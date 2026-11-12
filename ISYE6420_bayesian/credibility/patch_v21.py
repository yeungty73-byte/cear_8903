"""patch_v21.py -- run inside ISYE6420_bayesian/credibility. Three changes to the Figure 2 cell of the notebook: the panel names move to the empty lower right corner,
the titles of A and B are set at one height, and the retained row of B is printed in ink."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("FIG2-V21" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v21 changes"); sys.exit(0)
idx = [i for i in range(len(cells)) if "FIG2-V20" in get(i)]
if len(idx) != 1: stop("%d cells contain FIG2-V20 (run_v20.cmd must have been run first)" % len(idx))
s = get(idx[0])
for old, new in (("[FIG2-V20:", "[FIG2-V21:"),
                 ('a_.text(.05, .93, nm_, transform=a_.transAxes, ha="left", va="top", fontweight="bold"', 'a_.text(.95, .06, nm_, transform=a_.transAxes, ha="right", va="bottom", fontweight="bold"'),
                 ('color=SLATE if ok_ else INK, fontweight="normal" if ok_ else "bold")', 'color=INK, fontweight="normal" if ok_ else "bold")'),
                 ('axB.set_title("B. Misses of the 90% interval")', 'fig.text(.7225, .955, "B. Misses of the 90% interval", ha="center", va="center", fontsize=9, fontweight="bold", color=NAVY)')):
    if s.count(old) != 1: stop("expected one %r, found %d" % (old[:50], s.count(old)))
    s = s.replace(old, new)
cells[idx[0]]["source"] = s.splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: Figure 2 cell patched for v21")
