r"""hh_reading_terms.py v0.1 -- 2026-10-12 CEAR v1.0.19
Corpus-driven search terms, so the extraction is not steered by what the reader already expects to find (TL, 2026-10-12).
For every text in text_lit/<root>/<folder>/*.txt (whole books only, not .partK files):
  1. tokenise, lower-case, drop a built-in English stop list and tokens shorter than 4 letters or with digits;
  2. stem by a small suffix table (plural, -ing, -ed, -tion/-sion, -ness, -ment, -ity) so `monitors/monitoring/monitored' pool;
  3. keyness of each stem in the book against the rest of the corpus: log-odds ratio with informative Dirichlet prior
     (Monroe, Colaresi & Quinn 2008) -- the words a book uses far more than its shelf-mates are its subject words;
  4. collocations: the most frequent adjacent pairs of kept tokens (bigrams) in the book;
  5. writes text_lit/terms/<slug>_terms.csv (stem, book count, corpus count, z-score, example surface forms) and
     text_lit/terms/<slug>_bigrams.csv; prints the top 30 of each.
hh_reading_extract.py v0.2 reads these files with --auto <slug> and uses the top-K as its terms, scoring pages by key-term density.
Usage: python hh_reading_terms.py                 (all whole books under text_lit/)
       python hh_reading_terms.py --only Corburn  (substring filter)
"""
import os, re, sys, glob, math, argparse, collections
import pandas as pd
STOP = set("""a about above after again against all also although am among an and any are around as at back be because been before being below
between both but by came can cannot could did do does doing done down during each either else enough even ever every few first for from
further get give go goes going got had has have having he her here hers herself him himself his how however i if in into is it its itself
just keep know last least less let like likely made make many may me might more most much must my myself never new next no nor not now of
off often old on once one only onto or other others our ours ourselves out over own part per put rather said same say says see seem seen
several shall she should since so some something still such take than that the their theirs them themselves then there therefore these
they thing things this those though three through thus time to too toward two under until up upon us use used using very was way we well
were what when where whether which while who whom whose why will with within without would yet you your yours yourself chapter figure
table page press university york journal vol percent example example also however indeed thus therefore whereas""".split())
SUFFIX = [("ization", "ize"), ("isation", "ise"), ("ations", "ate"), ("ation", "ate"), ("tions", "t"), ("sions", "s"), ("tion", "t"), ("sion", "s"),
          ("nesses", ""), ("ness", ""), ("ments", ""), ("ment", ""), ("ities", "ity"), ("ities", ""), ("ing", ""), ("ies", "y"), ("ied", "y"), ("ers", ""),
          ("ed", ""), ("es", ""), ("ly", ""), ("s", "")]

def stem(w):
    for a, b in SUFFIX:
        if w.endswith(a) and len(w) - len(a) + len(b) >= 4: return w[: -len(a)] + b
    return w

def tokens(txt):
    for w in re.findall(r"[A-Za-z][A-Za-z\-']+", txt):
        w = w.lower().strip("-'")
        if len(w) < 4 or w in STOP or "--" in w: continue
        yield w

def main(a):
    files = [f for f in glob.glob("text_lit/*/*/*.txt") + glob.glob("text_lit/*/*.txt") if ".part" not in f and "/extracts/" not in f.replace("\\", "/") and "/terms/" not in f.replace("\\", "/")]
    if a.only: files = [f for f in files if a.only.lower() in f.lower()]
    if not files: raise SystemExit("no texts found under text_lit/")
    os.makedirs("text_lit/terms", exist_ok=True)
    books = {}
    for f in files:
        c = collections.Counter(); surf = collections.defaultdict(collections.Counter); big = collections.Counter(); prev = None
        for w in tokens(open(f, encoding="utf-8", errors="ignore").read()):
            s = stem(w); c[s] += 1; surf[s][w] += 1
            if prev: big[(prev, s)] += 1
            prev = s
        books[f] = (c, surf, big)
    corpus = collections.Counter()
    for c, _, _ in books.values(): corpus.update(c)
    N_all = sum(corpus.values()); alpha0 = 500.0
    for f, (c, surf, big) in books.items():
        n_i = sum(c.values()); other = corpus - c; n_j = sum(other.values()); rows = []
        for s, y in c.items():
            if y < 5: continue
            a_w = alpha0 * corpus[s] / N_all
            d = math.log((y + a_w) / (n_i + alpha0 - y - a_w)) - math.log((other[s] + a_w) / (n_j + alpha0 - other[s] - a_w))
            var = 1.0 / (y + a_w) + 1.0 / (other[s] + a_w); z = d / math.sqrt(var)
            rows.append(dict(stem=s, book=y, corpus=corpus[s], z=round(z, 2), forms=";".join(w for w, _ in surf[s].most_common(3))))
        T = pd.DataFrame(rows).sort_values("z", ascending=False); slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        T.to_csv(f"text_lit/terms/{slug}_terms.csv", index=False)
        B = pd.DataFrame([dict(bigram=f"{x} {y}", count=n) for (x, y), n in big.most_common(400) if n >= 4]); B.to_csv(f"text_lit/terms/{slug}_bigrams.csv", index=False)
        print(f"\n== {os.path.basename(f)}  ({n_i} tokens kept)"); print("  key stems:", ", ".join(f"{r.forms.split(';')[0]}({r.z})" for r in T.head(30).itertuples()))
        print("  bigrams:  ", ", ".join(f"{r.bigram}({r.count})" for r in B.head(20).itertuples()) if len(B) else "  (none)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); main(ap.parse_args())
