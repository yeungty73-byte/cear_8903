r"""hh_reading_extract.py v0.1 -- 2026-10-12 CEAR v1.0.19
The connector returns about 25,000 characters per read, so a 90,000-char part arrives one-quarter read. This tool turns a text in
text_lit/ into page-anchored passages around the terms a section needs, in files of <= 24,000 chars that arrive whole.
For each term: every === p.N === page where the term occurs, the sentence window (+/- W chars) around each hit, the page number kept
on every passage so the note can cite it. Output: text_lit/extracts/<slug>__<termset>.partK.txt and an index CSV with hit counts per term.
Usage: python hh_reading_extract.py "text_lit/repo/literature/Street Science*Corburn.txt" --terms "burden of proof;co-produc;precaution;
       local knowledge;cumulative;monitor;air quality;street science" --tag ej86 [--window 450]
"""
import os, sys, re, glob, argparse
import pandas as pd
OUT = "text_lit/extracts"; LIMIT = 24000

def main(a):
    files = sorted(glob.glob(a.text))
    if not files: raise SystemExit(f"no file matches {a.text}")
    terms = [t.strip() for t in a.terms.split(";") if t.strip()]; os.makedirs(OUT, exist_ok=True); rows = []
    for f in files:
        txt = open(f, encoding="utf-8").read(); slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        pages = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt)   # ['', '1', text1, '2', text2, ...]
        pg = {int(pages[i]): pages[i + 1] for i in range(1, len(pages) - 1, 2)}
        passages = []
        for term in terms:
            rx = re.compile(re.escape(term), re.I); n = 0
            for p, body in pg.items():
                for m in rx.finditer(body):
                    s = max(0, m.start() - a.window); e = min(len(body), m.end() + a.window)
                    passages.append((p, term, body[s:e].replace("\n", " ").strip())); n += 1
            rows.append(dict(file=os.path.basename(f), term=term, hits=n, pages=";".join(str(p) for p in sorted({x[0] for x in passages if x[1] == term}))[:200]))
        passages.sort(key=lambda x: (x[0], x[1]))
        seen = set(); dedup = []
        for p, term, pas in passages:
            key = (p, pas[:120])
            if key in seen: continue
            seen.add(key); dedup.append(f"[p.{p} | {term}] {pas}")
        blob = "\n\n".join(dedup); k = 1
        for i in range(0, max(len(blob), 1), LIMIT):
            path = os.path.join(OUT, f"{slug}__{a.tag}.part{k}.txt"); open(path, "w", encoding="utf-8").write(blob[i:i + LIMIT]); k += 1
        print(f"{os.path.basename(f)}: {len(dedup)} passages, {len(blob)} chars -> {k - 1} extract part(s) as {slug}__{a.tag}.partK.txt")
    I = pd.DataFrame(rows); I.to_csv(os.path.join(OUT, f"extract_index__{a.tag}.csv"), index=False); print(I.to_string(index=False))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text"); ap.add_argument("--terms", required=True); ap.add_argument("--tag", default="x"); ap.add_argument("--window", type=int, default=450)
    main(ap.parse_args())
