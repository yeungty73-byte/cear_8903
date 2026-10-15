"""patch_dialectic_v022.py -- hh_reading_dialectic.py v0.2.1 -> v0.2.2: the flat rule reads connectives per sentence (the Downloads copy of 21:04 carried the
raw-count rule, which the six-sentence fixture fails on a temporal 'since')."""
F = "hh_reading_dialectic.py"; t = open(F, encoding="utf-8").read()
old = 'if flat_share >= 0.33 and conn <= 1: flags.append("flat")'; new = 'if flat_share >= 0.33 and conn / n <= 0.34: flags.append("flat")'
if new in t: raise SystemExit("already v0.2.2")
assert t.count(old) == 1, "anchor not found"
t = t.replace(old, new).replace("v0.2.1 (table rows excluded)", "v0.2.2 (table rows excluded; flat by connectives per sentence)", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_dialectic.py -> v0.2.2")
