r"""hh_pdf2txt.py v0.1 -- 2026-10-12 CEAR v1.0.19
Compress the PDFs the connector cannot carry (literature\, books\, dbx_met) into plain text the chat can read.
For each PDF: extract page text (PyMuPDF if installed, else pypdf), drop running heads/feet (lines repeated on
>= 40 percent of pages), collapse whitespace, de-hyphenate line breaks, and write
    text_lit/<root>/<relpath>.txt           one file per PDF, with "=== p.N ===" page markers kept (for citation by page)
    text_lit/<root>/<relpath>.partK.txt     90,000-char parts when the whole exceeds the ~100 KB connector limit
    text_lit/pdf_text_index_v1.csv          one row per PDF: pages, chars, chars/page, needs_ocr, parts, sha1 of the txt
needs_ocr = fewer than 200 extractable chars per page on average (scanned book); those are listed, not OCR'd here.
Nothing in the source folders is modified. Re-runs skip PDFs whose txt is newer than the PDF unless --force.
Usage: python hh_pdf2txt.py                       (three default roots, all PDFs)
       python hh_pdf2txt.py --only literature     (subfolder/name filter, substring match, case-insensitive)
       python hh_pdf2txt.py --force
"""
import os, sys, re, hashlib, datetime as dt
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
from collections import Counter
import pandas as pd
try:
    import fitz  # PyMuPDF
    def pages_of(p):
        with fitz.open(p) as d:
            return [pg.get_text("text") for pg in d]
except ImportError:
    from pypdf import PdfReader
    def pages_of(p):
        r = PdfReader(p, strict=False)
        return [(pg.extract_text() or "") for pg in r.pages]

ROOTS = {
    "repo":     r"C:\Users\TimothyLeung\cear_8903_repo",
    "dbx_cear": r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR",
    "dbx_met":  r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\Meteorological physics",
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text_lit")
PART = 90_000
SKIPDIR = {".git", "__pycache__", "text_lit"}

def clean(pages):
    lines = [[l.strip() for l in pg.splitlines() if l.strip()] for pg in pages]
    n = len(lines)
    edge = lambda pg: set(pg[:2] + pg[-2:])                 # running heads/feet live at the page edges only
    cnt = Counter(l for pg in lines for l in edge(pg) if len(l) < 90)
    boiler = {l for l, c in cnt.items() if n >= 5 and c >= 0.4 * n}
    out = []
    for i, pg in enumerate(lines, 1):
        e = edge(pg)
        keep = [l for l in pg if not (l in boiler and l in e) and not re.fullmatch(r"\d{1,4}", l)]
        txt = "\n".join(keep)
        txt = re.sub(r"(\w)-\n(\w)", r"\1\2", txt)            # de-hyphenate
        txt = re.sub(r"(?<![.:;!?])\n(?=[a-z,;])", " ", txt)  # join wrapped lines
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n{3,}", "\n\n", txt)
        out.append(f"=== p.{i} ===\n{txt.strip()}")
    return "\n\n".join(out)

def main(only=None, force=False):
    rows = []
    for tag, root in ROOTS.items():
        if not os.path.isdir(root):
            print(f"MISSING root {tag}: {root}"); continue
        for r, ds, fs in os.walk(root):
            ds[:] = [d for d in ds if d not in SKIPDIR]
            for f in fs:
                if not f.lower().endswith(".pdf"): continue
                p = os.path.join(r, f); rel = os.path.relpath(p, root)
                if only and only.lower() not in rel.lower(): continue
                dst = os.path.join(OUT, tag, rel[:-4] + ".txt")
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if not force and os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(p):
                    status = "kept"
                    txt = open(dst, encoding="utf-8").read(); npg = txt.count("=== p.")
                else:
                    try:
                        pages = pages_of(p)
                    except Exception as e:  # damaged file: record and move on
                        rows.append({"root": tag, "relpath": rel, "pages": 0, "chars": 0, "status": f"ERROR {type(e).__name__}"}); print(f"  ERROR {rel}: {e}"); continue
                    npg = len(pages); txt = clean(pages)
                    open(dst, "w", encoding="utf-8").write(txt); status = "written"
                    for old in [x for x in os.listdir(os.path.dirname(dst)) if x.startswith(os.path.basename(dst)[:-4] + ".part")]:
                        os.remove(os.path.join(os.path.dirname(dst), old))
                    if len(txt) > PART:
                        for k in range(0, len(txt), PART):
                            open(dst[:-4] + f".part{k // PART + 1}.txt", "w", encoding="utf-8").write(txt[k:k + PART])
                cpp = len(txt) / max(npg, 1)
                rows.append({"root": tag, "relpath": rel, "pdf_mb": round(os.path.getsize(p) / 2**20, 1), "pages": npg,
                             "chars": len(txt), "chars_per_page": round(cpp), "needs_ocr": cpp < 200,
                             "parts": -(-len(txt) // PART) if len(txt) > PART else 1,
                             "txt": os.path.relpath(dst, OUT), "sha1": hashlib.sha1(txt.encode()).hexdigest()[:12], "status": status})
                print(f"  {status:7s} {tag}:{rel[:70]:70s} {npg:4d} p {len(txt):8d} ch {'OCR?' if cpp < 200 else ''}")
    os.makedirs(OUT, exist_ok=True)
    I = pd.DataFrame(rows)
    I.to_csv(os.path.join(OUT, "pdf_text_index_v1.csv"), index=False)
    if len(I):
        print(f"\n{len(I)} PDFs; {int(I.needs_ocr.sum()) if 'needs_ocr' in I else 0} look scanned (needs_ocr); "
              f"{int((I.get('parts', pd.Series(dtype=int)) > 1).sum())} split into parts; total {I.chars.sum() / 1e6:.1f} M chars")
    print(f"wrote {OUT}\\pdf_text_index_v1.csv  ({dt.datetime.now():%Y-%m-%d %H:%M})")

if __name__ == "__main__":
    a = sys.argv[1:]
    only = a[a.index("--only") + 1] if "--only" in a else None
    main(only=only, force="--force" in a)
