"""patch_v34.py -- run inside ISYE6420_bayesian/credibility. Figure 3 only: the tick label "1" is printed under the last panel alone, so that it no longer meets the "0" of the next panel."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V34]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v34 change"); sys.exit(0)
idx = [i for i in range(len(cells)) if "# [V32] Figure 3 redrawn" in get(i)]
if len(idx) != 1: stop("%d cells contain the v32 drawing of Figure 3" % len(idx))
s = get(idx[0]); k = s.find("# [V32] Figure 3 redrawn"); head, tail = s[:k], s[k:]; old = 'a_.set_xticklabels(["0", "0.5", "1"])'
if tail.count(old) != 1: stop("the tick labels were found %d times in the v32 drawing" % tail.count(old))
tail = tail.replace(old, 'a_.set_xticklabels(["0", "0.5", "1" if a_ is axs[-1] else ""])').rstrip("\n") + "\n# [V34] tick label 1 under the last panel only\n"
cells[idx[0]]["source"] = (head + tail).splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: Figure 3 tick labels patched for v34")
