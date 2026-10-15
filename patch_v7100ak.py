"""patch_v7100ak.py -- CEAR TeX -> v7.100ak (2026-10-14, chat v1.0.23). Four 'say' substrings replaced where present (each reported replaced or absent); changelog. Refuses to run twice."""
import hashlib, sys
F = "hh_preliminary_analysis.tex"; SUBS = [('the red box says which assumptions held', 'the red box lists the assumptions that held'), ('colour repeats what the words already say', 'colour repeats what the words already state'), ('one prior summer cannot say how variable it is', 'one prior summer cannot measure how variable it is'), ('it still cannot say which summer was typical', 'it still cannot tell which summer was typical')]; CHANGELOG = "% v7.100ak (2026-10-14, chat v1.0.23): the four 'say' attributions to objects in body text replaced (red box lists; colour states; summer cannot measure; grid cannot tell); the section title 'What the Evidence Lets Us Say' and its tabback copies are TL's and stand. 'said' x3 await their lines."
t = open(F, encoding="utf-8").read().replace("\r\n", "\n"); print("before:", len(t), hashlib.sha1(t.encode()).hexdigest()[:12])
if "v7.100ak (2026-10-14" in t: sys.exit("already present -- nothing done")
done = 0
for a, n in SUBS:
    c = t.count(a); print(("replaced" if c == 1 else f"ABSENT x{c}"), "|", a); assert c <= 1
    if c == 1: t = t.replace(a, n); done += 1
L = t.split("\n"); ich = max(k for k, l in enumerate(L) if l.startswith("% v7.100")); L.insert(ich + 1, CHANGELOG); s = "\n".join(L)
open(F, "w", encoding="utf-8", newline="\n").write(s); print("after: ", len(s), hashlib.sha1(s.encode()).hexdigest()[:12], f"| {done} of 4 replaced; changelog after L{ich + 1}")
