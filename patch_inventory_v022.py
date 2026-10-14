r"""patch_inventory_v022.py -- 2026-10-13 CEAR v1.0.20: hh_inventory3.py v0.2.1 -> v0.2.2.
Why: the v0.2.1 run on the three roots wrote all four CSVs and then died in its final print -- cp1252 stdout met a Greek
capital sigma inside a JSON key from the dbx_cear OCW shelf (UnicodeEncodeError at line 163). The Drakewell locator sits
after that print, so it never ran. One edit: stdout forced to UTF-8 with replacement at import. Optional argv[1] = file path.
"""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "hh_inventory3.py"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
assert "v0.2.1" in s and "v0.2.2" not in s, "input is not v0.2.1"
E = [
('r"""hh_inventory3.py v0.2.1 -- 2026-10-13 CEAR v1.0.20 (v0.2.1:',
 'r"""hh_inventory3.py v0.2.2 -- 2026-10-13 CEAR v1.0.20 (v0.2.2: UTF-8 stdout; v0.2.1:'),
('import os, sys, gzip, json, hashlib, datetime as dt, io, re\n',
 'import os, sys, gzip, json, hashlib, datetime as dt, io, re\ntry: sys.stdout.reconfigure(encoding="utf-8", errors="replace")\nexcept Exception: pass\n'),
]
for a, b in E:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:60]!r}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s); print("hh_inventory3.py -> v0.2.2 (UTF-8 stdout)")
