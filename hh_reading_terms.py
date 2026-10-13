r"""hh_reading_terms.py v0.3 -- 2026-10-12 CEAR v1.0.19
Corpus-driven search terms, so the extraction is not steered by what the reader already expects to find (TL, 2026-10-12).
For every whole text under text_lit/ (not .partK files, not extracts/terms):
  1. LIGATURE REPAIR (v0.3), corpus-driven: PDF text loses the fi/fl/ff/ffi/ffl glyphs (`signi cant', `coef cient', `usion',
     `erential', `traf c'). Pass 1 counts every raw token on the shelf; a token, or an adjacent pair, is repaired to the
     ligature-inserted word when that word is itself common on the shelf (at least 20 times the broken form). The map is written to
     text_lit/terms/ligature_repairs_v1.csv for audit and for hh_pdf2txt to reuse.
  2. tokenise page by page, lower-case, drop a built-in English stop list and tokens shorter than 4 letters;
  3. stem by a small suffix table (surface forms kept beside each stem);
  4. BOILERPLATE FILTER: a stem on more than 60 percent of a book's pages AND about once per page (mean <= 2.5, CV < 0.45) is a running
     head or publisher's notice (Cengage in Ahrens, `scientist engineer' in Stull) and is dropped; a topic word on most pages but varying
     in count (`flood' in Sene) stays;
  5. keyness against the rest of the shelf: log-odds with informative Dirichlet prior (Monroe, Colaresi & Quinn 2008);
  6. DUPLICATES: a book held under two roots is read once, by file name;  7. collocations: adjacent kept surface tokens;
  8. EMPTY GUARD: a near-empty (scanned) text writes an empty table and is marked in the index instead of stopping the run;
  9. (v0.3) stdout forced to UTF-8 so a redirected run on Windows does not die on a non-ASCII stem; terms_index_v1.csv rewritten after
     every book so a crash leaves the index of what was done.
Writes text_lit/terms/<slug>_terms.csv, <slug>_bigrams.csv, terms_index_v1.csv, ligature_repairs_v1.csv.
Usage: python hh_reading_terms.py            python hh_reading_terms.py --only Corburn
"""
import os, re, sys, glob, math, argparse, collections
import pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
STOP = set("""a about above after again against all also although am among an and any are around as at back be because been before being below
between both but by came can cannot could did do does doing done down during each either else enough even ever every few first for from
further get give go goes going got had has have having he her here hers herself him himself his how however i if in into is it its itself
just keep know last least less let like likely made make many may me might more most much must my myself never new next no nor not now of
off often old on once one only onto or other others our ours ourselves out over own part per put rather said same say says see seem seen
several shall she should since so some something still such take than that the their theirs them themselves then there therefore these
they thing things this those though three through thus time to too toward two under until up upon us use used using very was way we well
were what when where whether which while who whom whose why will with within without would yet you your yours yourself chapter figure
table page press university york journal vol percent example indeed whereas http https www doi""".split())
SUFFIX = [("ization", "ize"), ("isation", "ise"), ("ations", "ate"), ("ation", "ate"), ("tions", "t"), ("sions", "s"), ("tion", "t"), ("sion", "s"),
          ("nesses", ""), ("ness", ""), ("ments", ""), ("ment", ""), ("ities", "ity"), ("ing", ""), ("ies", "y"), ("ied", "y"), ("ers", ""),
          ("ed", ""), ("es", ""), ("ly", ""), ("s", "")]
PAGE_SHARE = 0.60; LIGS = ("fi", "fl", "ff", "ffi", "ffl"); REPAIR = {}; PAIR = {}

