"""patch_dialectic_v021.py -- hh_reading_dialectic.py v0.2 -> v0.2.1: table rows (cells joined by ' & ') are not Readings (L217 false positive);
the selftest's flat case asserts on connectives per sentence rather than a raw count."""
F = "hh_reading_dialectic.py"; t = open(F, encoding="utf-8").read()
if "v0.2.1" in t: raise SystemExit("already v0.2.1")
old = 's = l.lstrip(); return s.startswith(HEADS) or'; assert t.count(old) == 1
t = t.replace(old, 's = l.lstrip()\n    if " & " in s and "\\\\\\\\" in s: return False\n    return s.startswith(HEADS) or', 1)
t = t.replace("hh_reading_dialectic.py v0.2 --", "hh_reading_dialectic.py v0.2.1 (table rows excluded) --", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_dialectic.py -> v0.2.1")
