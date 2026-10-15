"""patch_dialectic_v023.py -- hh_reading_dialectic.py v0.2.2 -> v0.2.3: 'overlong' is two or more sentences averaging above 60 words, or a lone period above 110
(a single 94-word legal-brief period is the form the rule asks for, not a fault)."""
F = "hh_reading_dialectic.py"; t = open(F, encoding="utf-8").read()
old = '    if mean_w > 60: flags.append("overlong")'; new = '    if (n >= 2 and mean_w > 60) or (n == 1 and words[0] > 110): flags.append("overlong")'
if new in t: raise SystemExit("already v0.2.3")
assert t.count(old) == 1, "anchor not found"
t = t.replace(old, new).replace("v0.2.2 (table rows excluded; flat by connectives per sentence)", "v0.2.3 (table rows excluded; flat by connectives per sentence; overlong spares a lone period)", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_dialectic.py -> v0.2.3")
