r"""hh_reading_graph.py v0.2 -- 2026-10-13 CEAR v1.0.20. Phrase association graph over a book's own vocabulary.
v0.2 after TL's run of v0.1 (22:30 CDT), which copied the first build (raw co-count, cosine-normalised) and showed the defect
in the selftest and on four books: the ubiquitous stems won ("spatial", "aerosol", "wind", "model"), because a phrase on
every page meets every other phrase. Two changes:
  1. Edge weight is positive pointwise mutual information, log(c_ij N / (c_i c_j)) clipped at 0 with c_ij >= 2 -- association
     beyond chance. A phrase in most sentences co-occurs with everything at about its base rate and gets ~0 weight.
  2. The --question string is drawn only from phrases on at most --maxdf of pages (default 0.25): a phrase on 40% of pages
     cannot select pages, however central it is. The nodes table keeps every phrase, with a 'grep_ok' flag.
Also: 'bridge' = pagerank / sqrt(n_sent) -- high when a phrase matters more than its count says; Stull's pedagogy strings
(check units, find answer, sample application) and proceedings footers (mensink matthias, exclusive license) fail the df cap
or the PMI test and drop out of the question string without a stop list.
Method. Candidates V = top --k stems (grep forms) + top --kb bigrams from text_lit/terms (same files hh_reading_extract.py
--auto reads) + --terms. Text NFKC-normalised, split on === p.N === and into sentences; per sentence the set of distinct
phrases present; pair weight +1 per sentence. PMI as above; weighted PageRank, damping 0.85, power iteration to 1e-9.
Outputs (text_lit/graph/): <slug>__<tag>_nodes_v2.csv, <slug>__<tag>_edges_v2.csv (top --top-edges by PMI), and the printed
--question string: top --q hubs by PageRank among grep_ok phrases ; top --qb bridges not already among them.
Usage: python hh_reading_graph.py "text_lit/dbx_met/*/Spatial Linear Models*.txt" --auto Spatial_Linear --tag stat85a
       python hh_reading_graph.py --selftest
numpy, pandas, stdlib only.
"""
import os, re, sys, glob, argparse, itertools, unicodedata, collections
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
def norm(t): return unicodedata.normalize("NFKC", t).replace("\u0002", " ").replace("\u00ad", "")
def candidates(a, root):
    V = {}
    for t in (a.terms or "").split(";"):
        if t.strip(): V[t.strip().lower()] = "given"
    if a.auto:
        idx = os.path.join(root, "terms", "terms_index_v1.csv"); c = []
        if os.path.exists(idx):
            I = pd.read_csv(idx); m = I[I.slug.str.lower().str.contains(a.auto.lower(), regex=False) | I.file.str.lower().str.contains(a.auto.lower(), regex=False)]
            c = [os.path.join(root, "terms", f"{s}_terms.csv") for s in m.slug]
        if not c: c = [p for p in glob.glob(os.path.join(root, "terms", "*_terms.csv")) if a.auto.lower() in os.path.basename(p).lower()]
        c = [p for p in dict.fromkeys(c) if os.path.exists(p)]
        if len(c) != 1: raise SystemExit(f"--auto {a.auto!r} matches {len(c)} terms files: {[os.path.basename(x) for x in c][:6]}")
        T = pd.read_csv(c[0]); print("terms from", os.path.basename(c[0]))
        if "proper" in T and not a.proper: T = T[T.proper == 0]
        col = "score" if "score" in T else "z"; T = T.sort_values(col, ascending=False).head(a.k)
        for r in T.itertuples():
            g = str(getattr(r, "grep", str(r.forms).split(";")[0])).lower()
            if g and g != "nan": V.setdefault(g, "stem")
        bp = c[0].replace("_terms.csv", "_bigrams.csv")
        if os.path.exists(bp):
            B = pd.read_csv(bp)
            if len(B):
                B = B.sort_values("rank" if "rank" in B else "count", ascending=False).head(a.kb)
                for b in B.bigram: V.setdefault(str(b).lower(), "bigram")
    if not V: raise SystemExit("no candidates: give --auto and/or --terms")
    return V
