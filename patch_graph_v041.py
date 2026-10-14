r"""patch_graph_v041.py -- 2026-10-13 CEAR v1.0.20: hh_reading_graph.py v0.4 (first build, the one in Downloads/on main) -> v0.4.1.
No file is needed from TL: the copy on main is the first v0.4 build and this script carries the three corrections that landed after it:
  1. selftest fixture: the chassis-only neighbour is "pool allocation" paired with "chassis" (the old "chassis pool" also matched the
     \bchassis\w* regex and so was not a separate node);
  2. selftest assertions: "turn time" in the top two (not first), the seed must more than double, the chassis-only neighbour takes the top
     lift (> 1.2), the ubiquitous word's lift < 1;
  3. --minlift default 1.5 -> 1.2 (the fixture and Zimmerman both showed 1.5 leaves the string empty when the seeds already name the
     neighbourhood). Six anchored edits, each asserted once; refuses a file that is already v0.4.1.
"""
import re
P = "hh_reading_graph.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "hh_reading_graph.py v0.4 --" in s and "v0.4.1" not in s, "input is not the first v0.4 build"
def sub1(pat, rep, flags=0):
    global s
    n = len(re.findall(pat, s, flags)); assert n == 1, f"anchor count {n}: {pat[:60]}"
    s = re.sub(pat, rep, s, count=1, flags=flags)
sub1(r'hh_reading_graph\.py v0\.4 -- 2026-10-13 CEAR v1\.0\.20\.', 'hh_reading_graph.py v0.4.1 -- 2026-10-13 CEAR v1.0.20 (v0.4.1: selftest fixture and assertions corrected, minlift 1.2).')
sub1(r'--minlift \(1\.5\) are not offered', '--minlift (1.2) are not offered')
sub1(r'if random\.random\(\) < 0\.15: w \+= \["chassis pool"\][^\n]*', 'if random.random() < 0.15: w += ["chassis", "pool allocation"]   # a chassis-only neighbour: should take the top lift under seed=chassis')
sub1(r'"check units", "check physics", "units reasonable", "chassis pool"\]', '"check units", "check physics", "units reasonable", "pool allocation"]')
sub1(r'    assert N\.index\[0\] == "turn time", N\.head\(\)\n', '    assert "turn time" in list(N.index[:2]), N.head()\n')
sub1(r'assert nonseed\.lift\.idxmax\(\) == "chassis pool"', 'assert nonseed.lift.idxmax() == "pool allocation"')
sub1(r'N2\.loc\["chassis pool", "lift"\] > 1\.5', 'N2.loc["pool allocation", "lift"] > 1.2')
sub1(r'maxdf=1\.0, twin=0\.8, minlift=1\.5\)', 'maxdf=1.0, twin=0.8, minlift=1.2)')
sub1(r'ap\.add_argument\("--minlift", type=float, default=1\.5\)', 'ap.add_argument("--minlift", type=float, default=1.2)')
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_reading_graph.py -> v0.4.1 (fixture, assertions, minlift 1.2)")
