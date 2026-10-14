r"""patch_v7100s.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100r -> v7.100s. The last warning: `Font shape T1/lmr/m/scit undefined'
on input line 1496, which is the Figure 18 caption -- the only caption in the file that carries a \textsc, and captions are set italic, so
small-caps italic is requested and Latin Modern has none. The panel-line name is quoted instead; the one place a \textsc must sit inside
italics in this document is removed rather than faked with \textup. One anchored substitution; refuses v7.100s.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100r" in t and "% v7.100s" not in t, f"input is not v7.100r ({len(t)} chars)"
OLD = 'as defined on the \\textsc{Power map} line of the panel above'
NEW = "as defined on the `Power map' line of the panel above"
assert t.count(OLD) == 1, f"caption phrase not found once ({t.count(OLD)})"
t = t.replace(OLD, NEW, 1)
caps = [l for l in t.split("\n") if l.startswith("\\caption") and "\\textsc" in l]
assert not caps, f"another caption still carries \\textsc: {caps[0][:80]!r}"
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100r"))
L.insert(k + 1, "% v7.100s (2026-10-14, chat v1.0.22): Figure 18 caption -- \\textsc removed from the italic caption (T1/lmr/m/scit warning, input line 1496); rule: no \\textsc inside a \\caption.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100r {h0} -> v7.100s {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; scit source removed")
