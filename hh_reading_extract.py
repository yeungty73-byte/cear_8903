r"""hh_reading_extract.py v0.4.5 (strip list: STRIP_DEFAULT + text_lit/terms/strip_v1.csv applied to candidate terms) -- v0.4.4 -- 2026-10-13 CEAR v1.0.20 (v0.4.4: index pages opening "Index ..." and reference lists with >30% year-in-parentheses lines are back matter; v0.4.3 -- 2026-10-13 CEAR v1.0.19 (v0.4.1 + patch_v1019c/d: back matter -- standalone Index/Contents/Notes/References line on raw lines, or > 40% page-number-ended lines -- dropped from score and chapter test)
Page-anchored passages in files of <= 24,000 chars (what the connector returns whole), with terms taken from the book's own
vocabulary (hh_reading_terms.py v0.4+) and a four-stage screen so a book yields three to six parts, not ninety-two.
v0.4.1 (after TL's run of v0.4, 2026-10-13 morning):
 a. RUNNING HEADS ARE NOT CHAPTERS. v0.4 called 171 of Corburn's 282 pages `chapter-opening' because the all-caps running head
    matched. The all-caps alternative is gone; any line that opens more than 3 percent of pages is a running head and is removed before the test.
 b. .partK.txt INPUTS SKIPPED. A glob such as "2007 Toxic Wastes*.txt" also matched the thirteen 90,000-char parts and ran the
    extractor fourteen times (45 files). Parts are never inputs.
 c. PASSAGE CAP. A dense page is no longer written whole: --maxchars (default 4,000) per page; the window shrinks 350 -> 220 ->
    140 -> 90 until the merged windows fit, then the lowest-scoring windows are dropped; a page that is one solid hit
    yields its densest maxchars slice. UCC 2007's 8-9k-char pages were the case.
Stages: 1. TERMS: top --k stems by `score' (proper nouns excluded unless --proper), top --kb bigrams, optional --question overlay
(x2); --auto matches the terms file by substring of slug or file name. 2. PAGE SCORE: sum of weight * log(1 + hits) / log(20 + words).
One page = one passage. 3. MMR diversity (lambda 0.7) on term-hit vectors. 4. CHAPTER OPENINGS forced in (--chapters 3).
5. BUDGET: --budget parts of 24,000 chars (default 4); index CSV records page, reason, score, terms, chars.
Text is NFKC-normalised at read, so ligature glyphs match their letter forms.
Usage:
  python hh_reading_extract.py "text_lit/repo/literature/Street Science*Corburn.txt" --auto "Street Science" --tag ej86
  python hh_reading_extract.py --selftest
Output: text_lit/extracts/<slug>__<tag>.partK.txt and extract_index__<tag>.csv.
"""
import os, re, sys, glob, math, argparse, collections, unicodedata
import pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
LIMIT = 24000
CHAP = re.compile(r"^\s*(?:(?:chapter|part|section)\s+(?:\d{1,2}|[ivxlc]{1,5})\b|\d{1,2}\s*\n\s*[A-Z][^\n]{3,90}\n|\d{1,2}(?:\.\d{1,2})?\.?\s+[A-Z][A-Za-z ,:'\-]{6,90}\n)", re.I | re.M)

def norm(t): return unicodedata.normalize("NFKC", t).replace("\u0002", " ").replace("\u00ad", "")

def pick_terms(a, root):
    terms = {}
    for t in (a.terms or "").split(";"):
        if t.strip(): terms[t.strip().lower()] = 1.0
    if a.auto:
        idx = os.path.join(root, "terms", "terms_index_v1.csv"); cands = []
        if os.path.exists(idx):
            I = pd.read_csv(idx); m = I[I.slug.str.lower().str.contains(a.auto.lower(), regex=False) | I.file.str.lower().str.contains(a.auto.lower(), regex=False)]
            cands = [os.path.join(root, "terms", f"{s}_terms.csv") for s in m.slug]
        if not cands: cands = [p for p in glob.glob(os.path.join(root, "terms", "*_terms.csv")) if a.auto.lower() in os.path.basename(p).lower()]
        cands = [c for c in dict.fromkeys(cands) if os.path.exists(c)]
        if len(cands) != 1: raise SystemExit(f"--auto {a.auto!r} matches {len(cands)} terms files: {[os.path.basename(c) for c in cands][:6]}")
        T = pd.read_csv(cands[0]); print("terms from", os.path.basename(cands[0]))
        if "proper" in T and not a.proper: T = T[T.proper == 0]
        col = "score" if "score" in T else "z"; T = T.sort_values(col, ascending=False).head(a.k)
        top = max(float(T[col].max()), 1e-9)
        for r in T.itertuples():
            g = str(getattr(r, "grep", str(r.forms).split(";")[0])); terms.setdefault(g.lower(), max(0.2, float(getattr(r, col)) / top))
        bp = cands[0].replace("_terms.csv", "_bigrams.csv")
        if os.path.exists(bp):
            B = pd.read_csv(bp)
            if len(B):
                B = B.sort_values("rank" if "rank" in B else "count", ascending=False).head(a.kb)
                for b in B.bigram: terms.setdefault(str(b).lower(), 1.0)
    for q in (a.question or "").split(";"):
        if q.strip(): terms[q.strip().lower()] = 2.0
    terms = {t: w for t, w in terms.items() if t and t != "nan"}
    terms = strip_terms(terms, root, a.auto or "")
    if not terms: raise SystemExit("no terms: give --terms, --auto and/or --question")
    return terms

