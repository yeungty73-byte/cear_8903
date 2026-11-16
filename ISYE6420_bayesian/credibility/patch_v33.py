"""patch_v33.py -- run inside ISYE6420_bayesian/credibility. Figures only: sentences inside Figures 1 and 2 are cut to labels (the captions already define them), and the tick labels of Figure 3 no longer collide between panels.
Each edit is cosmetic: one that does not find its text is reported and skipped."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V33]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v33 changes"); sys.exit(0)
EDITS = [("Figure 1 key", r'"Median (95% interval); share of\nresamples at or below the upper\nlimit of the M3 band"', r'"median (95% interval);\nshare $\\leq$ upper limit of band"'),
         ("Figure 2A note", r'"Pale rings: the\nbaseline, repeated\nfor comparison.\nLine: no shrinkage."', r'"pale: Baseline\nline: ratio 1"'),
         ("Figure 2B key", r'"Covered of %d (95%%\nrange if calibrated);\nbold: outside it"', r'"covered of %d\n(95%% range);\nbold: outside"'),
         ("Figure 3 ticks", 'a_.set_xticklabels(["0", "0.5", "1"])', 'a_.set_xticklabels(["0", "0.5", "1" if a_ is axs[-1] else ""])   # [V33]')]
done = 0
for name, old, new in EDITS:
    idx = [i for i in range(len(cells)) if get(i).count(old) == 1]
    if len(idx) != 1: print("SKIPPED (text not found once): " + name); continue
    i = idx[0]; cells[i]["source"] = get(i).replace(old, new).splitlines(keepends=True); cells[i]["outputs"] = []; cells[i]["execution_count"] = None; done += 1; print("edited: " + name)
if not done: sys.exit("ABORT, notebook not changed: no figure text was found")
i = [j for j in range(len(cells)) if "# Calibration test (Section 6, Figure 3)" in get(j)][0]
cells[i]["source"] = (get(i).rstrip("\n") + "\n# [V33] figure labels shortened\n").splitlines(keepends=True)
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: %d of %d figure edits made for v33" % (done, len(EDITS)))
