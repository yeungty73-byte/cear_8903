# patch_pdf2txt_utf8.py -- 2026-10-20 CEAR v1.0.32 (turn 9). hh_pdf2txt.py crashed on a Windows cp1252 console printing a filename with U+2011
# (non-breaking hyphen) and the four new PDFs in literature\ were never reached. Rule: every hh_*.py that prints filenames reconfigures stdout
# to UTF-8 with errors="replace" at import (hh_reading_graph already does). This patch inserts that line after the first import block.
# Run: python patch_pdf2txt_utf8.py && set PYTHONIOENCODING=utf-8 && python hh_pdf2txt.py --help
import re
p = "hh_pdf2txt.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "sys.stdout.reconfigure" in s: raise SystemExit("already patched; nothing to do")
line = 'try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")\nexcept Exception: pass\n'
if "import sys" in s or re.search(r"^import .*\bsys\b", s, re.M):
    i = s.index("\n", s.index("import")) + 1
    while s[i:i+6] in ("import", "from "): i = s.index("\n", i) + 1
    s = s[:i] + line + s[i:]
else:
    i = s.index("\n", s.index("import")) + 1; s = s[:i] + "import sys\n" + line + s[i:]
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched: stdout UTF-8 in hh_pdf2txt.py")
