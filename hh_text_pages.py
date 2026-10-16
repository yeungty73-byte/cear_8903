#!/usr/bin/env python
r"""hh_text_pages.py v0.1 (2026-10-16, CEAR v1.0.25) -- cut a page range out of a text layer so it travels whole (<= 40 KB) through the
connector. Page markers recognised: `=== p.N ===' (hh_pdf2txt), `[p.N |' (extracts), and form feeds (page N = N-th form feed + 1).
Usage: python hh_text_pages.py "BOOK.txt" FIRST LAST OUT.md     python hh_text_pages.py --selftest"""
import re, sys
def cut(t, a, b):
    for pat in (r"=== p\.(\d+) ===", r"\[p\.(\d+) \|"):
        ms = [(int(m.group(1)), m.start()) for m in re.finditer(pat, t)]
        if ms:
            s = [p for n, p in ms if n >= a]; e = [p for n, p in ms if n > b]
            if s: return t[s[0]:(e[0] if e else len(t))], pat
    pages = t.split("\f")
    if len(pages) > 1: return "\f".join(pages[a - 1:b]), "formfeed"
    return "", "none"
def main(f, a, b, out):
    t = open(f, encoding="utf-8", errors="replace").read(); x, how = cut(t, int(a), int(b))
    open(out, "w", encoding="utf-8").write(x); print(f"{out}: {len(x)} chars, pages {a}-{b}, markers {how}" + ("  (over 40 KB: split the range)" if len(x) > 40000 else ""))
def selftest():
    t = "=== p.1 ===\na\n=== p.2 ===\nb\n=== p.3 ===\nc"; x, how = cut(t, 2, 2); assert x.strip().endswith("b") and "c" not in x, x
    x, how = cut("[p.5 | x]\nq\n[p.6 | y]\nr", 6, 6); assert "r" in x and "q" not in x; x, how = cut("a\fb\fc", 2, 3); assert x == "b\fc"; print("selftest ok")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["--selftest"] else main(*sys.argv[1:5])
