# patch_night_reach_link_v1.py -- 2026-10-23 CEAR v1.0.34 (turn 5). D20: "Package hyperref Warning: Suppressing empty link on input line 1326" -- rule S6 of the night-reach
# box points at \S\ref{sec:admissible}; that section is unnumbered, so \ref yields empty text and hyperref drops the link. The manuscript's verified form for the grading rule
# is \hyperref[dr:grade]{the grading rule} (fig:femrecon caption, l.1976). Guard: exact phrase; refuses a second run; CRLF kept.
import sys, shutil
P = "hh_preliminary_analysis.tex"; OLD = r"graded by the rule of \S\ref{sec:admissible}"; NEW = r"graded by \hyperref[dr:grade]{the grading rule}"
def apply(s):
    if NEW in s and OLD not in s: return None, "already applied"
    if OLD not in s: return None, "anchor not found"
    return s.replace(OLD, NEW), "S6 pointer -> hyperref[dr:grade]"
def fixture():
    s, m = apply("a " + OLD + " b"); assert s == "a " + NEW + " b", m; s2, m2 = apply(s); assert s2 is None and "already" in m2; print("fixture passed: pointer replaced once, idempotent")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_nrlink"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
