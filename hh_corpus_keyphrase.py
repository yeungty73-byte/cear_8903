#!/usr/bin/env python
r"""hh_corpus_keyphrase.py v0.1 -- CEAR 8903 (2026-10-17)
Corpus key-phrase miner for PDFs too large to attach or previously locked.
Purpose: derive grep seeds from the text itself, not from a priori domain words.

Per document d, candidate phrase a := maximal run of 1..4 content tokens between
stopwords/punctuation. Score(a,d) = log1p(Cvalue(a,d)) * log1p(G2(a; d vs rest)),
kept iff G2 > 10.83 (over-represented, p<.001), pages(a) >= 2, f(a) >= 3.
  Cvalue (Frantzi et al. 2000): log2(|a|+1) * (f(a) - mean f(b) over b superset a)
  G2 (Dunning 1993): 2*sum O ln(O/E), 2x2 table target-vs-background.
Outputs (tag T, stem S):
  met/kp_T_S_v1.csv                    term, n_tok, freq, pages, first_pages, G2, cvalue, score
  text_lit/grep/S_seeds_v1.txt         one literal per line  -> findstr /I /G:file
  text_lit/grep/S_regex_v1.txt         one regex per line    -> python re / grep -P
  text_lit/grep/S_seed_arg_v1.txt      semicolon list        -> hh_reading_graph.py --seed
Text: .txt/.md used as is; .pdf via PyMuPDF -> pypdf -> pdfminer (first that imports),
cached ASCII-only with form-feed page breaks in text_lit/kp_cache/S.txt.
Usage:
  python hh_corpus_keyphrase.py --selftest
  python hh_corpus_keyphrase.py --tag fr86a --top 40 FILE1.pdf FILE2.pdf ...
  python hh_corpus_keyphrase.py --tag fr86a --dir "Meteorological physics" --glob "*.pdf" --bg text_lit
"""
import argparse, glob, math, os, re, sys
from collections import Counter, defaultdict
import pandas as pd

STOP = set("""a about above after again against all also am an and any are as at be because been before being
below between both but by can could did do does doing down during each either etc few for from further had has have
having he her here hers him his how however i if in into is it its itself just may me might more most must my
neither no nor not of off on once only or other our ours out over own per same she should since so some such than
that the their them then there these they this those through thus to too under until up upon us very via was we were
what when where which while who whom why will with within without would yet you your fig figure table eq eqs equation
section chapter page pp et al ie eg see also use used using one two three first second new shown given thus hence
let such shall can cannot may might many much well often however therefore""".split())
TOK = re.compile(r"[a-z][a-z0-9\-]*[a-z0-9]|[a-z]")

def to_ascii(t):
    t = t.replace("\u2010", "-").replace("\u2011", "-").replace("\u00ad", "")
    t = re.sub(r"-\s*\n\s*", "", t)
    return re.sub(r"[^\x09\x0a\x0c\x20-\x7e]", " ", t)

def pdf_pages(path):
    try:
        import fitz
        with fitz.open(path) as d:
            return [p.get_text() for p in d]
    except ImportError:
        pass
    try:
        from pypdf import PdfReader
        return [(p.extract_text() or "") for p in PdfReader(path).pages]
    except ImportError:
        pass
    from pdfminer.high_level import extract_text
    return extract_text(path).split("\f")

def load_pages(path, cache="text_lit/kp_cache"):
    stem = os.path.splitext(os.path.basename(path))[0]
    if path.lower().endswith((".txt", ".md")):
        raw = open(path, "rb").read().decode("utf-8", "replace")
        pages = raw.split("\f") if "\f" in raw else [raw[i:i + 3000] for i in range(0, len(raw), 3000)]
        return stem, [to_ascii(p) for p in pages]
    os.makedirs(cache, exist_ok=True)
    cp = os.path.join(cache, stem + ".txt")
    if os.path.exists(cp) and os.path.getsize(cp) > 0:
        return stem, open(cp, encoding="ascii", errors="replace").read().split("\f")
    pages = [to_ascii(p) for p in pdf_pages(path)]
    open(cp, "w", encoding="ascii", errors="replace").write("\f".join(pages))
    return stem, pages

def candidates(page):
    out = []
    for chunk in re.split(r"[\.\,\;\:\(\)\[\]\{\}\?\!\"\'/=<>\+\*\|]|\n\s*\n", page.lower()):
        run = []
        for w in TOK.findall(chunk) + ["the"]:
            ok = w not in STOP and not w.isdigit() and len(w) > 2 and not re.fullmatch(r"[\d\-]+", w)
            if ok:
                run.append(w); continue
            for i in range(len(run)):
                for n in range(1, 5):
                    if i + n <= len(run):
                        out.append(" ".join(run[i:i + n]))
            run = []
    return out

def count_doc(pages):
    f, pg = Counter(), defaultdict(set)
    for k, p in enumerate(pages, 1):
        for c in candidates(p):
            f[c] += 1; pg[c].add(k)
    return f, pg

def g2(a, b, c, d):
    n = a + b + c + d; s = 0.0
    for o, e in ((a, (a + b) * (a + c) / n), (b, (a + b) * (b + d) / n), (c, (c + d) * (a + c) / n), (d, (c + d) * (b + d) / n)):
        if o > 0 and e > 0:
            s += o * math.log(o / e)
    return 2 * s if a / max(a + b, 1) > c / max(c + d, 1) else -2 * s

