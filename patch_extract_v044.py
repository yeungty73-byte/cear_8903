r"""patch_extract_v044.py -- 2026-10-13 CEAR v1.0.20: hh_reading_extract.py v0.4.3 -> v0.4.4.
Two back-matter misses seen tonight: (1) index pages whose first line is "Index spatial, 47" (Zimmerman p.399, Seinfeld p.1244) passed
the standalone-"Index" test; (2) reference lists (Seinfeld pp. 921, 1001) passed the page-number-ended test because their lines end in
"730-736." not a bare number. v0.4.4 adds: a raw line beginning "index " (lower-cased) counts as the Index heading; a page on which more
than 30% of lines contain a parenthesised year "(1989)" / "(2013a)" is a reference list. Both drop the page from scoring and the chapter
test, as v0.4.2 does for the other back matter. Two anchored edits; refuses a file that is already v0.4.4.
"""
P = "hh_reading_extract.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "hh_reading_extract.py v0.4.3" in s and "v0.4.4" not in s, "input is not v0.4.3"
E = [
('r"""hh_reading_extract.py v0.4.3 -- 2026-10-13 CEAR v1.0.19 (',
 'r"""hh_reading_extract.py v0.4.4 -- 2026-10-13 CEAR v1.0.20 (v0.4.4: index pages opening "Index ..." and reference lists with >30% year-in-parentheses lines are back matter; v0.4.3 -- 2026-10-13 CEAR v1.0.19 ('),
('            standalone = any(ln.lower() in ("index", "contents", "notes", "references", "bibliography", "glossary") for ln in raw)   # v0.4.3: raw lines, before head removal\n            if (len(lines) >= 8 and endnum > 0.4) or standalone:',
 '            standalone = any(ln.lower() in ("index", "contents", "notes", "references", "bibliography", "glossary") or ln.lower().startswith("index ") for ln in raw)   # v0.4.3/v0.4.4: raw lines, before head removal\n'
 '            yearrefs = sum(1 for ln in lines if re.search(r"\\(\\d{4}[a-z]?\\)", ln)) / max(len(lines), 1)   # v0.4.4: reference lists\n'
 '            if (len(lines) >= 8 and endnum > 0.4) or standalone or (len(lines) >= 8 and yearrefs > 0.3):'),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:70]!r}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_reading_extract.py -> v0.4.4 (index-heading and reference-list back matter)")
