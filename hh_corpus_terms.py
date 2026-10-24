r"""hh_corpus_terms.py v0.1.2 -- 2026-10-13 CEAR v1.0.20
Corpus analysis of text_lit/: what each large or previously locked PDF is about, in its own words, so that the
--question strings for hh_reading_extract.py come from the text and not from a priori vocabulary.
For every whole-document txt under text_lit/ (parts *.partK.txt, extracts/, terms/ skipped; own-paper exports
cear_8903_prelim*, hh_preliminary_analysis*, fig_* skipped; byte-identical duplicates under two roots or two filenames
profiled once and listed as dup_of; documents under 300 tokens listed as scanned/empty):
  - split on the "=== p.N ===" markers written by hh_pdf2txt.py;
  - count unigrams, bigrams, trigrams; n-grams are formed only inside runs of non-stop-words and never cross a
    sentence break, so "drivers wait at the terminal gate" yields "terminal gate", never "drivers wait terminal";
  - bigrams/trigrams present on >= 50% of a document's pages are BOILERPLATE (publisher footers, running heads the
    pdf2txt pass missed: Cengage on every Ahrens page, "Stull Practical Meteorology") and are listed, not ranked;
  - MathML read-aloud tokens (parenthesis, subscript, baseline, startfraction ...) are stop-words -- Puri 2024 is such a file;
  - salience = tf * log((N_docs + 1) / (df_docs + 0.5)) * sqrt(page_share)
      tf          occurrences in the document
      df_docs     documents in THIS corpus containing the term (what makes this book unlike the others we hold)
      page_share  fraction of the document's pages carrying the term (a term spread across chapters beats a table artefact)
  - the plain top-frequency list is kept too, because "most used" was the question.
Console output is forced to UTF-8 (cmd.exe cp1252 crashed on a non-breaking hyphen in a filename).
Writes
  inventory/corpus_terms_v1.csv          (doc, ngram, term, tf, df_docs, pages_hit, page_share, salience, rank_sal, rank_tf, first_pages)
  inventory/corpus_docs_v1.csv           one row per txt: root, pages, chars, tokens, types, tok_per_page, needs_ocr, parts, dup_of
  inventory/corpus_terms_summary_v1.md   per document: boilerplate, top salient and top frequent uni/bi/trigrams;
                                         split into corpus_terms_summary_v1.partK.md (<= 88k chars, document boundaries)
Usage: python hh_corpus_terms.py [--only substring] [--top 30] [--selftest]      Pure standard library.
"""
import os, re, sys, csv, math, hashlib, datetime as dt
from collections import Counter, defaultdict
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

VERSION = "v0.1.2"
HERE = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(HERE, "text_lit"); INV = os.path.join(HERE, "inventory")
PAGE = re.compile(r"^=== p\.(\d+) ===$", re.M)
TOK = re.compile(r"[a-z][a-z\-']{1,}")
MIN_TOK = 300        # below this a document is listed as scanned/empty, not profiled
BOILER_SHARE = 0.5   # an n-gram (n>=2) on at least this share of pages is boilerplate, not vocabulary
SKIPNAME = re.compile(r"^(fig_|terms|cear_8903_prelim|hh_preliminary_analysis)", re.I)
STOP = set("""a an the and or but if then than that this these those there here of in on at to for from by with without within
into onto over under above below between among through during before after about against as is are was were be been being
am do does did doing have has had having will would shall should can could may might must not no nor so such very too also
only own same other another each every all any both few more most some many much several little less least first second
third last next new old one two three four five six seven eight nine ten i you he she it we they me him her us them my your
his its our their mine yours hers ours theirs myself yourself himself herself itself ourselves themselves what which who whom
whose where when why how whether while because since until unless although though even yet still just already again further
once per via etc e.g i.e eg ie et al fig figure table chapter section page pp vol no vs cf see ibid op cit ed eds trans
however therefore thus hence moreover furthermore nevertheless nonetheless otherwise instead rather whereas upon
given using used use uses based shown show shows well often usually generally typically particularly especially
respectively approximately around nearly almost quite somewhat really actually simply merely largely
mainly mostly sometimes always never ever rarely seldom amongst along across toward towards behind beyond cannot
isbn copyright reserved rights printed press university inc ltd www http https com org edu pdf doi journal
new york london oxford cambridge example consider note let us obtain obtained gives give get following follows
called known case cases way ways due part parts number large small high low long short point points
parenthesis subscript superscript baseline startfraction endfraction startlayout endlayout upper normal comma equals minus plus
row endscripts underscript overscript modifyingabove brace bracket caret period column bold divided""".split())

