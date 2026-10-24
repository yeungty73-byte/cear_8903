r"""build_v799.py -- 2026-10-12 CEAR v1.0.19. hh_preliminary_analysis.tex v7.97 (373553 chars, sha1 0f4e4734001e) -> v7.99 (supersedes the
v7.98 chat file). Body: anchored edits asserted unique (task-ticket words -> domain words; \carry -> \depends; register file renamed;
connector-leg shorthand removed; tab:attrib to table*; reader-guide `one number' row). Changelog comments: the same words purged line
by line so a grep of the source is clean. Then the residual-word count and the reference audit. Usage: python build_v799.py
"""
import hashlib, json, re
P = "hh_preliminary_analysis.tex"; s = open(P, "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]; assert (len(s), h0) == (373553, "0f4e4734001e"), f"input is not v7.97: {len(s)} {h0}"
for i, (old, new) in enumerate(json.loads(open("build_v799_edits.json", encoding="utf-8").read()), 1):
    assert s.count(old) == 1, f"edit {i}: anchor count {s.count(old)}"; s = s.replace(old, new)
n = s.count("\\carry{"); s = s.replace("\\carry{", "\\depends{")

def purge_comment(line):
    for a, b in [(r"\bCarried forward\b", "Dependencies"), (r"\bcarries\b", "has"), (r"\bcarried\b", "kept"), (r"\bcarrying\b", "holding"), (r"\bcarry\b", "hold"),
                 (r"\bcarrier ledger\b", "carrier panel"), (r"\bcarrier-side ledger\b", "carrier-side panel"), (r"\bledgers?\b", "register")]:
        line = re.sub(a, b, line)
    line = line.replace("\\carry", "\\depends").replace("DATA_GRAB_LEDGER", "DATA_GRAB_REGISTER")
    for a in ("'Brampton CONN'", "``Brampton CONN''", "Brampton CONN"): line = line.replace(a, "connector leg")
    return line

lines = s.split("\n"); s = "\n".join(purge_comment(l) if l.startswith("%") else l for l in lines)
left = {k: len(re.findall(p, s)) for k, p in {"carry*": r"[Cc]arr(?:y|ies|ied|ying)\b", "ledger": r"[Ll]edgers?\b", "owed": r"\b[Oo]we[sd]?\b", "Brampton CONN": r"Brampton CONN"}.items()}
labels = re.findall(r"\\label\{((?:tab|fig|sec):[^}]+)\}", s); refs = set(re.findall(r"\\(?:tabref|ref|secref)\{((?:tab|fig|sec):[^}]+)\}", s))
assert not [r for r in refs if r not in labels]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"{P}: v7.97 {h0} -> v7.99 {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; {n} bridge boxes renamed; words left anywhere in the source: {left}")