STRIP_DEFAULT = ("find", "find answer", "answer given", "check units", "sample application", "physics ok", "units ok", "check physics",
                 "units reasonable", "stull practical", "practical meteorology", "springer proceedings", "exposition", "hint")
def strip_terms(terms, root, slug_hint=""):
    """v-strip: drop pedagogy/boilerplate phrases from a candidate dict. Sources: STRIP_DEFAULT and, if present,
    <root>/terms/strip_v1.csv with columns phrase[,slug_regex]; a row applies to every book when slug_regex is empty."""
    rules = [(p, "") for p in STRIP_DEFAULT]
    fp = os.path.join(root, "terms", "strip_v1.csv")
    if os.path.exists(fp):
        try:
            S = pd.read_csv(fp).fillna("")
            rules += [(str(r.phrase).strip().lower(), str(getattr(r, "slug_regex", "")).strip()) for r in S.itertuples() if str(r.phrase).strip()]
        except Exception as e: print("strip_v1.csv unreadable, defaults only:", e)
    rx = [(re.compile(r"(?<![A-Za-z])" + re.escape(p) + r"(?![A-Za-z])"), sr) for p, sr in rules if p]
    keep, gone = {}, []
    for t, v in terms.items():
        hit = any(r.search(t) and (not sr or re.search(sr, slug_hint or "", re.I)) for r, sr in rx)
        if hit: gone.append(t)
        else: keep[t] = v
    if gone: print(f"strip list removed {len(gone)} candidate(s): {', '.join(sorted(set(gone))[:12])}{' ...' if len(set(gone)) > 12 else ''}")
    return keep

def compile_terms(terms):
    rx = {}
    for t in terms:
        if " " in t: rx[t] = re.compile(r"\b" + r"(?:\W+\w+){0,2}\W+".join(re.escape(w) for w in t.split()) + r"\w*", re.I)
        else: rx[t] = re.compile(r"\b" + re.escape(t) + r"\w*", re.I)
    return rx

def cosine(u, v):
    num = sum(u[k] * v[k] for k in u if k in v); du = math.sqrt(sum(x * x for x in u.values())); dv = math.sqrt(sum(x * x for x in v.values()))
    return num / (du * dv) if du and dv else 0.0

def merge_windows(b, spans, window):
    spans = sorted((max(0, s - window), min(len(b), e + window), w) for s, e, w in spans); out = []
    for s, e, w in spans:
        if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e); out[-1][2] += w
        else: out.append([s, e, w])
    return out

def passage(b, spans, window, maxchars):
    if len(b) <= maxchars: return b.strip()
    if not spans: return b[:maxchars].strip()
    for w in (window, 220, 140, 90):
        wins = merge_windows(b, spans, w)
        if sum(e - s for s, e, _ in wins) <= maxchars: break
    wins = sorted(wins, key=lambda x: -x[2]); keep = []; tot = 0
    for s, e, w in wins:
        if tot + (e - s) > maxchars: continue
        keep.append([s, e]); tot += e - s
    if keep: return " [...] ".join(b[s:e].strip() for s, e in sorted(keep))
    best = max((sum(w for s2, e2, w in spans if s <= s2 < s + maxchars), s) for s, _, _ in spans)[1]   # densest maxchars slice
    return b[best:best + maxchars].strip()

