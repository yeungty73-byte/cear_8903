r"""patch_figures_v391.py -- 2026-10-14 CEAR v1.0.22: hh_figures.py v3.9 -> v3.9.1. matplotlib's mathtext parser knows \leq but not the
TeX alias \le (the v3.9 rose note raised ParseFatalException on it). One anchored substitution; also checks no other \le, \ge, \ne aliases
remain anywhere in the module so the same crash cannot recur in another figure. Refuses v3.9.1."""
import re
P = "hh_figures.py"; t = open(P, encoding="utf-8").read()
assert "hh_figures.py v3.9 (" in t and "v3.9.1" not in t, "input is not hh_figures.py v3.9"
A = "|\\\\le30^\\\\circ\\\\}"
assert t.count(A) == 1, f"rose-note anchor not found once ({t.count(A)})"
t = t.replace(A, "|\\\\leq30^\\\\circ\\\\}")
left = re.findall(r"\\\\(?:le|ge|ne)(?![a-zA-Z])", t)
assert not left, f"mathtext aliases still present: {left}"
t = t.replace("hh_figures.py v3.9 (", "hh_figures.py v3.9.1 (\\le->\\leq for mathtext; ", 1)
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_figures.py -> v3.9.1")
