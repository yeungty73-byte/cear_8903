r"""hh_reading_terms.py v0.4.1 -- 2026-10-13 CEAR v1.0.19
Corpus-driven search terms, so the extraction is not steered by what the reader already expects to find (TL, 2026-10-12).
v0.4.1 (after TL's shelf run of v0.4, 2026-10-13 morning):
 a. SPLIT-PAIR REPAIR ON EVERY BOOK. Viscelli's text has `signifi cant', `diff erent' (glyph dropped WITH a space) while its
    overall ligature rate is normal, so v0.4's broken-book gate never reached it; and the glyph is present, the break follows it,
    so the join is plain concatenation. Pair repair now scans all books and tries the plain join before the five ligature
    insertions; the healthy-shelf dictionary still decides (joined word >= 10 on the healthy shelf; one half hardly occurs outside the pair).
 b. COHORT RULES: whitespace collapsed before matching (the Gross CBA file has a double space); ej and freight tested before
    airq so `2007 ... truck emissions ... gate appointment' is freight, not airq; `benefits agreement', `gross', `exactions',
    `development projects' added to ej.
 c. terms_run*.txt (TL's redirected console log, saved under text_lit/) excluded from the shelf.
v0.4 (supersedes v0.3 of 2026-10-12):
 1. LIGATURE ROOT CAUSE FIXED. The text layer holds the Unicode presentation glyphs U+FB00..FB04 (fi fl ffi ffl ff); the v0.3
    tokeniser only accepted A-Za-z, so `signiﬁcant' split into `signi' + `cant'. All text is NFKC-normalised before tokenising,
    which turns the glyphs back into letters. The corpus repair of v0.3 remains for the texts that truly lost the glyph
    (`coe icient', `land ll'), with the HEALTHY-SHELF DICTIONARY rule: a token or adjacent pair is repaired when the
    ligature-inserted word is common (>= 10) on books whose ligature-bearing-word rate is normal, and the broken form is rare
    (< 3) there. Map -> text_lit/terms/ligature_repairs_v2.csv.
 2. SELF-OUTPUT EXCLUDED: fig_*.txt, cear_8903_prelim.txt, hh_preliminary_analysis.txt, the Applied-Hydrology chapter
    reconstructions.
 3. NEAR-DUPLICATES: two books whose top-300 stems have Jaccard >= 0.85 and token and page counts within 3 percent are one
    book; the second is skipped and named in duplicates_v1.csv.
 4. COHORTS: each book is assigned a domain cohort from its path and title (ej, freight, airq, met, hydro, statmech, stats, policy,
    other); text_lit/terms/cohorts_v1.csv is written and text_lit/terms/cohorts_override.csv (slug,cohort), if present, wins.
    Keyness is computed twice: z_shelf against every other book, z_cohort against the other books of the same cohort (needs >= 2
    peers). z_cohort is what says what THIS book says that its own field does not.
 5. GENERIC DAMPING AND PROPER NOUNS: df_share = share of books using the stem >= 3 times; score = (z_cohort if available else
    z_shelf) * sqrt(1 - df_share). proper = 1 when >= 80 percent of the raw occurrences are capitalised.
 6. COHORT VOCABULARIES: text_lit/terms/cohort_<name>_terms.csv -- stems key to the cohort against the rest of the shelf.
 7. BIGRAMS get a specificity column (PMI) beside count; ranked by count * max(pmi, 0).
Unchanged from v0.3: page-by-page tokenising, built-in stop list, suffix stemmer with surface forms kept, boilerplate filter
(stem on > 60 percent of pages at about one per page), informative-Dirichlet log-odds (Monroe, Colaresi & Quinn 2008),
EMPTY guard, UTF-8 stdout, incremental index.
Usage: python hh_reading_terms.py            python hh_reading_terms.py --only Corburn      python hh_reading_terms.py --selftest
"""
import os, re, sys, glob, math, argparse, collections, unicodedata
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
table page press university york journal vol percent example indeed whereas http https www doi isbn copyright reserved rights eds edited
edition press inc ltd pp fig figs eq eqs section sections chapters""".split())
SUFFIX = [("ization", "ize"), ("isation", "ise"), ("ations", "ate"), ("ation", "ate"), ("tions", "t"), ("sions", "s"), ("tion", "t"), ("sion", "s"),
          ("nesses", ""), ("ness", ""), ("ments", ""), ("ment", ""), ("ities", "ity"), ("ing", ""), ("ies", "y"), ("ied", "y"), ("ers", "er"),
          ("ed", ""), ("es", ""), ("ly", ""), ("s", "")]
PAGE_SHARE = 0.60; LIGS = ("fi", "fl", "ff", "ffi", "ffl"); REPAIR = {}; PAIR = {}
EXCLUDE = re.compile(r"((^|/)fig_|(^|/)cear_8903_prelim|(^|/)hh_preliminary_analysis|(^|/)terms_run|Applied_hydrology\(reconstruction\)|Applied-Hydrology-Ch)", re.I)
COHORT_RULES = [  # (cohort, regex on lower-cased, whitespace-collapsed relative path); first match wins
    ("hydro",    r"flood|hydro"),
    ("statmech", r"statistical mechanics|statistical_mechanics|vortex|thermodynamics and statistical|irreversible phenomena"),
    ("ej",       r"dixie|toxic wastes|1987to|street science|corburn|community benefits|benefits agreement|cba|gross|exactions|development projects|citizen science|buckets|community impacts|global trade comes home|place-based|just sustainab|redlining|which came first|low-income|minority|justice|health effects of urban"),
    ("freight",  r"drayage|truck|trucking|big rig|jason|freight|gate appointment|appointment system|terminal gate|container|vessel|port access|mobility plan|san pedro|clean air action|parking|follow the money|trucker"),
    ("airq",     r"atmospheric chemistry\\|air pollution|air quality|air_quality|dispersion|aermod|plume|near-road|near_road|purpleair|tempo|tropomi|ultrafine|emission|monitoring tools|sensors|seinfeld|schulte|venkatram|clark|mensink"),
    ("stats",    r"bayesian|covariance|differences-in-differences|panel data|gneiting|clustering|spatial linear|explainable|schervish|robert|west|harrison|forecasting and dynamic|portfolio"),
    ("policy",   r"total mobility|plan|regulat|policy|local government"),
    ("met",      r"dbx_met|meteorolog|atmospher|weather|dynamics|thermodynamic|climat|ocean"),
]

def norm(txt): return unicodedata.normalize("NFKC", txt).replace("\u0002", " ").replace("\u00ad", "")
def raw_tokens(txt): return re.findall(r"[A-Za-z][A-Za-z\-']+", txt)
def lig_rate(tokens):
    n = sum(1 for w in tokens if len(w) >= 5); k = sum(1 for w in tokens if len(w) >= 5 and any(L in w for L in ("fi", "fl", "ff")))
    return k / max(n, 1)

def build_repairs(texts):
    """texts: {file: normalised text}. Healthy shelf = books whose ligature-bearing-word rate is >= 40 percent of the median.
    Token repairs: broken books only. Split-pair repairs: every book (v0.4.1)."""
    toks = {f: [w.lower() for w in raw_tokens(t)] for f, t in texts.items()}
    rates = {f: lig_rate(t) for f, t in toks.items() if len(t) > 2000}
    med = sorted(rates.values())[len(rates) // 2] if rates else 0.0
    healthy = {f for f, r in rates.items() if r >= 0.4 * med}
    H = collections.Counter()
    for f in healthy: H.update(toks[f])
    broken_books = [f for f in toks if f not in healthy]
    vocab = collections.Counter(); bigr = collections.Counter()
    for f in broken_books: vocab.update(toks[f])
    for f in toks: bigr.update(zip(toks[f], toks[f][1:]))
    rep, pair = {}, {}
    for w, n in vocab.items():
        if len(w) < 3 or H.get(w, 0) >= 3 or n < 2: continue
        best = None
        for i in range(0, len(w) + 1):
            for L in LIGS:
                c = w[:i] + L + w[i:]; m = H.get(c, 0)
                if m >= 10 and (best is None or m > best[1]): best = (c, m)
        if best: rep[w] = best[0]
    for (a, b), n in bigr.items():
        if n < 2 or len(a) < 2 or len(b) < 2: continue
        for L in ("",) + LIGS:   # "" = the glyph survived but a word-break followed it (`signifi cant', `diff erent')
            c = a + L + b; m = H.get(c, 0)
            if m >= 10 and min(H.get(a, 0) - n, H.get(b, 0) - n) < max(3, 0.02 * m): pair[(a, b)] = c; break   # one half is not a word outside this pair
    return rep, pair, sorted(os.path.basename(f) for f in broken_books), med

def stem(w):
    for a, b in SUFFIX:
        if w.endswith(a) and len(w) - len(a) + len(b) >= 4: return w[: -len(a)] + b
    return w

def tokens(txt):
    """yields (lower token, was_capitalised)"""
    raw = raw_tokens(txt); i = 0
    while i < len(raw):
        w0 = raw[i]; w = w0.lower()
        if i + 1 < len(raw) and (w, raw[i + 1].lower()) in PAIR: w = PAIR[(w, raw[i + 1].lower())]; i += 1
        w = REPAIR.get(w, w).strip("-'"); i += 1
        if len(w) < 4 or w in STOP or "--" in w: continue
        yield w, w0[:1].isupper()

def read_book(txt):
    pages = re.split(r"\n=== p\.\d+ ===\n", "\n" + txt)[1:] or [txt]
    c = collections.Counter(); cap = collections.Counter(); surf = collections.defaultdict(collections.Counter)
    big = collections.Counter(); perpage = collections.defaultdict(list)
    for pg in pages:
        prev = None; pc = collections.Counter()
        for w, up in tokens(pg):
            s = stem(w); c[s] += 1; cap[s] += int(up); surf[s][w] += 1; pc[s] += 1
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
    return c, cap, surf, big, n_pages, boiler

def keyness(c, other, alpha0=500.0, ref=None):
    """informative-Dirichlet log-odds z of each stem in c against counter `other`; prior from ref (default c+other)."""
    ref = ref if ref is not None else c + other; N = sum(ref.values()); n_i = sum(c.values()); n_j = sum(other.values()); z = {}
    for s, y in c.items():
        if y < 5: continue
        a_w = alpha0 * ref[s] / max(N, 1)
        d = math.log((y + a_w) / max(n_i + alpha0 - y - a_w, 1e-9)) - math.log((other[s] + a_w) / max(n_j + alpha0 - other[s] - a_w, 1e-9))
        z[s] = d / math.sqrt(1.0 / (y + a_w) + 1.0 / (other[s] + a_w))
    return z

def assign_cohort(relpath):
    p = re.sub(r"\s+", " ", relpath.replace("\\", "/").lower())
    for name, rx in COHORT_RULES:
        if re.search(rx, p): return name
    return "other"

def slug_of(f): return re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]

def main(a):
    root = a.root
    files = [f for f in glob.glob(os.path.join(root, "**", "*.txt"), recursive=True)
             if ".part" not in os.path.basename(f) and not set(("extracts", "terms")) & set(os.path.relpath(f, root).replace("\\", "/").split("/"))
             and not EXCLUDE.search(os.path.relpath(f, root).replace("\\", "/"))]
    if a.only: files = [f for f in files if a.only.lower() in f.lower()]
    files = sorted(files)
    if not files: raise SystemExit(f"no texts found under {root}/")
    out = os.path.join(root, "terms"); os.makedirs(out, exist_ok=True)
    texts = {f: norm(open(f, encoding="utf-8", errors="ignore").read()) for f in files}
    rep, pair, broken, med = build_repairs(texts); REPAIR.update(rep); PAIR.update(pair)
    pd.DataFrame([dict(broken=k, repaired=v) for k, v in rep.items()] + [dict(broken=f"{x} {y}", repaired=v) for (x, y), v in pair.items()],
                 columns=["broken", "repaired"]).to_csv(os.path.join(out, "ligature_repairs_v2.csv"), index=False)
    print(f"ligature glyphs: NFKC at read; median ligature-word rate {med:.4f}; {len(broken)} texts below 40% of it (short < 2000 tokens, or glyph-lost): {broken[:8]}{'...' if len(broken) > 8 else ''}")
    print(f"corpus repairs: {len(rep)} tokens on those, {len(pair)} split pairs shelf-wide -> terms/ligature_repairs_v2.csv")
    books = {}; dupes = []
    for f in files:
        c, cap, surf, big, n_pages, boiler = read_book(texts[f])
        top = set(s for s, _ in c.most_common(300)); n = sum(c.values()); dup = None
        for g, (c2, *_r, top2, n2) in books.items():
            if n2 and abs(n - n2) / max(n, n2, 1) <= 0.03 and abs(n_pages - _r[3]) <= max(2, 0.03 * n_pages) and len(top & top2) / max(len(top | top2), 1) >= 0.85: dup = g; break
        if dup: dupes.append(dict(skipped=os.path.relpath(f, root), kept=os.path.relpath(dup, root))); print(f"  near-duplicate skipped: {os.path.basename(f)}  ==  {os.path.basename(dup)}"); continue
        books[f] = (c, cap, surf, big, n_pages, boiler, top, n)
    pd.DataFrame(dupes, columns=["skipped", "kept"]).to_csv(os.path.join(out, "duplicates_v1.csv"), index=False)
    ov = {}
    op = os.path.join(out, "cohorts_override.csv")
    if os.path.exists(op): ov = dict(pd.read_csv(op)[["slug", "cohort"]].values)
    cohort = {f: ov.get(slug_of(f), assign_cohort(os.path.relpath(f, root))) for f in books}
    pd.DataFrame([dict(slug=slug_of(f), file=os.path.relpath(f, root), cohort=cohort[f], tokens=books[f][7], pages=books[f][4]) for f in books]).to_csv(os.path.join(out, "cohorts_v1.csv"), index=False)
    corpus = collections.Counter(); cc = collections.defaultdict(collections.Counter); df = collections.Counter(); nb = len(books)
    for f, (c, *_r) in books.items():
        corpus.update(c); cc[cohort[f]].update(c)
        for s, y in c.items():
            if y >= 3: df[s] += 1
    members = collections.Counter(cohort.values())
    print("cohorts:", dict(members))
    for name, cnt in cc.items():
        z = keyness(cnt, corpus - cnt, ref=corpus)
        T = pd.DataFrame([dict(stem=s, cohort=cnt[s], shelf=corpus[s], z=round(v, 2)) for s, v in z.items()], columns=["stem", "cohort", "shelf", "z"]).sort_values("z", ascending=False)
        T.to_csv(os.path.join(out, f"cohort_{name}_terms.csv"), index=False)
        print(f"  cohort {name} ({members[name]} books) key stems: " + ", ".join(T.head(12).stem))
    index = []
    for f, (c, cap, surf, big, n_pages, boiler, top, n_i) in books.items():
        slug = slug_of(f); other = corpus - c; zs = keyness(c, other, ref=corpus)
        peers = cc[cohort[f]] - c; has_peer = members[cohort[f]] >= 3
        zc = keyness(c, peers, ref=cc[cohort[f]]) if has_peer else {}
        rows = []
        for s, y in c.items():
            if y < 5: continue
            share = df[s] / max(nb, 1); base = zc.get(s, zs.get(s, 0.0)) if has_peer else zs.get(s, 0.0)
            rows.append(dict(stem=s, forms=";".join(w for w, _ in surf[s].most_common(3)), grep=surf[s].most_common(1)[0][0], book=y, shelf=corpus[s],
                             z_shelf=round(zs.get(s, 0.0), 2), z_cohort=(round(zc[s], 2) if s in zc else ""), df_share=round(share, 2),
                             proper=int(cap[s] / y >= 0.8), score=round(base * math.sqrt(max(1 - share, 0.0)), 2)))
        T = pd.DataFrame(rows, columns=["stem", "forms", "grep", "book", "shelf", "z_shelf", "z_cohort", "df_share", "proper", "score"]).sort_values("score", ascending=False)
        T.to_csv(os.path.join(out, f"{slug}_terms.csv"), index=False)
        cx = collections.Counter()
        for (x, y), k in big.items(): cx[x] += k; cx[y] += k
        Nb = max(sum(big.values()), 1)
        B = pd.DataFrame([dict(bigram=f"{x} {y}", count=k, pmi=round(math.log(k * Nb / (cx[x] * cx[y])), 2)) for (x, y), k in big.items() if k >= 4], columns=["bigram", "count", "pmi"])
        if len(B): B["rank"] = B["count"] * B["pmi"].clip(lower=0); B = B.sort_values("rank", ascending=False).head(300)
        B.to_csv(os.path.join(out, f"{slug}_bigrams.csv"), index=False)
        status = "ok" if len(T) else "EMPTY (scanned or near-empty text)"
        index.append(dict(slug=slug, file=os.path.relpath(f, root), cohort=cohort[f], cohort_scored=int(has_peer), tokens=n_i, pages=n_pages, boilerplate_stems=len(boiler), status=status))
        print(f"\n== {os.path.basename(f)} [{cohort[f]}{'' if has_peer else ', shelf-scored'}] ({n_i} tokens, {n_pages} pages, {len(boiler)} boilerplate) slug={slug}")
        if len(T):
            print("  key:", ", ".join(f"{r.grep}({r.score})" for r in T[T.proper == 0].head(25).itertuples()))
            pr = T[T.proper == 1].head(8)
            if len(pr): print("  proper:", ", ".join(pr.grep))
        else: print("  ", status)
        if len(B): print("  bigrams:", ", ".join(f"{r.bigram}({r.count})" for r in B.head(15).itertuples()))
        pd.DataFrame(index).to_csv(os.path.join(out, "terms_index_v1.csv"), index=False)
    print(f"\n{len(index)} books, {len(dupes)} near-duplicates skipped -> {out}/ (terms_index_v1.csv, cohorts_v1.csv, duplicates_v1.csv)")

def selftest():
    import tempfile, random
    d = tempfile.mkdtemp(); root = os.path.join(d, "text_lit"); os.makedirs(os.path.join(root, "repo", "literature")); os.makedirs(os.path.join(root, "dbx_met"))
    random.seed(1)
    def book(path, words, pages=30, head=None, lig=False, uniq=12, split=False):
        words = list(words) + [f"{os.path.basename(path)[:4].lower().strip()}word{i}" for i in range(uniq)]
        out = []
        for p in range(1, pages + 1):
            body = " ".join(random.choice(words) for _ in range(120))
            if lig: body = body.replace("fi", "\ufb01").replace("fl", "\ufb02")
            if split: body = body.replace("significant", "signifi cant").replace("different", "diff erent")
            out.append(f"=== p.{p} ===\n" + (f"{head}\n" if head else "") + body + "\n")
        open(path, "w", encoding="utf-8").write("\n".join(out))
    common = "the of and to in is that for with as this are from which were have significant different efficient traffic influence define office effect".split()
    ej = "community health knowledge resident asthma neighborhood justice exposure burden remedy".split()
    fr = "truck driver appointment chassis queue gate detention turn owner operator drayage terminal".split()
    met = "pressure temperature gradient vorticity geostrophic adiabatic lapse boundary layer turbulence".split()
    book(os.path.join(root, "repo", "literature", "Street Science (2005) Corburn.txt"), common * 3 + ej + ["streetscience"] * 2, head="RUNNING HEAD", lig=True)
    book(os.path.join(root, "repo", "literature", "Dumping in Dixie (2018) Bullard.txt"), common * 3 + ej + ["dixie"] * 2)
    book(os.path.join(root, "repo", "literature", "Toxic Wastes and Race (2007) UCC.txt"), common * 3 + ej + ["wastes"] * 2)
    book(os.path.join(root, "repo", "literature", "community  benefits agreements_ Making Development Projects (2002) Gross.txt"), common * 3 + ej)
    book(os.path.join(root, "repo", "literature", "The Big Rig (2016) Viscelli.txt"), common * 3 + fr, split=True)
    book(os.path.join(root, "repo", "literature", "2004 study of drayage (Report).txt"), common * 3 + fr, pages=12)
    book(os.path.join(root, "repo", "literature", "2007 Reducing port-related truck emissions The terminal gate appointment system.txt"), common * 3 + fr, pages=14)
    book(os.path.join(root, "dbx_met", "Mesoscale Dynamics (2008) Lin.txt"), common * 3 + met)
    book(os.path.join(root, "dbx_met", "Atmospheric Dynamics (2022) Achatz.txt"), common * 3 + met)
    book(os.path.join(root, "dbx_met", "Mid-Latitude Dynamics (2006) Martin.txt"), common * 3 + met)
    import shutil; shutil.copy(os.path.join(root, "dbx_met", "Atmospheric Dynamics (2022) Achatz.txt"), os.path.join(root, "dbx_met", "Atmospheric Dynamics (2022)  Achatz; U.txt"))
    open(os.path.join(root, "repo", "fig_map.txt"), "w").write("=== p.1 ===\nmap figure\n")
    open(os.path.join(root, "terms_run_v04.txt"), "w").write("console log\n" * 50)
    main(argparse.Namespace(root=root, only=None))
    T = pd.read_csv(os.path.join(root, "terms", "Street_Science_2005_Corburn_terms.csv"))
    V = pd.read_csv(os.path.join(root, "terms", "The_Big_Rig_2016_Viscelli_terms.csv"))
    idx = pd.read_csv(os.path.join(root, "terms", "terms_index_v1.csv")); dup = pd.read_csv(os.path.join(root, "terms", "duplicates_v1.csv"))
    rep = pd.read_csv(os.path.join(root, "terms", "ligature_repairs_v2.csv"))
    assert "signi" not in set(T.stem) and "cant" not in set(T.stem), "ligature glyph not normalised"
    assert "signifi" not in set(V.stem) and "erent" not in set(V.stem), "split pair not repaired on a healthy-rate book"
    assert {"signifi cant", "diff erent"} <= set(rep.broken), rep
    assert "head" not in set(T.stem) and "runn" not in set(T.stem), "boilerplate survived"
    assert len(dup) == 1, dup
    assert not any(idx.slug.str.startswith("fig_")) and not any(idx.slug.str.startswith("terms_run")), "self-output not excluded"
    co = dict(zip(idx.slug, idx.cohort))
    assert co["community_benefits_agreements_Making_Development_Projects_20"] == "ej", co
    assert co["2007_Reducing_port_related_truck_emissions_The_terminal_gate"] == "freight", co
    top = T[T.proper == 0].head(3).stem.tolist(); assert "streetscience" in top, top
    assert T.set_index("stem").loc["community", "z_shelf"] > T.set_index("stem").loc["community", "z_cohort"], "cohort keyness did not demote shared vocabulary"
    print("\nselftest passed:", d)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); ap.add_argument("--root", default="text_lit"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    selftest() if a.selftest else main(a)
