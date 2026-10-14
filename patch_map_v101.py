r"""patch_map_v101.py -- 2026-10-14 CEAR v1.0.22: hh_map.py v10 -> v10.1. The hh_style audit flagged one word, `longitude' at 7.1 pt: the axis
labels took hh_style's 7.5 pt rc on a canvas whose other text is 8.5-10 pt and the PDF metric fell below the floor. Axis labels now carry
the map's own FS, like its ticks. One anchored line."""
P = "hh_map.py"; t = open(P, encoding="utf-8").read()
A = '    ax.set_xlabel("longitude"); ax.set_ylabel("latitude"); ax.tick_params(labelsize=FS)'
assert t.count(A) == 1 and "hh_map.py v10 (" in t, "input is not hh_map.py v10"
t = t.replace(A, '    ax.set_xlabel("longitude", fontsize=FS); ax.set_ylabel("latitude", fontsize=FS); ax.tick_params(labelsize=FS)')
t = t.replace("hh_map.py v10 (", "hh_map.py v10.1 (", 1)
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_map.py -> v10.1: axis labels at FS")
