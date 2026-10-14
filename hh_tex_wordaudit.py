r"""hh_tex_wordaudit.py v0.2 -- 2026-10-13 CEAR v1.0.20. Report-only audit of one word family in hh_preliminary_analysis.tex.
Families with rules: regist (v0.1) and name (v0.2). For "name": KEEP inside macros/paths (\repofile, RoadwayName, sitename, file names),
the adjective "named" (a named, dated source), "street name(s)" and "the streets the residents name" (kept on purpose in v7.61),
and headings/captions where "name" is the column label. VERB? where it does a verb's job -- "X names Y", "which names", "the panel names",
"Corburn names" -- propose: identifies / states / lists / specifies / designates / calls. NOUN? elsewhere -- propose: label / title /
identifier / the street itself. Writes inventory/tex_wordaudit_<family>_v1.csv. Usage: python hh_tex_wordaudit.py [regist|name]
"""
import re, sys, csv
from collections import Counter
P = "hh_preliminary_analysis.tex"
fam = sys.argv[1] if len(sys.argv) > 1 else "regist"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n"); lines = s.split("\n")
pre_end = next((i for i, l in enumerate(lines) if "\\begin{document}" in l), 0)
pat = re.compile(r"\b" + fam + r"[a-z]*\b" if fam == "name" else fam, re.I)
rows = []
for i, l in enumerate(lines, 1):
    for m in pat.finditer(l):
        a, b = max(0, m.start() - 40), min(len(l), m.end() + 40); ctx = l[a:b].replace("\t", " "); low = ctx.lower(); w = m.group(0)
        zone = "preamble" if i - 1 < pre_end else "comment" if l.lstrip().startswith("%") else "body"
        if fam == "name":
            before = l[max(0, m.start() - 25):m.start()].lower(); after = l[m.end():m.end() + 20].lower()
            if zone != "body" or re.search(r"\\repofile|roadwayname|sitename|localsitename|_name|name=|\\texttt|\.csv|\.py", low): verdict, prop = "KEEP", ""
            elif w.lower() == "named" and re.search(r"(a|the|one|its)\s*$", before): verdict, prop = "KEEP", "adjective"
            elif re.search(r"street names?|residents name|the streets the", low): verdict, prop = "KEEP", "kept in v7.61"
            elif w.lower() in ("names", "name") and re.search(r"(panel|table|row|corburn|bullard|report|section|which|that|it|he|literature|column|map|rose|line|caption)\s*$", before): verdict, prop = "VERB?", "identifies / states / lists / designates"
            elif w.lower() == "named" and re.search(r"(is|are|was|were|be|been|being|not|now)\s*$", before): verdict, prop = "VERB?", "is identified / is stated / is listed"
            else: verdict, prop = "NOUN?", "label / title / identifier"
        else:
            if zone != "body" or "data_grab_register" in low: verdict, prop = "KEEP", ""
            elif re.search(r"station (register|list)|pre-register|registry", low): verdict, prop = "KEEP", "domain noun"
            elif re.search(r"\bregisters?\b (no|a|an|the|as)|\bregistered\b", low): verdict, prop = "VERB?", "shows / records / is listed"
            else: verdict, prop = "NOUN?", "table / list / name the file"
        rows.append(dict(line=i, zone=zone, word=w, verdict=verdict, proposed=prop, context=ctx))
        print(f"  L{i:<5} {zone:8s} {verdict:6s} {w:10s} | {ctx}")
with open(f"inventory/tex_wordaudit_{fam}_v1.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=["line", "zone", "word", "verdict", "proposed", "context"]); wr.writeheader(); wr.writerows(rows)
print(f"{len(rows)} occurrences of '{fam}': {dict(Counter(r['verdict'] for r in rows))} by zone {dict(Counter(r['zone'] for r in rows))} -> inventory/tex_wordaudit_{fam}_v1.csv")
