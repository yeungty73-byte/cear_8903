"""patch_v28.py -- run inside ISYE6420_bayesian/credibility. The calibration cell of the notebook now reads the shape of each PIT histogram, not only its distance from flat:
the two end bars together (a U marks an underdispersed forecast) and the share of the transform above one half (a tilt marks a biased centre), each with its simulated p-value."""
import io, json, sys
NB = "ISYE6420_credibility_project.ipynb"
def stop(msg): sys.exit("ABORT, notebook not changed: " + msg)
nb = json.load(io.open(NB, encoding="utf-8")); cells = nb["cells"]; get = lambda i: "".join(cells[i]["source"])
if any("[V28]" in get(i) for i in range(len(cells))): print("OK: notebook already carries the v28 changes"); sys.exit(0)
idx = [i for i in range(len(cells)) if "# Calibration test (Section 6, Figure 3)" in get(i)]
if len(idx) != 1: stop("%d cells contain the calibration test" % len(idx))
s = get(idx[0]); ret = "    return h, lo, up, 1 - cs * sdb, 1 + cs * sdb, outside, x2, p\n"
if s.count(ret) != 1 or 'FIGNUM["pit"]' not in s: stop("the calibration cell is not in its v20 form")
s = "CALX = {}   # [V28] shape of each PIT histogram, filled by calib\n" + s.replace(ret,
    "    _e, _u = h[0] + h[-1], h[5:].sum() / 10; _es, _us = Hs[:, 0] + Hs[:, -1], Hs[:, 5:].sum(1) / 10\n"
    "    CALX[name] = dict(ends=float(_e), ends_p=float((1 + (_es >= _e).sum()) / (Rn + 1)), upper=float(_u), upper_p=float((1 + (_us >= _u).sum()) / (Rn + 1)), ends_ref=float(_es.mean()), upper_ref=float(_us.mean()), first=float(h[0]), last=float(h[-1]))\n" + ret)
s = s.rstrip("\n") + """
FIGNUM["pit_shape"] = {nm: CALX[nm] for nm in PIT}; dump_numbers()
print("shape of the PIT histograms (ends = first + last bar; upper = share of the transform above one half; p = share of simulated data sets at or above):")
for nm, v in FIGNUM["pit_shape"].items(): print("    %-9s ends %.2f (reference %.2f, p %.4f) | upper %.3f (reference %.3f, p %.4f)" % (nm, v["ends"], v["ends_ref"], v["ends_p"], v["upper"], v["upper_ref"], v["upper_p"]))
"""
cells[idx[0]]["source"] = s.splitlines(keepends=True); cells[idx[0]]["outputs"] = []; cells[idx[0]]["execution_count"] = None
json.dump(nb, io.open(NB, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); io.open(NB, "a", encoding="utf-8", newline="\n").write("\n")
print("OK: calibration cell patched for v28")
