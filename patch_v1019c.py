r"""patch_v1019c.py -- 2026-10-13 CEAR v1.0.19: hh_reading_extract.py v0.4.1 -> v0.4.2 (back matter is not content).
TL's Corburn run chose nine index pages (pp. 269-278) and the contents page (p. 8): an index is the densest page in any book for its own
key terms. v0.4.2 marks BACK MATTER and drops it from both the score and the chapter test:
  - a page whose first non-head line begins with Index / Contents / References / Notes / Bibliography / Glossary, or
  - a page with >= 15 non-empty lines of which more than half end in a page number or have <= 3 words (index and TOC layout).
Anchored edits with a before/after check; refuses any input that is not the v0.4.1 text of record.
Usage: python patch_v1019c.py   (in the repo root)
"""
import hashlib, re, sys
P = "hh_reading_extract.py"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "v0.4.1" in s[:60] and h0 == "263bbdb24d67", f"input is not hh_reading_extract.py v0.4.1 of record ({len(s)} chars, {h0})"
A1 = "            chap[p] = bool(CHAP.search(lead[:400]))\n"
B1 = A1 + (
    "            lines = [ln.strip() for ln in b.split(\"\\n\") if ln.strip() and ln.strip().lower() not in heads]\n"
    "            idxish = sum(1 for ln in lines if re.search(r\"\\d{1,3}\\s*$\", ln) or len(ln.split()) <= 3) / max(len(lines), 1)\n"
    "            head0 = re.sub(r\"[^a-z]\", \"\", (lines[0].split()[0] if lines else \"\").lower())\n"
    "            if (len(lines) >= 15 and idxish > 0.5) or head0 in (\"index\", \"contents\", \"references\", \"notes\", \"bibliography\", \"glossary\"):\n"
    "                score[p] = 0.0; chap[p] = False; back.add(p)   # v0.4.2: back matter is not content\n")
A2 = "        vec, spans, score, chap = {}, {}, {}, {}\n"
B2 = "        vec, spans, score, chap = {}, {}, {}, {}; back = set()\n"
A3 = 'print(f"{os.path.basename(f)}: {len(pg)} pages; {len(heads)} running head(s) ignored; '
B3 = 'print(f"{os.path.basename(f)}: {len(pg)} pages; {len(heads)} running head(s) ignored; {len(back)} back-matter page(s) dropped; '
A4 = 'r"""hh_reading_extract.py v0.4.1 -- 2026-10-13 CEAR v1.0.19\n'
B4 = 'r"""hh_reading_extract.py v0.4.2 -- 2026-10-13 CEAR v1.0.19 (v0.4.1 + patch_v1019c: back matter -- index, contents, references, notes -- dropped from score and chapter test)\n'
A5 = '        else: body = " ".join(random.choice(filler) for _ in range(150))\n'
B5 = ('        elif p == 40: body = "Index\\n" + "\\n".join(f"{w}, {i*3+1}, {i*3+7}" for i, w in enumerate(dom * 3))   # index page: dense in every key term\n'
      + A5)
A6 = "    assert len(I) <= 12 and I.chars.sum() <= 2 * LIMIT\n"
B6 = A6 + '    assert 40 not in set(I.page), "index page selected -- back-matter filter failed"\n'
for a, b in ((A1, B1), (A2, B2), (A3, B3), (A4, B4), (A5, B5), (A6, B6)):
    assert s.count(a) == 1, f"anchor not found once: {a[:60]!r}"
    s = s.replace(a, b)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"hh_reading_extract.py {h0} -> {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars, v0.4.2")