def docs_in(txt_root, only=None):
    for r, ds, fs in os.walk(txt_root):
        ds[:] = sorted(d for d in ds if d not in ("extracts", "terms"))
        for f in sorted(fs):
            if not f.endswith(".txt") or re.search(r"\.part\d+\.txt$", f) or SKIPNAME.match(f): continue
            p = os.path.join(r, f); rel = os.path.relpath(p, txt_root)
            if only and only.lower() not in rel.lower(): continue
            yield rel, p

def pages_of(text):
    parts = PAGE.split(text)
    if len(parts) < 3:
        return [(i + 1, text[k:k + 3000]) for i, k in enumerate(range(0, len(text), 3000))]
    return [(int(parts[i]), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]

def ok(t):
    return len(t) > 2 and t not in STOP and not re.search(r"\d|'", t) and not t.startswith("-") and not t.endswith("-")

def tokens(page_text):
    """Tokens with None wherever a stop-word, debris token or sentence break sat; n-grams never span a None."""
    out = []
    for piece in re.split(r"[.;:!?()\[\]\"\u201c\u201d]+|\n{2,}", page_text.lower()):
        for t in TOK.findall(piece):
            out.append(t if ok(t) else None)
        out.append(None)
    return out

def ngrams(toks, n):
    grams, run = [], []
    for t in toks + [None]:
        if t is None:
            grams += [" ".join(run[i:i + n]) for i in range(len(run) - n + 1)]; run = []
        else:
            run.append(t)
    return grams

def profile(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    pages = pages_of(text)
    tf = {1: Counter(), 2: Counter(), 3: Counter()}
    pg = {1: defaultdict(set), 2: defaultdict(set), 3: defaultdict(set)}
    ntok = 0
    for pno, pt in pages:
        toks = tokens(pt); ntok += sum(t is not None for t in toks)
        for n in (1, 2, 3):
            grams = [g for g in ngrams(toks, n) if n == 1 or len(set(g.split())) == n]
            tf[n].update(grams)
            for g in set(grams): pg[n][g].add(pno)
    return dict(pages=len(pages), chars=len(text), tokens=ntok, tf=tf, pg=pg)

def main(only=None, top=30, txt_root=TXT, inv=INV, quiet=False):
    os.makedirs(inv, exist_ok=True)
    print(f"hh_corpus_terms {VERSION}")
    idx = {}
    ip = os.path.join(txt_root, "pdf_text_index_v1.csv")
    if os.path.exists(ip):
        for r in csv.DictReader(open(ip, encoding="utf-8")):
            idx[r.get("txt", "").replace("/", os.sep)] = r
    profs, seen, dups, thin = {}, {}, {}, []
    for rel, p in docs_in(txt_root, only):
        h = hashlib.sha1(open(p, "rb").read()).hexdigest()[:12]
        if h in seen:
            dups[rel] = seen[h]
            if not quiet: print(f"  {rel[:78]:78s}   dup of {seen[h][:50]}")
            continue
        pr = profile(p)
        if pr["tokens"] < MIN_TOK:
            thin.append((rel, pr["pages"], pr["tokens"]))
            if not quiet: print(f"  {rel[:78]:78s} {pr['pages']:5d} p {pr['tokens']:9d} tok   SKIPPED (scanned or empty)")
            continue
        seen[h] = rel; profs[rel] = pr
        if not quiet: print(f"  {rel[:78]:78s} {pr['pages']:5d} p {pr['tokens']:9d} tok")
    N = len(profs)
    if N == 0: print("no documents under", txt_root); return
    df = {1: Counter(), 2: Counter(), 3: Counter()}
    for pr in profs.values():
        for n in (1, 2, 3): df[n].update(pr["tf"][n].keys())
    rows, docrows, md, nboiler = [], [], [], 0
    md.append(f"# corpus_terms_v1 ({VERSION}) -- {N} distinct documents under text_lit/, {dt.datetime.now():%Y-%m-%d %H:%M}\n")
    md.append("salience = tf * log((N+1)/(df+0.5)) * sqrt(page_share); df counts documents in this corpus; (tf/pages) after each "
              "salient term. BOILERPLATE lines are n-grams on >= 50% of pages: strip them in pdf2txt, never grep them. "
              "Terms are grep targets for hh_reading_extract.py, not prose.\n")
    for rel in sorted(profs):
        pr = profs[rel]; P = max(pr["pages"], 1); meta = idx.get(rel, {})
        docrows.append(dict(doc=rel, root=rel.split(os.sep)[0], pages=pr["pages"], chars=pr["chars"], tokens=pr["tokens"],
                            types=len(pr["tf"][1]), tok_per_page=round(pr["tokens"] / P), needs_ocr=meta.get("needs_ocr", ""),
                            parts=meta.get("parts", ""), dup_of=""))
        md.append(f"\n## {rel}\n{pr['pages']} pages, {pr['tokens']:,} tokens ({round(pr['tokens'] / P)}/page), {len(pr['tf'][1]):,} types\n")
        for n, lab in ((1, "unigrams"), (2, "bigrams"), (3, "trigrams")):
            minf = 3 if n == 1 else 2
            boiler = {g for g in pr["tf"][n] if n > 1 and P >= 20 and len(pr["pg"][n][g]) / P >= BOILER_SHARE}
            if boiler and n == 2:
                nboiler += 1
                md.append("- BOILERPLATE: " + "; ".join(sorted(boiler, key=lambda g: -pr["tf"][n][g])[:12]))
            sal = {g: c * math.log((N + 1) / (df[n][g] + 0.5)) * math.sqrt(len(pr["pg"][n][g]) / P)
                   for g, c in pr["tf"][n].items() if c >= minf and g not in boiler}
            by_sal = sorted(sal, key=sal.get, reverse=True)
            by_tf = [g for g, c in pr["tf"][n].most_common() if c >= minf and g not in boiler]
            rank_sal = {g: i + 1 for i, g in enumerate(by_sal)}; rank_tf = {g: i + 1 for i, g in enumerate(by_tf)}
            for g in dict.fromkeys(by_sal[:top * 2] + by_tf[:top * 2]):
                pgs = sorted(pr["pg"][n][g])
                rows.append(dict(doc=rel, ngram=n, term=g, tf=pr["tf"][n][g], df_docs=df[n][g], pages_hit=len(pgs),
                                 page_share=round(len(pgs) / P, 3), salience=round(sal.get(g, 0), 2),
                                 rank_sal=rank_sal.get(g, ""), rank_tf=rank_tf.get(g, ""), first_pages=" ".join(map(str, pgs[:6]))))
            md.append(f"- {lab}, salient: " + "; ".join(f"{g} ({pr['tf'][n][g]}/{len(pr['pg'][n][g])})" for g in by_sal[:top]))
            md.append(f"- {lab}, frequent: " + "; ".join(f"{g} ({pr['tf'][n][g]})" for g in by_tf[:top]))
    for rel, of in dups.items():
        docrows.append(dict(doc=rel, root=rel.split(os.sep)[0], pages="", chars="", tokens="", types="", tok_per_page="",
                            needs_ocr="", parts="", dup_of=of))
    for rel, pg_, tk in thin:
        docrows.append(dict(doc=rel, root=rel.split(os.sep)[0], pages=pg_, chars="", tokens=tk, types="", tok_per_page="",
                            needs_ocr="True", parts="", dup_of=""))
    with open(os.path.join(inv, "corpus_terms_v1.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(os.path.join(inv, "corpus_docs_v1.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(docrows[0].keys())); w.writeheader(); w.writerows(docrows)
    text = "\n".join(md)
    open(os.path.join(inv, "corpus_terms_summary_v1.md"), "w", encoding="utf-8").write(text)
    for old in [x for x in os.listdir(inv) if re.match(r"corpus_terms_summary_v1\.part\d+\.md$", x)]:
        os.remove(os.path.join(inv, old))
    k = 1
    if len(text) > 90_000:
        part = []
        for block in text.split("\n## "):
            if part and sum(map(len, part)) + len(block) > 88_000:
                open(os.path.join(inv, f"corpus_terms_summary_v1.part{k}.md"), "w", encoding="utf-8").write("\n## ".join(part)); part, k = [], k + 1
            part.append(block)
        open(os.path.join(inv, f"corpus_terms_summary_v1.part{k}.md"), "w", encoding="utf-8").write("\n## ".join(part))
    print(f"\n{N} docs profiled ({len(dups)} duplicates folded, {len(thin)} skipped as scanned/empty, {nboiler} with boilerplate); "
          f"{sum(p['tokens'] for p in profs.values()):,} tokens; {len(rows)} term rows; summary {len(text):,} chars in {k} part(s)")
    print(f"wrote {inv}\\corpus_terms_v1.csv, corpus_docs_v1.csv, corpus_terms_summary_v1*.md")

def selftest():
    import tempfile
    global MIN_TOK; MIN_TOK = 20
    d = tempfile.mkdtemp(); tr = os.path.join(d, "text_lit", "repo"); os.makedirs(tr); os.makedirs(os.path.join(d, "text_lit", "zz_dbx"))
    a = "\n\n".join(f"=== p.{i} ===\nThe Gaussian plume model gives ground-level concentration downwind of a stack. "
                    f"Plume rise and stability class set the effective height. Page {i} of the workbook." for i in range(1, 7))
    b = "\n\n".join(f"=== p.{i} ===\nDrayage drivers wait at the terminal gate; detention time is unpaid. "
                    f"Owner-operators bear the turn time. The appointment system changes queue length. {i}" for i in range(1, 7))
    c = "\n\n".join(f"=== p.{i} ===\nCengage Learning reserves the right to remove content. "
                    + ("Hail suppression radar storm." if i <= 10 else "Snow cover days.") for i in range(1, 25))
    open(os.path.join(tr, "a.txt"), "w", encoding="utf-8").write(a)
    open(os.path.join(tr, "a.part1.txt"), "w", encoding="utf-8").write(a[:50])
    open(os.path.join(tr, "b.txt"), "w", encoding="utf-8").write(b)
    open(os.path.join(tr, "c.txt"), "w", encoding="utf-8").write(c)
    open(os.path.join(d, "text_lit", "zz_dbx", "b_copy.txt"), "w", encoding="utf-8").write(b)
    open(os.path.join(tr, "scan.txt"), "w", encoding="utf-8").write("=== p.1 ===\n\n=== p.2 ===\n")
    open(os.path.join(tr, "fig_map.txt"), "w", encoding="utf-8").write("=== p.1 ===\nmap caption plume plume plume")
    main(txt_root=os.path.join(d, "text_lit"), inv=os.path.join(d, "inventory"), top=10, quiet=True)
    rows = list(csv.DictReader(open(os.path.join(d, "inventory", "corpus_terms_v1.csv"), encoding="utf-8")))
    assert {r["doc"] for r in rows} == {os.path.join("repo", x) for x in ("a.txt", "b.txt", "c.txt")}
    ta = {r["term"]: r for r in rows if r["doc"].endswith("a.txt")}
    assert ta["plume"]["df_docs"] == "1" and ta["plume"]["pages_hit"] == "6" and "gaussian plume" in ta and "ground-level concentration" in ta
    tb = {r["term"]: r for r in rows if r["doc"].endswith("b.txt")}
    assert "turn time" in tb and "detention" in tb and "terminal gate" in tb, list(tb)[:30]
    assert "drivers wait terminal" not in tb and "wait terminal" not in tb
    tc = {r["term"] for r in rows if r["doc"].endswith("c.txt")}
    assert "cengage learning" not in tc and "hail suppression" in tc, tc
    assert not any(w in STOP for r in rows for w in r["term"].split())
    dr = {r["doc"]: r for r in csv.DictReader(open(os.path.join(d, "inventory", "corpus_docs_v1.csv"), encoding="utf-8"))}
    assert dr[os.path.join("zz_dbx", "b_copy.txt")]["dup_of"].endswith("b.txt")
    assert dr[os.path.join("repo", "scan.txt")]["needs_ocr"] == "True" and not any("fig_map" in k for k in dr)
    print("selftest passed")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: selftest(); sys.exit()
    only = a[a.index("--only") + 1] if "--only" in a else None
    top = int(a[a.index("--top") + 1]) if "--top" in a else 30
    main(only=only, top=top)
