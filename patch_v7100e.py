r"""patch_v7100e.py -- 2026-10-13 CEAR v1.0.20: the word "register", v7.100d -> v7.100e.
Built from inventory/tex_wordaudit_regist_v1.csv (20 occurrences; 13 in the body). Decisions:
  KEEP  DATA_GRAB_REGISTER.md (a file name); "pre-register the placebo set" (the statistics term); "GPA fleet registry" (a registry).
  TADA  "register" meaning the list of count stations -> "station list" / "list" / "listed end-dates" (8 sites, incl. bibitem [81]),
        so the word no longer does two jobs in one document.
  C7    "registers no post-opening change" -> "shows no post-opening change" (verb use).
  8.6.1 "professional-register statement" -> "the analyst's statement, in the instruments' terms"; "fixes the register:" -> "fixes the vocabulary:";
        the lead "Posture." -> "Positionality." (the social-science name for what that paragraph is; one paragraph, labelled, stays).
Every edit is anchored on an exact substring and asserted to occur exactly once in the file. Refuses any file that is not v7.100d.
Usage: python patch_v7100e.py
"""
import hashlib
P = "hh_preliminary_analysis.tex"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100d:" in s and "% v7.100e:" not in s, f"not v7.100d ({h0}, {len(s)} chars)"
EDITS = [
 ("the sector facing the terminal registers no post-opening change", "the sector facing the terminal shows no post-opening change"),
 ("is the professional-register statement of which descriptions", "is the analyst's statement, in the instruments' terms, of which descriptions"),
 ("Bullard's definition fixes the register:", "Bullard's definition fixes the vocabulary:"),
 ("\\lead{How the register was read before the extract.}", "\\lead{How the station list was read before the extract.}"),
 ("Where the extract corrects the register (", "Where the extract corrects the station list ("),
 ("against the 79 each that register end-dates implied", "against the 79 each that the listed end-dates implied"),
 ("Six stations promised by the register do not", "Six stations promised by the station list do not"),
 ("TADA station register against the three windows", "TADA station list against the three windows"),
 ("measurable from this register once the counts are released", "measurable from this list once the counts are released"),
 ("The days column is from register end-dates", "The days column is from the listed end-dates"),
 ("Station register and export log as read", "Station list and export log as read"),
]
OPTIONAL = [("\\lead{Posture.}", "\\lead{Positionality.}")]
n = 0
for a, b in EDITS:
    c = s.count(a); assert c == 1, f"anchor count {c} for: {a[:60]}"
    s = s.replace(a, b); n += 1
for a, b in OPTIONAL:
    c = s.count(a)
    if c == 1: s = s.replace(a, b); n += 1; print(f"optional applied: {a} -> {b}")
    else: print(f"optional skipped (count {c}): {a}")
k = s.index("% v7.100d:")
s = s[:k] + ("% v7.100e: the word `register' -- TADA station list named as a list (8), C7 verb -> shows, 8.6.1 analyst's statement / vocabulary, "
             "lead Posture -> Positionality; kept: DATA_GRAB_REGISTER.md, pre-register, fleet registry.\n") + s[k:]
open(P, "w", encoding="utf-8", newline="\n").write(s)
import re
body = s[s.index("\\begin{document}"):]
left = [m.start() for m in re.finditer(r"regist", body)]
print(f"v7.100d {h0} -> v7.100e {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; {n} edits; 'regist' left in body: {len(left)} (expected 3: file name, pre-register, registry)")