def compile_terms(V):
    rx = {}
    for t in V:
        if " " in t: rx[t] = re.compile(r"\b" + r"(?:\W+\w+){0,2}\W+".join(re.escape(w) for w in t.split()) + r"\w*", re.I)
        else: rx[t] = re.compile(r"\b" + re.escape(t) + r"\w*", re.I)
    return rx
def units(txt, window):
    parts = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt); pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)} or {1: txt}
    for p, b in pg.items():
        if window:
            tok = b.split()
            for s in range(0, max(len(tok) - window + 1, 1), max(window // 2, 1)): yield p, " ".join(tok[s:s + window])
        else:
            for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", b):
                if len(sent) > 20: yield p, sent
    units.npages = len(pg)
def pagerank(W, d=0.85, tol=1e-9, it=500):
    n = W.shape[0]; s = W.sum(1); P = np.divide(W, s[:, None], out=np.zeros_like(W), where=s[:, None] > 0); r = np.ones(n) / n
    for _ in range(it):
        r2 = (1 - d) / n + d * (P.T @ r + r[s == 0].sum() / n)
        if np.abs(r2 - r).sum() < tol: return r2
        r = r2
    return r
def build(txt, rx, window):
    nodes = list(rx); ix = {t: i for i, t in enumerate(nodes)}; n = len(nodes)
    Wraw = np.zeros((n, n)); nsent = np.zeros(n); pages = collections.defaultdict(set); Nu = 0
    for p, u in units(txt, window):
        Nu += 1; present = [t for t, r in rx.items() if r.search(u)]
        for t in present: nsent[ix[t]] += 1; pages[t].add(p)
        for a, b in itertools.combinations(sorted(set(present)), 2): Wraw[ix[a], ix[b]] += 1; Wraw[ix[b], ix[a]] += 1
    exp = np.outer(nsent, nsent) / max(Nu, 1); ratio = np.divide(Wraw, exp, out=np.ones_like(Wraw), where=exp > 0)
    W = np.where(Wraw >= 2, np.log(np.clip(ratio, 1e-12, None)), 0.0); W = np.clip(W, 0, None)
    return nodes, Wraw, W, W.sum(1), nsent, pages, pagerank(W), units.npages
def main(a):
    root = a.root; V = candidates(a, root); rx = compile_terms(V)
    files = sorted(f for f in glob.glob(a.text) if not re.search(r"\.part\d+\.txt$", f))
    if not files: raise SystemExit(f"no whole-text file matches {a.text}")
    out = os.path.join(root, "graph"); os.makedirs(out, exist_ok=True)
    for f in files:
        with open(f, encoding="utf-8", errors="ignore") as fh: txt = norm(fh.read())
        slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        nodes, Wraw, W, deg, nsent, pages, pr, npg = build(txt, rx, a.window)
        N = pd.DataFrame(dict(phrase=nodes, kind=[V[t] for t in nodes], pagerank=pr, wdeg=deg.round(3), n_sent=nsent.astype(int),
                              n_pages=[len(pages[t]) for t in nodes], first_pages=[";".join(map(str, sorted(pages[t])[:6])) for t in nodes]))
        N["df_pages"] = (N.n_pages / max(npg, 1)).round(3); N["grep_ok"] = (N.df_pages <= a.maxdf) & (N.n_sent >= 3)
        N["bridge"] = N.pagerank / np.sqrt(N.n_sent.clip(lower=1)); N = N[N.n_sent > 0].sort_values("pagerank", ascending=False)
        E = [(nodes[i], nodes[j], int(Wraw[i, j]), round(float(W[i, j]), 4)) for i in range(len(nodes)) for j in range(i + 1, len(nodes)) if W[i, j] > 0]
        E = pd.DataFrame(sorted(E, key=lambda e: -e[3])[: a.top_edges], columns=["a", "b", "n_sent_together", "pmi"])
        N.to_csv(os.path.join(out, f"{slug}__{a.tag}_nodes_v2.csv"), index=False); E.to_csv(os.path.join(out, f"{slug}__{a.tag}_edges_v2.csv"), index=False)
        G = N[N.grep_ok]; hubs = list(G.phrase.head(a.q)); br = [t for t in G.sort_values("bridge", ascending=False).phrase if t not in hubs][: a.qb]
        print(f"{os.path.basename(f)}: {npg} pages, {len(nodes)} candidates, {int((nsent > 0).sum())} present, {int((W > 0).sum() // 2)} PMI edges; {int(N.grep_ok.sum())} grep-eligible (df <= {a.maxdf})")
        print(N.head(a.q + a.qb)[["phrase", "kind", "pagerank", "bridge", "n_sent", "df_pages", "grep_ok", "first_pages"]].to_string(index=False))
        print("top edges:", "; ".join(f"{r.a}--{r.b} ({r.pmi})" for r in E.head(8).itertuples()))
        print("--question \"" + ";".join(hubs + br) + "\"")
def selftest():
    import tempfile, random
    random.seed(7); d = tempfile.mkdtemp(); root = os.path.join(d, "text_lit"); os.makedirs(os.path.join(root, "terms")); os.makedirs(os.path.join(root, "repo"))
    filler = "the of and to in is that for with as this are from which were have people place year".split()
    topics = ["chassis", "appointment system", "queue", "owner operator", "detention"]; pages = []
    for p in range(1, 31):
        sents = []
        for _ in range(12):
            w = [random.choice(filler) for _ in range(8)]
            if random.random() < 0.5: w += ["turn time", random.choice(topics)]   # the hinge: meets every topic
            elif random.random() < 0.6: w += [random.choice(topics)]
            if random.random() < 0.9: w += ["diesel"]                               # ubiquitous, unselective
            sents.append(" ".join(w).capitalize() + ".")
        pages.append(f"=== p.{p} ===\n" + " ".join(sents) + "\n")
    f = os.path.join(root, "repo", "Big Rig fixture.txt"); open(f, "w", encoding="utf-8").write("\n".join(pages)); slug = "Big_Rig_fixture"
    pd.DataFrame(dict(stem=["chassis", "queue", "detention", "diesel", "smith"], forms=["chassis", "queue", "detention", "diesel", "smith"], grep=["chassis", "queue", "detention", "diesel", "smith"], score=[5, 4, 3, 2, 1], proper=[0, 0, 0, 0, 1])).to_csv(os.path.join(root, "terms", f"{slug}_terms.csv"), index=False)
    pd.DataFrame(dict(bigram=["appointment system", "turn time", "owner operator"], count=[20, 10, 20], rank=[60, 30, 60])).to_csv(os.path.join(root, "terms", f"{slug}_bigrams.csv"), index=False)
    pd.DataFrame(dict(slug=[slug], file=["repo/Big Rig fixture.txt"])).to_csv(os.path.join(root, "terms", "terms_index_v1.csv"), index=False)
    a = argparse.Namespace(text=os.path.join(root, "repo", "Big Rig*.txt"), terms=None, auto="Big_Rig", k=25, kb=12, tag="t", window=0, q=3, qb=2, top_edges=50, proper=False, root=root, maxdf=1.0)
    main(a)
    N = pd.read_csv(os.path.join(root, "graph", f"{slug}__t_nodes_v2.csv")).set_index("phrase")
    assert N.index[0] == "turn time", N.head()
    assert "smith" not in N.index, "proper noun leaked"
    assert N.loc["diesel", "n_sent"] > N.loc["turn time", "n_sent"] and N.loc["turn time", "pagerank"] > N.loc["diesel", "pagerank"], "PMI failed: the ubiquitous word outranked the hinge"
    a.maxdf = 0.25; a.tag = "t2"; main(a)
    N2 = pd.read_csv(os.path.join(root, "graph", f"{slug}__t2_nodes_v2.csv")).set_index("phrase")
    assert not N2.loc["diesel", "grep_ok"] and not N2.loc["turn time", "grep_ok"], "df cap failed"   # both on all 30 pages in this fixture
    print("\nselftest passed:", d)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text", nargs="?"); ap.add_argument("--auto"); ap.add_argument("--terms"); ap.add_argument("--tag", default="g")
    ap.add_argument("--k", type=int, default=40); ap.add_argument("--kb", type=int, default=40); ap.add_argument("--window", type=int, default=0); ap.add_argument("--maxdf", type=float, default=0.25)
    ap.add_argument("--q", type=int, default=12); ap.add_argument("--qb", type=int, default=6); ap.add_argument("--top-edges", dest="top_edges", type=int, default=200)
    ap.add_argument("--proper", action="store_true"); ap.add_argument("--root", default="text_lit"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