def raw_tokens(txt): return [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z\-']+", txt)]

def build_repairs(files):
    vocab = collections.Counter(); bigr = collections.Counter()
    for f in files:
        t = raw_tokens(open(f, encoding="utf-8", errors="ignore").read()); vocab.update(t); bigr.update(zip(t, t[1:]))
    common = {w: n for w, n in vocab.items() if n >= 40}; rep, pair = {}, {}
    for w, n in vocab.items():
        if n > 2000 or len(w) < 3 or w in common and n >= 200: continue
        best = None
        for i in range(0, len(w) + 1):
            for L in LIGS:
                m = common.get(w[:i] + L + w[i:], 0)
                if m >= 20 * n and (best is None or m > best[1]): best = (w[:i] + L + w[i:], m)
        if best: rep[w] = best[0]
    for (a, b), n in bigr.items():
        if n < 3 or len(a) < 2 or len(b) < 2: continue
        for L in LIGS:
            m = common.get(a + L + b, 0)
            if m >= 20 * n: pair[(a, b)] = a + L + b; break
    return rep, pair

def stem(w):
    for a, b in SUFFIX:
        if w.endswith(a) and len(w) - len(a) + len(b) >= 4: return w[: -len(a)] + b
    return w

def tokens(txt):
    raw = raw_tokens(txt); i = 0
    while i < len(raw):
        w = raw[i]
        if i + 1 < len(raw) and (w, raw[i + 1]) in PAIR: w = PAIR[(w, raw[i + 1])]; i += 1
        w = REPAIR.get(w, w).strip("-'"); i += 1
        if len(w) < 4 or w in STOP or "--" in w: continue
        yield w

def read_book(f):
    txt = open(f, encoding="utf-8", errors="ignore").read()
    pages = re.split(r"\n=== p\.\d+ ===\n", "\n" + txt)[1:] or [txt]
    c = collections.Counter(); surf = collections.defaultdict(collections.Counter); big = collections.Counter(); perpage = collections.defaultdict(list)
    for pg in pages:
        prev = None; pc = collections.Counter()
        for w in tokens(pg):
            s = stem(w); c[s] += 1; surf[s][w] += 1; pc[s] += 1
            if prev: big[(prev, w)] += 1
            prev = w
        for s, k in pc.items(): perpage[s].append(k)
    n_pages = len(pages); boiler = set()
    if n_pages >= 20:
        for s, ks in perpage.items():
            if len(ks) > PAGE_SHARE * n_pages:
                m = sum(ks) / len(ks); sd = (sum((k - m) ** 2 for k in ks) / len(ks)) ** 0.5
                if m <= 2.5 and sd / m < 0.45: boiler.add(s)
    for s in boiler: del c[s]
    big = collections.Counter({k: v for k, v in big.items() if stem(k[0]) not in boiler and stem(k[1]) not in boiler})
    return c, surf, big, n_pages, boiler

def main(a):
    files = [f for f in glob.glob("text_lit/**/*.txt", recursive=True) if ".part" not in os.path.basename(f) and "extracts" not in f and "terms" not in f.replace("\\", "/").split("/")]
    if a.only: files = [f for f in files if a.only.lower() in f.lower()]
    seen, uniq = set(), []
    for f in sorted(files):
        b = os.path.basename(f).lower()
        if b in seen: print(f"  duplicate skipped: {f}"); continue
        seen.add(b); uniq.append(f)
    if not uniq: raise SystemExit("no texts found under text_lit/")
    os.makedirs("text_lit/terms", exist_ok=True)
    rep, pair = build_repairs(uniq); REPAIR.update(rep); PAIR.update(pair)
    pd.DataFrame([dict(broken=k, repaired=v) for k, v in rep.items()] + [dict(broken=f"{x} {y}", repaired=v) for (x, y), v in pair.items()], columns=["broken", "repaired"]).to_csv("text_lit/terms/ligature_repairs_v1.csv", index=False)
    print(f"ligature repairs: {len(rep)} tokens, {len(pair)} split pairs -> text_lit/terms/ligature_repairs_v1.csv")
    books = {f: read_book(f) for f in uniq}
    corpus = collections.Counter()
    for c, _, _, _, _ in books.values(): corpus.update(c)
    N_all = sum(corpus.values()); alpha0 = 500.0; index = []
    for f, (c, surf, big, n_pages, boiler) in books.items():
        slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]; n_i = sum(c.values()); other = corpus - c; n_j = sum(other.values()); rows = []
        for s, y in c.items():
            if y < 5: continue
            a_w = alpha0 * corpus[s] / N_all
            d = math.log((y + a_w) / max(n_i + alpha0 - y - a_w, 1e-9)) - math.log((other[s] + a_w) / max(n_j + alpha0 - other[s] - a_w, 1e-9))
            z = d / math.sqrt(1.0 / (y + a_w) + 1.0 / (other[s] + a_w))
            rows.append(dict(stem=s, book=y, corpus=corpus[s], z=round(z, 2), forms=";".join(w for w, _ in surf[s].most_common(3))))
        T = pd.DataFrame(rows, columns=["stem", "book", "corpus", "z", "forms"]).sort_values("z", ascending=False); T.to_csv(f"text_lit/terms/{slug}_terms.csv", index=False)
        B = pd.DataFrame([dict(bigram=f"{x} {y}", count=n) for (x, y), n in big.most_common(400) if n >= 4], columns=["bigram", "count"]); B.to_csv(f"text_lit/terms/{slug}_bigrams.csv", index=False)
        status = "ok" if len(T) else "EMPTY (scanned or near-empty text)"
        index.append(dict(slug=slug, file=os.path.relpath(f), tokens=n_i, pages=n_pages, boilerplate_stems=len(boiler), status=status))
        print(f"\n== {os.path.basename(f)}  ({n_i} tokens kept, {n_pages} pages, {len(boiler)} boilerplate stems dropped)  slug={slug}")
        if len(T): print("  key stems:", ", ".join(f"{r.forms.split(';')[0]}({r.z})" for r in T.head(30).itertuples()))
        else: print("  ", status)
        if len(B): print("  bigrams:  ", ", ".join(f"{r.bigram}({r.count})" for r in B.head(20).itertuples()))
        pd.DataFrame(index).to_csv("text_lit/terms/terms_index_v1.csv", index=False)
    print(f"\n{len(index)} books -> text_lit/terms/ (terms_index_v1.csv)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); main(ap.parse_args())
