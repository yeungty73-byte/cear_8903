r"""hh_tex_wordaudit.py v0.3.1 -- 2026-10-14 CEAR v1.0.20. Report-only audit of one word family in hh_preliminary_analysis.tex.
Families with rules: regist (v0.1), name (v0.2), clos (v0.3). For "clos" (close/closed/closes/closing/closure): the word is the documented
verb for three things and is KEPT there -- a facility ceasing operations (the mill: the 8-K's own word is "closure"), an AQS site's close date
(0017 in 2012, 0091 in 2019; AQS field close_date) and an FRA crossing status (734163M "closed 08-21"); also "closing line" of a derivation
(the last line) and "close to / closer" as distance. It is VERB? where it is the IT-ticket verb -- a deficit, gap, item, question, request or
statement that "closes" -- propose: the ratio returns to unity by / is gone by / is settled by / is answered by / is resolved by; NOUN? for
"closure" of anything but a facility or a crossing. Writes inventory/tex_wordaudit_<family>_v1.csv.
Usage: python hh_tex_wordaudit.py [regist|name|clos]
"""
import re, sys, csv
from collections import Counter
P = "hh_preliminary_analysis.tex"
fam = sys.argv[1] if len(sys.argv) > 1 else "regist"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n"); lines = s.split("\n")
pre_end = next((i for i, l in enumerate(lines) if "\\begin{document}" in l), 0)
pat = re.compile(r"\b" + fam + r"[a-z]*\b" if fam in ("name", "clos") else fam, re.I)
FACILITY = r"mill|8-k|ip8k|ceas|shut|stack|kraft|international paper|plant|refiner|retired|facility|source"
SITE = r"0017|0091|market st|mercer|site|monitor|frm|analyser|station|aqs|close_date"
CROSSING = r"734163m|641186k|632473y|crossing|approach|form\s*71|fra|burnsed|main st"
rows = []
for i, l in enumerate(lines, 1):
    for m in pat.finditer(l):
        a, b = max(0, m.start() - 60), min(len(l), m.end() + 60); ctx = l[a:b].replace("\t", " "); low = ctx.lower(); w = m.group(0)
        zone = "preamble" if i - 1 < pre_end else "comment" if l.lstrip().startswith("%") else "body"
        before = l[max(0, m.start() - 30):m.start()].lower(); after = l[m.end():m.end() + 25].lower()
        if fam == "clos":
            wl = w.lower()
            if zone != "body" or re.search(r"\\repofile|\\texttt|\.csv|\.py|\.md", low): verdict, prop = "KEEP", ""
            elif wl in ("closing",) and re.search(r"^\s*(line|paragraph|sentence|bracket)", after): verdict, prop = "KEEP", "the last line"
            elif re.search(r"closed[- ]form|closest pair|close to|closer to|closest to|close agreement", low): verdict, prop = "KEEP", "mathematics / distance"   # v0.3.1: before the site/facility rules
            elif re.search(r"(deficit|gap|item|question|request|statement|row|ratio|hedge|case|loop|window|issue)\w*\s*(that\s+)?$", before): verdict, prop = "VERB?", "is gone by / returns to unity by / is settled by / is answered by"   # v0.3.1: a ticket subject outranks a nearby file name
            elif wl in ("close", "closer", "closest") and re.search(r"(^|\s)(to|by|enough|together|the)\b", after) and not re.search(r"\b(to close|close (the|a|an|out|it))\b", low): verdict, prop = "KEEP", "distance / proximity"
            elif re.search(FACILITY, low): verdict, prop = "KEEP", "facility ceased operations (8-K word)"
            elif re.search(SITE, low): verdict, prop = "KEEP", "AQS close date"
            elif re.search(CROSSING, low): verdict, prop = "KEEP", "FRA crossing status"
            elif re.search(r"(deficit|gap|item|question|request|statement|row|ratio|hedge|case|loop|window|issue)\w*\s*(that\s+)?$", before) or re.search(r"^\s*(the|that|this|every|each)\s+(deficit|gap|item|question|request|row|hedge|loop)", after): verdict, prop = "VERB?", "returns to unity by / is gone by / is settled by / is answered by"
            elif wl == "closure": verdict, prop = "NOUN?", "shutdown (facility) / end (series) / settlement (question)"
            else: verdict, prop = "VERB?", "read the sentence: shutdown, end, settle, or distance"
        elif fam == "name":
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
        if verdict != "KEEP" or fam != "clos": print(f"  L{i:<5} {zone:8s} {verdict:6s} {w:10s} | {ctx}")
with open(f"inventory/tex_wordaudit_{fam}_v1.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=["line", "zone", "word", "verdict", "proposed", "context"]); wr.writeheader(); wr.writerows(rows)
print(f"{len(rows)} occurrences of '{fam}': {dict(Counter(r['verdict'] for r in rows))} by zone {dict(Counter(r['zone'] for r in rows))} -> inventory/tex_wordaudit_{fam}_v1.csv")