def main(a):
    root = a.root; terms = pick_terms(a, root); rx = compile_terms(terms)
    files = sorted(f for f in glob.glob(a.text) if not re.search(r"\.part\d+\.txt$", f)) if a.text else []
    if not files: raise SystemExit(f"no whole-text file matches {a.text}")
    out = os.path.join(root, "extracts"); os.makedirs(out, exist_ok=True); rows = []
    for f in files:
        txt = norm(open(f, encoding="utf-8", errors="ignore").read()); slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        parts = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt); pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)} or {1: txt}
        first = {p: next((ln.strip().lower() for ln in b.split("\n") if ln.strip()), "") for p, b in pg.items()}
        fcount = collections.Counter(first.values()); heads = {ln for ln, k in fcount.items() if ln and k > max(2, 0.03 * len(pg))}
        vec, spans, score, chap = {}, {}, {}, {}; back = set()
        for p, b in pg.items():
            v = {}; sp = []
            for t, r in rx.items():
                ms = list(r.finditer(b))
                if ms: v[t] = terms[t] * math.log(1 + len(ms)); sp += [(m.start(), m.end(), terms[t]) for m in ms]
            nw = len(b.split()); vec[p] = v; spans[p] = sp; score[p] = sum(v.values()) / math.log(20 + nw) if nw >= 40 else 0.0
            lead = "\n".join(ln for ln in b[:600].split("\n") if ln.strip().lower() not in heads)   # running heads removed before the test
            chap[p] = bool(CHAP.search(lead[:400]))
            raw = [ln.strip() for ln in b.split("\n") if ln.strip()]
            lines = [ln for ln in raw if ln.lower() not in heads]
            endnum = sum(1 for ln in lines if re.search(r"(\d{1,3}|\b[ivxl]{1,5})\s*$", ln)) / max(len(lines), 1)
            standalone = any(ln.lower() in ("index", "contents", "notes", "references", "bibliography", "glossary") or ln.lower().startswith("index ") for ln in raw)   # v0.4.3/v0.4.4: raw lines, before head removal
            yearrefs = sum(1 for ln in lines if re.search(r"\(\d{4}[a-z]?\)", ln)) / max(len(lines), 1)   # v0.4.4: reference lists
            if (len(lines) >= 8 and endnum > 0.4) or standalone or (len(lines) >= 8 and yearrefs > 0.3):
                score[p] = 0.0; chap[p] = False; back.add(p)   # v0.4.2: back matter is not content
        top = max(score.values()) if score else 1.0
        chosen = []; reason = {}
        for p in sorted((p for p in pg if chap[p]), key=score.get, reverse=True)[: a.chapters]:
            chosen.append(p); reason[p] = "chapter"
        cand = [p for p in pg if p not in reason and score[p] > 0]
        while cand and len(chosen) < a.pages:
            def mmr(p): return a.lam * score[p] / max(top, 1e-9) - (1 - a.lam) * max((cosine(vec[p], vec[q]) for q in chosen), default=0.0)
            p = max(cand, key=mmr); cand.remove(p)
            if mmr(p) <= 0: break
            chosen.append(p); reason[p] = "mmr"
        blob = []; total = 0; kept = []
        for p in sorted(chosen):
            body = passage(pg[p], spans[p], a.window, a.maxchars)
            hit = sorted({t for t in vec[p]}, key=lambda t: -vec[p][t])
            head = f"[p.{p} | {reason[p]} | score {score[p]:.2f} | {', '.join(hit[:8])}]"
            pas = head + "\n" + re.sub(r"[ \t]+", " ", body) + "\n"
            if total + len(pas) > a.budget * LIMIT: break
            blob.append(pas); total += len(pas); kept.append(p)
            rows.append(dict(file=os.path.basename(f), tag=a.tag, page=p, reason=reason[p], score=round(score[p], 3), chapter=int(chap[p]), terms=";".join(hit[:12]), chars=len(pas)))
        text = "\n".join(blob); k = 0
        for i in range(0, max(len(text), 1), LIMIT):
            k += 1; open(os.path.join(out, f"{slug}__{a.tag}.part{k}.txt"), "w", encoding="utf-8").write(text[i:i + LIMIT])
        left = [p for p in chosen if p not in kept]
        print(f"{os.path.basename(f)}: {len(pg)} pages; {len(heads)} running head(s) ignored; {len(back)} back-matter page(s) dropped; {sum(chap.values())} chapter-opening pages; {len(kept)} pages written "
              f"({sum(1 for p in kept if reason[p] == 'chapter')} chapter, {sum(1 for p in kept if reason[p] == 'mmr')} mmr); {len(text)} chars -> {k} part(s) {slug}__{a.tag}.partK.txt"
              + (f"; budget stopped before pages {left}" if left else ""))
    I = pd.DataFrame(rows, columns=["file", "tag", "page", "reason", "score", "chapter", "terms", "chars"]); I.to_csv(os.path.join(out, f"extract_index__{a.tag}.csv"), index=False)
    print(I.drop(columns=["file", "tag"]).to_string(index=False))
    return I

