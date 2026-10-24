r"""build_v798.py -- 2026-10-12 CEAR v1.0.19. hh_preliminary_analysis.tex v7.97 (373553 chars, sha1 0f4e4734001e) -> v7.98.
Lexical pass (carry / ledger / owed / close-as-settle), \carry -> \depends (`Dependencies.'), DATA_GRAB_LEDGER.md -> DATA_GRAB_REGISTER.md,
`Brampton CONN' removed (three places), tab:attrib table[H] -> table*[tp] on \textwidth p-cells (46 pt below the block on p. 29).
Anchored edits asserted unique, then the global macro rename; reference audit after.  Usage: python build_v798.py
"""
import hashlib, json, re
P = "hh_preliminary_analysis.tex"; s = open(P, "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]; assert (len(s), h0) == (373553, "0f4e4734001e"), f"input is not v7.97: {len(s)} {h0}"
for i, (old, new) in enumerate(json.loads(open("build_v798_edits.json", encoding="utf-8").read()), 1):
    assert s.count(old) == 1, f"edit {i}: anchor count {s.count(old)}"; s = s.replace(old, new)
n = s.count("\\carry{"); s = s.replace("\\carry{", "\\depends{")
body = re.sub(r"(?m)^%.*\n", "", s)
left = {k: len(re.findall(p, body)) for k, p in {"carry": r"\b[Cc]arr(?:y|ies|ied|ying)\b", "ledger": r"\b[Ll]edgers?\b", "owed": r"\b[Oo]we[sd]?\b", "Brampton CONN": r"Brampton CONN"}.items()}
labels = re.findall(r"\\label\{((?:tab|fig|sec):[^}]+)\}", s); refs = set(re.findall(r"\\(?:tabref|ref|secref)\{((?:tab|fig|sec):[^}]+)\}", s))
assert not [r for r in refs if r not in labels]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"{P}: v7.97 {h0} -> v7.98 {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; {n} bridge boxes renamed; words left in body: {left}")
