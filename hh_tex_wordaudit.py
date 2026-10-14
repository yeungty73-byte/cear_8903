r"""hh_tex_wordaudit.py v0.1 -- 2026-10-13 CEAR v1.0.20
Report-only audit of one word family in hh_preliminary_analysis.tex. Default family: regist (register, registers, registered, registry).
For every occurrence prints line number, zone (body | comment | preamble | filename), 70 chars of context, and a rule-based verdict:
  KEEP     -- part of a file name (DATA_GRAB_REGISTER.md) or the TADA "station register" (a list of count stations: a register in the
              ordinary sense), or inside a % comment / changelog
  VERB?    -- used as a verb ("registers no change", "is registered") -- the LLM tell; propose: shows / records / is listed
  NOUN?    -- a noun not covered above (e.g. "the register" standing in for ledger) -- propose: table / list / the file by name
Writes inventory/tex_wordaudit_<family>_v1.csv. Nothing is edited. Usage: python hh_tex_wordaudit.py [regist]
"""
import re, sys, csv
P = "hh_preliminary_analysis.tex"
fam = sys.argv[1] if len(sys.argv) > 1 else "regist"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
lines = s.split("\n")
pre_end = next((i for i, l in enumerate(lines) if "\\begin{document}" in l), 0)
rows = []
pat = re.compile(fam, re.I)
for i, l in enumerate(lines, 1):
    for m in pat.finditer(l):
        a, b = max(0, m.start() - 35), min(len(l), m.end() + 35)
        ctx = l[a:b].replace("\t", " ")
        word = re.search(r"[\w\-]*" + fam + r"[\w\-]*", l[max(0, m.start() - 15):m.end() + 15], re.I)
        w = word.group(0) if word else l[m.start():m.end()]
        if i - 1 < pre_end: zone = "preamble"
        elif l.lstrip().startswith("%"): zone = "comment"
        elif re.search(r"REGISTER\.md|_REGISTER", l): zone = "filename"
        else: zone = "body"
        low = ctx.lower()
        if zone in ("comment", "preamble", "filename") or "data_grab_register" in low: verdict, prop = "KEEP", ""
        elif re.search(r"station register|register (end-dates|of count|against)|the register was read|tada.{0,20}register", low): verdict, prop = "KEEP", "domain noun: list of count stations"
        elif re.search(r"\bregisters?\b (no|a|an|the|as)|\bregistered\b|\bis registered|\bare registered", low): verdict, prop = "VERB?", "shows / records / is listed"
        else: verdict, prop = "NOUN?", "table / list / name the file"
        rows.append(dict(line=i, zone=zone, word=w, verdict=verdict, proposed=prop, context=ctx))
        print(f"  L{i:<5} {zone:8s} {verdict:6s} {w:14s} | {ctx}")
with open(f"inventory/tex_wordaudit_{fam}_v1.csv", "w", newline="", encoding="utf-8") as f:
    wtr = csv.DictWriter(f, fieldnames=["line", "zone", "word", "verdict", "proposed", "context"]); wtr.writeheader(); wtr.writerows(rows)
from collections import Counter
print(f"{len(rows)} occurrences of '{fam}': {dict(Counter(r['verdict'] for r in rows))} by zone {dict(Counter(r['zone'] for r in rows))} -> inventory/tex_wordaudit_{fam}_v1.csv")