def selftest():
    import tempfile, random
    d = tempfile.mkdtemp(); root = os.path.join(d, "text_lit"); os.makedirs(os.path.join(root, "terms")); os.makedirs(os.path.join(root, "repo"))
    random.seed(3); filler = "the of and to in is that for with as this are from which were have people place city year".split()
    dom = "appointment queue chassis detention driver gate terminal turn owner operator".split()
    pages = []
    for p in range(1, 41):
        head = "THE BIG RIG\n"   # running head on every page
        if p in (1, 15, 30): body = f"Chapter {p // 15 + 1}\nWhy Drivers Wait\n" + " ".join(random.choice(filler) for _ in range(150))
        elif p == 7: body = " ".join(random.choice(filler + dom) for _ in range(1500))   # dense 9k-char page
        elif p % 4 == 0: body = " ".join(random.choice(filler + dom) for _ in range(160)).replace("fi", "\ufb01")
        elif p in (21, 22): body = " ".join(["appointment system turn time"] * 30 + filler * 5)
        elif p == 39: body = "Index\n" + "\n".join(f"{w}, {i*3+1}, {i*3+7}" for i, w in enumerate(dom * 3))   # index page: dense in every key term
        else: body = " ".join(random.choice(filler) for _ in range(150))
        pages.append(f"=== p.{p} ===\n{head}{body}\n")
    f = os.path.join(root, "repo", "The Big Rig (2016) Viscelli.txt"); open(f, "w", encoding="utf-8").write("\n".join(pages))
    open(os.path.join(root, "repo", "The Big Rig (2016) Viscelli.part1.txt"), "w", encoding="utf-8").write("\n".join(pages[:5]))
    slug = "The_Big_Rig_2016_Viscelli"
    pd.DataFrame(dict(stem=dom + ["smith"], forms=dom + ["smith"], grep=dom + ["smith"], score=[10 - i for i in range(11)], proper=[0] * 10 + [1])).to_csv(os.path.join(root, "terms", f"{slug}_terms.csv"), index=False)
    pd.DataFrame(dict(bigram=["appointment system", "turn time"], count=[30, 30], pmi=[3, 3], rank=[90, 90])).to_csv(os.path.join(root, "terms", f"{slug}_bigrams.csv"), index=False)
    pd.DataFrame(dict(slug=[slug], file=[os.path.relpath(f, root)])).to_csv(os.path.join(root, "terms", "terms_index_v1.csv"), index=False)
    a = argparse.Namespace(text=os.path.join(root, "repo", "The Big Rig*.txt"), terms=None, auto="Viscelli", question="detention", k=25, kb=12, tag="t", window=350, pages=12, chapters=2, budget=2, lam=0.7, proper=False, root=root, maxchars=4000)
    I = main(a)
    assert I.file.nunique() == 1, "part file was used as input"
    assert set(I[I.reason == "chapter"].page) <= {1, 15, 30} and (I.reason == "chapter").sum() == 2, I
    assert I.chapter.sum() <= 3, "running head counted as chapter opening"
    assert not (set(I.page) >= {21, 22}), "near-identical pages 21 and 22 both selected -- MMR failed"
    assert "smith" not in ";".join(I.terms), "proper noun leaked into terms"
    assert I.chars.max() <= 4000 + 200, I.chars.max()
    assert 7 in set(I.page) and int(I[I.page == 7].chars.iloc[0]) <= 4000 + 200, "dense page not capped"
    assert len(I) <= 12 and I.chars.sum() <= 2 * LIMIT
    assert 39 not in set(I.page), "index page selected -- back-matter filter failed"
    print("\nselftest passed:", d)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text", nargs="?"); ap.add_argument("--terms"); ap.add_argument("--auto"); ap.add_argument("--question")
    ap.add_argument("--k", type=int, default=25); ap.add_argument("--kb", type=int, default=12); ap.add_argument("--tag", default="x"); ap.add_argument("--window", type=int, default=350)
    ap.add_argument("--pages", type=int, default=14); ap.add_argument("--chapters", type=int, default=3); ap.add_argument("--budget", type=int, default=4); ap.add_argument("--maxchars", type=int, default=4000)
    ap.add_argument("--lam", type=float, default=0.7); ap.add_argument("--proper", action="store_true"); ap.add_argument("--root", default="text_lit"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
