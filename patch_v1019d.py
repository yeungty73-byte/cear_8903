r"""patch_v1019d.py -- 2026-10-13 CEAR v1.0.19: hh_reading_extract.py v0.4.2 -> v0.4.3.
The copy of patch_v1019c that reached TL's machine was the first draft (first-word test, short-line count); the revised back-matter rule never
landed, which is why Corburn p. 276 (index, first word `in', running head `Index') still passed. v0.4.3 installs the revised rule:
  - standalone back-matter word (Index / Contents / Notes / References / Bibliography / Glossary) tested on the RAW lines, before running heads
    are removed (Corburn's index pages carry `Index' as their running head);
  - >= 8 non-empty lines of which > 40 percent end in a page number (arabic or roman) -- index/TOC layout -- instead of the short-line count,
    which also caught the CBA appendix's `A.' / `(1)' layout.
Anchored, refuses any other input. Usage: python patch_v1019d.py
"""
import hashlib
P = "hh_reading_extract.py"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert s.startswith('r"""hh_reading_extract.py v0.4.2 --'), f"not v0.4.2 ({h0})"
A = ('            lines = [ln.strip() for ln in b.split("\\n") if ln.strip() and ln.strip().lower() not in heads]\n'
     '            idxish = sum(1 for ln in lines if re.search(r"\\d{1,3}\\s*$", ln) or len(ln.split()) <= 3) / max(len(lines), 1)\n'
     '            head0 = re.sub(r"[^a-z]", "", (lines[0].split()[0] if lines else "").lower())\n'
     '            if (len(lines) >= 15 and idxish > 0.5) or head0 in ("index", "contents", "references", "notes", "bibliography", "glossary"):\n')
B = ('            raw = [ln.strip() for ln in b.split("\\n") if ln.strip()]\n'
     '            lines = [ln for ln in raw if ln.lower() not in heads]\n'
     '            endnum = sum(1 for ln in lines if re.search(r"(\\d{1,3}|\\b[ivxl]{1,5})\\s*$", ln)) / max(len(lines), 1)\n'
     '            standalone = any(ln.lower() in ("index", "contents", "notes", "references", "bibliography", "glossary") for ln in raw)   # v0.4.3: raw lines, before head removal\n'
     '            if (len(lines) >= 8 and endnum > 0.4) or standalone:\n')
assert s.count(A) == 1, "anchor block not found once"
s = s.replace(A, B).replace('r"""hh_reading_extract.py v0.4.2 -- 2026-10-13 CEAR v1.0.19 (v0.4.1 + patch_v1019c: back matter -- index, contents, references, notes -- dropped from score and chapter test)',
                            'r"""hh_reading_extract.py v0.4.3 -- 2026-10-13 CEAR v1.0.19 (v0.4.1 + patch_v1019c/d: back matter -- standalone Index/Contents/Notes/References line on raw lines, or > 40% page-number-ended lines -- dropped from score and chapter test)', 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"hh_reading_extract.py {h0} -> {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars, v0.4.3")
