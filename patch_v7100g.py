r"""patch_v7100g.py -- 2026-10-13 CEAR v1.0.20: the word "name", v7.100f -> v7.100g.
From inventory/tex_wordaudit_name_v1.csv (40 hits; 21 in the body). Kept: the tab:codes header "long name"; "the street(s) the
residents name" (2, kept since v7.61); "a named, dated source/shutdown" (2, adjective). Thirteen body sites take the verb or noun the
sentence needs -- one word each, chosen by what the clause does, not by a thesaurus:
  Reader Guide SIGNPOST (5): fixes / declares / specifies / records / states    Identification: designates   Admissible: specifies
  attribution: identified and dated (2), its identity is read, has an identity and a date, single out the one term
  inventory: identifies the source   Corburn: reserves for the intermediary   CBA: a designated monitor   measures: listed streets
Every anchor asserted to occur exactly once. Refuses any file that is not v7.100f. Usage: python patch_v7100g.py
"""
import hashlib
P = "hh_preliminary_analysis.tex"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100f:" in s and "% v7.100g:" not in s, f"not v7.100f ({h0}, {len(s)} chars)"
EDITS = [
 ("states them as A1--A4 and names, for each, the table or check that will", "states them as A1--A4 and designates, for each, the table or check that will"),
 ("A \\textsc{Stage} line names the universe.", "A \\textsc{Stage} line fixes the universe."),
 ("An \\textsc{Invite} line names the predicates.", "An \\textsc{Invite} line declares the predicates."),
 ("A \\textsc{Gauge} line names the measure.", "A \\textsc{Gauge} line specifies the measure."),
 ("A \\textsc{Note} line names the observed state", "A \\textsc{Note} line records the observed state"),
 ("An \\textsc{Oath} line names the invariant", "An \\textsc{Oath} line states the invariant"),
 ("its bearing is made precise and its name is read from the emissions inventory", "its bearing is made precise and its identity is read from the emissions inventory"),
 ("of \\tabref{tab:attrib} is named and dated", "of \\tabref{tab:attrib} is identified and dated"),
 ("the third has a name and a date, and is the only one", "the third has an identity and a date, and is the only one"),
 ("not separated; named and dated\\\\", "not separated; identified and dated\\\\"),
 ("and name the one term that is not yet identified", "and single out the one term that is not yet identified"),
 ("role here is the one Corburn names: an intermediary who", "role here is the one Corburn reserves for the intermediary, who"),
 ("with a named monitor, a reporting cadence", "with a designated monitor, a reporting cadence"),
 ("hour limits on named streets", "hour limits on listed streets"),
 ("leaves three statements open and names, for each, the datum that would settle", "leaves three statements open and specifies, for each, the datum that would settle"),
 ("the inventory names the source, International Paper", "the inventory identifies the source, International Paper"),
]
n = 0
for a, b in EDITS:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:70]}"
    s = s.replace(a, b); n += 1
k = s.index("% v7.100f:")
s = s[:k] + ("% v7.100g: the word `name' -- 16 body sites take the verb/noun of their clause (fixes, declares, specifies, records, states, designates, "
             "identified, identity, single out, reserves for, designated monitor, listed streets); kept: tab:codes header, the residents' streets, a named dated source.\n") + s[k:]
open(P, "w", encoding="utf-8", newline="\n").write(s)
import re
body = s[s.index("\\begin{document}"):]
left = [m.group(0) for m in re.finditer(r"\bname[sd]?\b", body) if True]
print(f"v7.100f {h0} -> v7.100g {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; {n} edits; name-forms left in body (incl. comments/paths): {len(left)}")
