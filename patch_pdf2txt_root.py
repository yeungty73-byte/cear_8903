#!/usr/bin/env python
"""patch_pdf2txt_root.py -- hh_pdf2txt.py encodes the retired shelf root (MACHINE_ROOTS.md: do not encode); replace it with the live one.
Handles both single- and double-backslash spellings; count-guarded."""
import sys, re
P = "hh_pdf2txt.py"; t = open(P, encoding="utf-8").read()
pat = re.compile(r"science(\\+)8903(\\+)CEAR"); n = len(pat.findall(t))
if n == 0: print("retired root not found; paste: findstr /N /C:\"8903\" hh_pdf2txt.py"); sys.exit(0)
t = pat.sub(lambda m: "COMP" + m.group(1) + "data science" + m.group(1) + "research" + m.group(1) + "CS8903_CEAR", t)
open(P, "w", encoding="utf-8").write(t); print(f"hh_pdf2txt.py: {n} retired root string(s) -> COMP\\data science\\research\\CS8903_CEAR")
