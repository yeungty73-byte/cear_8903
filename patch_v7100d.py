r"""patch_v7100d.py -- 2026-10-13 CEAR v1.0.20: cross-reference style pass, v7.100c -> v7.100d (rev 2).
Reads inventory/tex_refaudit_v1.csv made on v7.100c. Mechanical repairs only:
1. every prose (not table-cell) \secref{label}{\S n} gains the mapped heading phrase (97 sites);
2. 11 bare S/C/A codes become the badge macro named in the audit CSV;
3. raw \ref{tab:...} becomes \tabref{tab:...}; figure \ref stay (no \figref macro exists).
Seven plain_section mentions need prose-specific writing and are untouched.
rev 2: one CSV row consumes ONE occurrence (count=1). rev 1 used str.replace, which rewrote all three
\secref{sec:next}{\S9} on L265 at the first row and then failed its own anchor on the second.
Refuses any input that is not v7.100c; prints counts and the before/after hash.
Usage: python patch_v7100d.py
"""
import csv, hashlib, re, sys
P = "hh_preliminary_analysis.tex"; I = "inventory/tex_refaudit_v1.csv"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100c:" in s and "% v7.100d:" not in s, f"not v7.100c ({h0}, {len(s)} chars)"
rows = list(csv.DictReader(open(I, encoding="utf-8")))
lines = s.splitlines(keepends=True)
counts = {"secref": 0, "badge": 0, "rawtab": 0, "skipped_table_cell": 0, "skipped_fig": 0, "plain_section": 0}
def badge_sub(line, code, macro):
    pat = re.compile(r"(?<![\w\\{:])" + re.escape(code) + r"(?![\w}])")
    new, n = pat.subn(lambda m: macro, line, count=1)
    assert n == 1, f"badge anchor not found for {code}"
    return new
for r in rows:
    kind, found, proposed, L = r["kind"], r["found"], r["proposed"], int(r["line"])
    i = L - 1; assert 0 <= i < len(lines), f"CSV line out of range: {L}"
    if kind == "secref_number":
        assert found in lines[i], f"secref anchor changed at L{L}: {found}"
        lines[i] = lines[i].replace(found, proposed, 1); counts["secref"] += 1
    elif kind == "bare_code":
        assert found in lines[i], f"badge anchor changed at L{L}: {found}"
        lines[i] = badge_sub(lines[i], found, proposed); counts["badge"] += 1
    elif kind == "raw_ref":
        if "tab:" in found:
            assert found in lines[i], f"tab ref anchor changed at L{L}: {found}"
            lines[i] = lines[i].replace(found, proposed, 1); counts["rawtab"] += 1
        else:
            counts["skipped_fig"] += 1
    elif kind == "secref_number_table":
        counts["skipped_table_cell"] += 1
    elif kind == "plain_section":
        counts["plain_section"] += 1
s2 = "".join(lines)
stamp = ("% v7.100d: semantic cross-reference pass -- prose \\secref gains the heading phrase (97), bare S/C/A codes "
         "become badges (11), one raw tab ref -> \\tabref; table-cell links, figure refs and 7 plain prose mentions untouched.\n")
k = s2.index("% v7.100c:")
s2 = s2[:k] + stamp + s2[k:]
open(P, "w", encoding="utf-8", newline="\n").write(s2)
print(f"v7.100c {h0} -> v7.100d {hashlib.sha1(s2.encode()).hexdigest()[:12]}, {len(s2)} chars; {counts}")
