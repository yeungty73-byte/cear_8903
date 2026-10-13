r"""hh_reading_extract.py v0.2 -- 2026-10-12 CEAR v1.0.19 (v0.1 + corpus-driven terms and page scoring)
The connector returns about 25,000 characters per read; whole 90,000-char parts arrive one-quarter read. This tool produces
page-anchored passages in files of <= 24,000 chars. v0.2 adds, at TL's suggestion, terms taken from the book's own vocabulary
(hh_reading_terms.py) instead of the reader's guesses, and a page score so the passages that reach the reader first are the pages
where the book's subject words are densest:
  --auto <slug>      terms = top --k stems (as their most common surface form) + top --kb bigrams from text_lit/terms/<slug>_*.csv
  --terms "a;b;c"    explicit terms (may be combined with --auto)
  --top-pages N      keep only the N pages with the highest key-term density (default 40), so a book yields 2-4 extract parts, not 47
Output: text_lit/extracts/<slug>__<tag>.partK.txt, each passage as [p.N | term] ..., and extract_index__<tag>.csv (term, hits, pages).
Usage: python hh_reading_extract.py "text_lit/repo/literature/Street Science*Corburn.txt" --auto Street_Science_Community_Knowledge_and_Environmental_Health_2005_Jason_Corburn --tag ej86auto --top-pages 40
"""
import os, sys, re, glob, argparse, collections
import pandas as pd
OUT = "text_lit/extracts"; LIMIT = 24000

def main(a):
    files = sorted(glob.glob(a.text))
    if not files: raise SystemExit(f"no file matches {a.text}")
    terms = [t.strip() for t in (a.terms or "").split(";") if t.strip()]
    if a.auto:
        T = pd.read_csv(f"text_lit/terms/{a.auto}_terms.csv"); terms += [str(r.forms).split(";")[0] for r in T.head(a.k).itertuples()]
        bp = f"text_lit/terms/{a.auto}_bigrams.csv"
        if os.path.exists(bp):
            B = pd.read_csv(bp); terms += [str(b) for b in B.head(a.kb).bigram]
    terms = list(dict.fromkeys(terms))
    if not terms: raise SystemExit("no terms: give --terms and/or --auto")
    os.makedirs(OUT, exist_ok=True); rows = []
    for f in files:
        txt = open(f, encoding="utf-8", errors="ignore").read(); slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        parts = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt); pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
        rx = {t: re.compile(r"\b" + re.escape(t).replace(r"\ ", r"\s+") , re.I) for t in terms}
        score = {p: sum(len(rx[t].findall(b)) for t in terms) / max(len(b), 1) * 1000 for p, b in pg.items()}
        keep = set(sorted(score, key=score.get, reverse=True)[: a.top_pages])
        passages = []; hits = collections.Counter(); pages = collections.defaultdict(set)
        for p in sorted(keep):
            b = pg[p]
            for t in terms:
                for m in rx[t].finditer(b):
                    s = max(0, m.start() - a.window); e = min(len(b), m.end() + a.window)
                    passages.append((p, t, b[s:e].replace("\n", " ").strip())); hits[t] += 1; pages[t].add(p)
        seen = set(); out = []
        for p, t, pas in passages:
            key = (p, pas[:100])
            if key in seen: continue
            seen.add(key); out.append(f"[p.{p} | {t}] {pas}")
        blob = "\n\n".join(out); k = 0
        for i in range(0, max(len(blob), 1), LIMIT):
            k += 1; open(os.path.join(OUT, f"{slug}__{a.tag}.part{k}.txt"), "w", encoding="utf-8").write(blob[i:i + LIMIT])
        for t in terms: rows.append(dict(file=os.path.basename(f), term=t, hits=hits[t], pages=";".join(map(str, sorted(pages[t])))[:160]))
        print(f"{os.path.basename(f)}: {len(keep)} pages kept of {len(pg)}, {len(out)} passages, {len(blob)} chars -> {k} part(s) {slug}__{a.tag}.partK.txt")
    I = pd.DataFrame(rows); I.to_csv(os.path.join(OUT, f"extract_index__{a.tag}.csv"), index=False); print(I.to_string(index=False))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text"); ap.add_argument("--terms"); ap.add_argument("--auto"); ap.add_argument("--k", type=int, default=25)
    ap.add_argument("--kb", type=int, default=12); ap.add_argument("--tag", default="x"); ap.add_argument("--window", type=int, default=400); ap.add_argument("--top-pages", type=int, default=40)
    main(ap.parse_args())
