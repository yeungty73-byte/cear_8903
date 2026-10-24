r"""build_v795.py -- 2026-10-12 CEAR v1.0.19. hh_preliminary_analysis.tex v7.94 (363233 chars, sha1 d8b3a4b08c9e) -> v7.95.
Five anchored edits, each asserted to occur exactly once: changelog line; 8.4.5 goal-bar status (0021 breaks two months earlier on
p99, share statistic dates the re-zero); 8.4.5 paragraph `Dating the stop at two receptors' + tab:so2cp + fig:so2cp; 8.4.1 paragraph
`The regulatory receptor's own timeline' + tab:pm25method; S4 sentence on the west-side PM2.5 lineage. Then a linkage audit (no dangling
\tabref/\ref/\secref; the three new floats cited in the body). Refuses to run on anything but v7.94. Hashes on LF-normalised text.
Usage: python build_v795.py
"""
import hashlib, re, json
P = "hh_preliminary_analysis.tex"; s = open(P, "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]; assert (len(s), h0) == (363233, "d8b3a4b08c9e"), f"input is not v7.94: {len(s)} {h0}"
EDITS = json.loads(open("build_v795_edits.json", encoding="utf-8").read())
for i, (old, new) in enumerate(EDITS, 1):
    assert s.count(old) == 1, f"edit {i}: anchor count {s.count(old)}"; s = s.replace(old, new)
labels = re.findall(r"\\label\{((?:tab|fig):[^}]+)\}", s); refs = set(re.findall(r"\\(?:tabref|ref)\{((?:tab|fig):[^}]+)\}", s))
dangling = sorted(r for r in refs if r not in labels)
new_floats = ["tab:so2cp", "fig:so2cp", "tab:pm25method"]
orph = [l for l in new_floats if ("\\tabref{%s}" % l) not in s.replace("\\label{%s}" % l, "") and ("\\ref{%s}" % l) not in s]
secd = sorted(set(re.findall(r"\\secref\{(sec:[^}]+)\}", s)) - set(re.findall(r"\\label\{(sec:[^}]+)\}", s)))
assert not dangling and not orph and not secd, (dangling, orph, secd)
open(P, "w", encoding="utf-8", newline="\n").write(s); h1 = hashlib.sha1(s.encode()).hexdigest()[:12]
print(f"{P}: v7.94 {h0} -> v7.95 {h1}, {len(s)} chars; linkage audit clean (dangling {dangling}, orphans {orph}, sec {secd})")