def cvalue(f):
    sup = defaultdict(list)
    for t in f:
        w = t.split()
        for n in range(1, len(w)):
            for i in range(len(w) - n + 1):
                sup[" ".join(w[i:i + n])].append(f[t])
    return {t: math.log2(len(t.split()) + 1) * (f[t] - (sum(sup[t]) / len(sup[t]) if sup[t] else 0)) for t in f}

def mine(docs, bg=None, top=40, min_f=3, min_pages=2):
    counts = {s: count_doc(p) for s, p in docs.items()}
    bgf = Counter()
    for p in (bg or {}).values():
        bgf.update(count_doc(p)[0])
    tot = {s: sum(c[0].values()) for s, c in counts.items()}
    res = {}
    for s, (f, pg) in counts.items():
        rest = Counter(bgf)
        for s2, (f2, _) in counts.items():
            if s2 != s:
                rest.update(f2)
        N1, N2 = tot[s], max(sum(rest.values()), 1)
        cv = cvalue(f); rows = []
        for t, a in f.items():
            if a < min_f or len(pg[t]) < min_pages:
                continue
            G = g2(a, N1 - a, rest.get(t, 0) + 0.5, N2)
            if G <= 10.83 or cv[t] <= 0:
                continue
            rows.append(dict(term=t, n_tok=len(t.split()), freq=a, pages=len(pg[t]),
                             first_pages=",".join(map(str, sorted(pg[t])[:8])), G2=round(G, 1),
                             cvalue=round(cv[t], 2), score=round(math.log1p(cv[t]) * math.log1p(G), 3)))
        df = pd.DataFrame(rows)
        if len(df):
            df = df.sort_values("score", ascending=False)
            keep = []
            for t in df.term:
                if not any(t != k and re.search(r"\b" + re.escape(t) + r"\b", k) for k in keep[:top]):
                    keep.append(t)
            df = df[df.term.isin(keep)].head(top)
        res[s] = df.reset_index(drop=True)
    return res

def rx(t):
    return r"\b" + r"[\s\-]+".join(re.escape(w) for w in t.split()) + r"s?\b"

def write(res, tag):
    os.makedirs("met", exist_ok=True); os.makedirs("text_lit/grep", exist_ok=True)
    for s, df in res.items():
        safe = re.sub(r"[^A-Za-z0-9]+", "_", s)[:60]
        df.to_csv(f"met/kp_{tag}_{safe}_v1.csv", index=False)
        terms = list(df.term) if len(df) else []
        open(f"text_lit/grep/{safe}_seeds_v1.txt", "w").write("\n".join(terms) + "\n")
        open(f"text_lit/grep/{safe}_regex_v1.txt", "w").write("\n".join(rx(t) for t in terms) + "\n")
        open(f"text_lit/grep/{safe}_seed_arg_v1.txt", "w").write(";".join(terms[:15]))
        print(f"{s[:70]:70s} terms {len(terms):3d} top: " + "; ".join(terms[:6]))

def selftest():
    import random
    random.seed(3)
    filler = "the model is shown in the figure and the result is given in the table for the case".split()
    def doc(planted, n=12):
        pages = []
        for k in range(n):
            w = [random.choice(filler) for _ in range(200)]
            for p in planted:
                for _ in range(3):
                    w.insert(random.randrange(len(w)), ". " + p + " .")
            pages.append(" ".join(w))
        return pages
    docs = {"A": doc(["line source dispersion", "plume spread", "monin obukhov length"]),
            "B": doc(["drayage truck", "terminal gate appointment", "chassis pool"]),
            "C": doc(["environmental justice", "community benefits agreement", "siting decision"])}
    r = mine(docs, top=10)
    for s, planted in (("A", ["line source dispersion", "plume spread", "monin obukhov length"]),
                       ("B", ["drayage truck", "terminal gate appointment", "chassis pool"])):
        got = list(r[s].term[:6])
        assert all(p in got for p in planted), (s, got)
        assert not any(t in ("model", "result", "figure") for t in got), got
    assert re.search(rx("plume spread"), "the plume-spreads grow")
    print("selftest ok: planted phrases ranked top-6 in each document; filler excluded; regex tolerant of hyphen and plural")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*"); ap.add_argument("--dir"); ap.add_argument("--glob", default="*.pdf")
    ap.add_argument("--bg", help="directory of .txt background texts"); ap.add_argument("--tag", default="kp")
    ap.add_argument("--top", type=int, default=40); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); sys.exit()
    paths = list(a.files) + (sorted(glob.glob(os.path.join(a.dir, "**", a.glob), recursive=True)) if a.dir else [])
    docs = {}
    for p in paths:
        try:
            s, pg = load_pages(p); docs[s] = pg; print(f"loaded {s[:60]} pages {len(pg)}", flush=True)
        except Exception as e:
            print(f"SKIP {p}: {type(e).__name__} {e}", flush=True)
    bg = {}
    if a.bg:
        for p in glob.glob(os.path.join(a.bg, "*.txt"))[:60]:
            s, pg = load_pages(p)
            if s not in docs:
                bg[s] = pg
    write(mine(docs, bg, top=a.top), a.tag)
