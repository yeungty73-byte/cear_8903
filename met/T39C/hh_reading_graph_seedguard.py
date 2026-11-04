r"""hh_reading_graph.py v0.5.6 (protected clique members each survive; v0.5.5 (seed/given phrases exempt from the template-clique drop; v0.5.4 (strip list shared with hh_reading_extract v0.4.5) -- v0.5.3 (selftest tolerant of clique merges; local candidates from the seeds' own pages; v0.4.1 lift) -- 2026-10-13 CEAR v1.0.20 (v0.4.1: selftest fixture and assertions corrected, minlift 1.2). Phrase association graph over a book's own vocabulary.
v0.4 after the second comb (23:04 CDT): the seeded --question strings still carried each book's global hubs (thermo diagram,
aqueous phase), because a strong hub keeps most of its mass under a mild teleport, and the seeded extracts drifted to the book's
centre of gravity (Stull lost pp. 714-758, Seinfeld lost 772/875). v0.4 ranks the --question string by LIFT = seeded PageRank /
global PageRank, i.e. how much a phrase gains from the seed, which isolates the seeds' neighbourhood; phrases with lift below
--minlift (1.2) are not offered. Both PageRanks and the lift are written to the nodes table. The selftest assertion of v0.3
(seed must rank first) was wrong and is replaced: the seed must more than double, and its first neighbour must have the top lift.
v0.3: twins merged (Jaccard >= --twin), template cliques of >= 3 never-apart phrases dropped, seeded (personalised) PageRank.
v0.2: positive-PMI edges (association beyond chance), df cap for grep eligibility, bridge score.
Usage: python hh_reading_graph.py "text_lit/dbx_met/*/Spatial Linear Models*.txt" --auto Spatial_Linear --tag stat85a --seed "nugget effect;measurement error;haul road"
       python hh_reading_graph.py --selftest
numpy, pandas, stdlib only.
"""
import os, re, sys, glob, argparse, itertools, unicodedata, collections
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
def norm(t): return unicodedata.normalize("NFKC", t).replace("\u0002", " ").replace("\u00ad", "")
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

def candidates(a, root):
    V = {}
    for t in (a.terms or "").split(";"):
        if t.strip(): V[t.strip().lower()] = "given"
    for t in (a.seed or "").split(";"):
        if t.strip(): V.setdefault(t.strip().lower(), "seed")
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
    V = strip_terms(V, root, a.auto or "")
    if not V: raise SystemExit("no candidates: give --auto, --seed and/or --terms")
    return V
STOP = set('the of and to in is that for with as this are from which were have people place year a an at be by on or it its into than then there these those was will can may also not only such their they them we our one two three four more most other some any all each both when where while after before between over under about above below figure table section chapter example equation given find answer check units'.split())
def local_candidates(U, seeds, k):
    sx = [re.compile(r"\b" + r"(?:\W+\w+){0,2}\W+".join(re.escape(w) for w in s.split()) + r"\w*", re.I) if " " in s else re.compile(r"\b" + re.escape(s) + r"\w*", re.I) for s in seeds]
    pages = {p for p, u in U if any(r.search(u) for r in sx)}
    if not pages: return {}
    uni, bi = collections.Counter(), collections.Counter()
    for p, u in U:
        if p not in pages: continue
        tok = [w for w in re.findall(r"[a-z][a-z\-]{3,}", u.lower()) if w not in STOP]
        uni.update(tok); bi.update(" ".join(b) for b in zip(tok, tok[1:]))
    out = {}
    for w, _ in uni.most_common(k): out[w] = "local"
    for b, c in bi.most_common(k):
        if c >= 3: out[b] = "local"
    return out
def compile_terms(V):
    rx = {}
    for t in V:
        if " " in t: rx[t] = re.compile(r"\b" + r"(?:\W+\w+){0,2}\W+".join(re.escape(w) for w in t.split()) + r"\w*", re.I)
        else: rx[t] = re.compile(r"\b" + re.escape(t) + r"\w*", re.I)
    return rx
def units(txt, window):
    parts = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt); pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)} or {1: txt}
    out = []
    for p, b in pg.items():
        if window:
            tok = b.split()
            for s in range(0, max(len(tok) - window + 1, 1), max(window // 2, 1)): out.append((p, " ".join(tok[s:s + window])))
        else:
            for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", b):
                if len(sent) > 20: out.append((p, sent))
    return out, len(pg)
def pagerank(W, v=None, d=0.85, tol=1e-9, it=500):
    n = W.shape[0]; s = W.sum(1); P = np.divide(W, s[:, None], out=np.zeros_like(W), where=s[:, None] > 0)
    v = np.ones(n) / n if v is None else v / v.sum(); r = v.copy()
    for _ in range(it):
        r2 = (1 - d) * v + d * (P.T @ r + r[s == 0].sum() * v)
        if np.abs(r2 - r).sum() < tol: return r2
        r = r2
    return r
def occurrences(U, rx):
    S = {t: set() for t in rx}; pages = {t: set() for t in rx}
    for u_i, (p, u) in enumerate(U):
        for t, r in rx.items():
            if r.search(u): S[t].add(u_i); pages[t].add(p)
    return S, pages
def jac(a, b): return len(a & b) / max(len(a | b), 1)
def merge_twins_and_strip(S, V, thr):
    names = [t for t in S if S[t]]; merged = {}; boiler = []
    parent = {t: t for t in names}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a, b in itertools.combinations(names, 2):
        if jac(S[a], S[b]) >= thr: parent[find(a)] = find(b)
    groups = collections.defaultdict(list)
    for t in names: groups[find(t)].append(t)
    S2 = {}; kind = {}
    for g in groups.values():
        g = sorted(g, key=lambda t: (len(t), t))
        if len(g) >= 3:
            prot = [t for t in g if V.get(t) in ("seed", "given")]
            if not prot: boiler.append(";".join(g)); continue
            boiler.append(";".join(t for t in g if t not in prot) + " (kept: " + ";".join(prot) + ")"); g = sorted(prot, key=lambda t: (len(t), t))
            for t in g: S2[t] = S[t]; kind[t] = V[t]
            continue
        if len(g) == 2 and any(V[t] in ("seed", "given") for t in g):
            for t in g:
                S2[t] = S[t]; kind[t] = V[t]
            continue
        keep = g[0]; S2[keep] = set().union(*(S[t] for t in g)); kind[keep] = V[keep]
        if len(g) == 2: merged[keep] = g[1]
    return S2, kind, merged, boiler
def build(U, npg, S, seeds):
    nodes = list(S); ix = {t: i for i, t in enumerate(nodes)}; n = len(nodes); Nu = max(len(U), 1)
    nsent = np.array([len(S[t]) for t in nodes], float); Wraw = np.zeros((n, n))
    inv = collections.defaultdict(list)
    for t in nodes:
        for u in S[t]: inv[u].append(ix[t])
    for u, members in inv.items():
        for i, j in itertools.combinations(sorted(set(members)), 2): Wraw[i, j] += 1; Wraw[j, i] += 1
    exp = np.outer(nsent, nsent) / Nu; ratio = np.divide(Wraw, exp, out=np.ones_like(Wraw), where=exp > 0)
    W = np.clip(np.where(Wraw >= 2, np.log(np.clip(ratio, 1e-12, None)), 0.0), 0, None)
    pr_g = pagerank(W); pr_s = None
    if seeds:
        v = np.zeros(n)
        for s in seeds:
            if s in ix: v[ix[s]] = 1.0
        if v.sum() == 0: print("warning: none of the seeds occurs in the text; global PageRank used")
        else: pr_s = pagerank(W, v)
    return nodes, Wraw, W, nsent, pr_g, pr_s
def main(a):
    root = a.root; V = candidates(a, root); rx = compile_terms(V); seeds = [s.strip().lower() for s in (a.seed or "").split(";") if s.strip()]
    files = sorted(f for f in glob.glob(a.text) if not re.search(r"\.part\d+\.txt$", f))
    if not files: raise SystemExit(f"no whole-text file matches {a.text}")
    out = os.path.join(root, "graph"); os.makedirs(out, exist_ok=True)
    for f in files:
        with open(f, encoding="utf-8", errors="ignore") as fh: txt = norm(fh.read())
        slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        U, npg = units(txt, a.window)
        if seeds and getattr(a, "klocal", 0) > 0:
            loc = {w: k for w, k in strip_terms(local_candidates(U, seeds, a.klocal), root, a.auto or "").items() if w not in V}; V.update(loc); rx = compile_terms(V)
            print(f"local candidates from the seeds' own pages: {len(loc)} added (kind 'local')")
        S, pages = occurrences(U, rx)
        S2, kind, merged, boiler = merge_twins_and_strip(S, V, a.twin)
        for k, t in merged.items(): pages[k] = pages[k] | pages[t]
        nodes, Wraw, W, nsent, pr_g, pr_s = build(U, npg, S2, seeds)
        seeded = pr_s is not None; pr = pr_s if seeded else pr_g
        N = pd.DataFrame(dict(phrase=nodes, kind=[kind[t] for t in nodes], twin=[merged.get(t, "") for t in nodes], pagerank=pr, pr_global=pr_g,
                              lift=(pr / np.clip(pr_g, 1e-12, None)) if seeded else 1.0, wdeg=W.sum(1).round(3),
                              n_sent=nsent.astype(int), n_pages=[len(pages[t]) for t in nodes], first_pages=[";".join(map(str, sorted(pages[t])[:6])) for t in nodes]))
        N["df_pages"] = (N.n_pages / max(npg, 1)).round(3); N["grep_ok"] = (N.df_pages <= a.maxdf) & (N.n_sent >= 3)
        N["bridge"] = N.pagerank / np.sqrt(N.n_sent.clip(lower=1)); N = N.sort_values("lift" if seeded else "pagerank", ascending=False)
        E = [(nodes[i], nodes[j], int(Wraw[i, j]), round(float(W[i, j]), 4)) for i in range(len(nodes)) for j in range(i + 1, len(nodes)) if W[i, j] > 0]
        E = pd.DataFrame(sorted(E, key=lambda e: -e[3])[: a.top_edges], columns=["a", "b", "n_sent_together", "pmi"])
        N.to_csv(os.path.join(out, f"{slug}__{a.tag}_nodes_v4.csv"), index=False); E.to_csv(os.path.join(out, f"{slug}__{a.tag}_edges_v4.csv"), index=False)
        pd.DataFrame(dict(clique=boiler)).to_csv(os.path.join(out, f"{slug}__{a.tag}_boilerplate_v4.csv"), index=False)
        G = N[N.grep_ok & ~N.phrase.isin(seeds)]
        if seeded: G = G[G.lift >= a.minlift]
        hubs = list(G.phrase.head(a.q)); br = [t for t in G.sort_values("bridge", ascending=False).phrase if t not in hubs][: a.qb]
        print(f"{os.path.basename(f)}: {npg} pages, {len(rx)} candidates -> {len(nodes)} nodes after {len(merged)} twin merges and {len(boiler)} template cliques dropped; {int((W > 0).sum() // 2)} PMI edges; {int(N.grep_ok.sum())} grep-eligible; seed = {seeds or 'none (global)'}; ranked by {'lift (seeded/global PageRank), minlift %.2f' % a.minlift if seeded else 'global PageRank'}")
        for b in boiler: print("  dropped clique:", b)
        print(N.head(a.q + a.qb)[["phrase", "kind", "lift", "pagerank", "pr_global", "n_sent", "df_pages", "grep_ok", "first_pages"]].to_string(index=False))
        print("top edges:", "; ".join(f"{r.a}--{r.b} ({r.pmi})" for r in E.head(8).itertuples()))
        print("--question \"" + ";".join(seeds + hubs + br) + "\"")
def selftest():
    import tempfile, random
    random.seed(7); d = tempfile.mkdtemp(); root = os.path.join(d, "text_lit"); os.makedirs(os.path.join(root, "terms")); os.makedirs(os.path.join(root, "repo"))
    filler = "the of and to in is that for with as this are from which were have people place year".split()
    topics = ["chassis", "appointment system", "queue", "owner operator", "detention"]; pages = []
    for p in range(1, 31):
        sents = []
        for _ in range(12):
            w = [random.choice(filler) for _ in range(8)]
            if random.random() < 0.5: w += ["turn time", random.choice(topics)]
            elif random.random() < 0.6: w += [random.choice(topics)]
            if random.random() < 0.9: w += ["diesel"]
            if random.random() < 0.3: w += ["gate hours"]
            if random.random() < 0.08: w += ["check units check physics units reasonable"]
            if random.random() < 0.15: w += ["chassis", "pool allocation"]   # a chassis-only neighbour: should take the top lift under seed=chassis
            sents.append(" ".join(w).capitalize() + ".")
        pages.append(f"=== p.{p} ===\n" + " ".join(sents) + "\n")
    f = os.path.join(root, "repo", "Big Rig fixture.txt"); open(f, "w", encoding="utf-8").write("\n".join(pages)); slug = "Big_Rig_fixture"
    stems = ["chassis", "queue", "detention", "diesel", "smith"]
    pd.DataFrame(dict(stem=stems, forms=stems, grep=stems, score=[5, 4, 3, 2, 1], proper=[0, 0, 0, 0, 1])).to_csv(os.path.join(root, "terms", f"{slug}_terms.csv"), index=False)
    bg = ["appointment system", "turn time", "owner operator", "gate hours", "gate hour", "check units", "check physics", "units reasonable", "pool allocation"]
    pd.DataFrame(dict(bigram=bg, count=[20] * len(bg), rank=[60] * len(bg))).to_csv(os.path.join(root, "terms", f"{slug}_bigrams.csv"), index=False)
    pd.DataFrame(dict(slug=[slug], file=["repo/Big Rig fixture.txt"])).to_csv(os.path.join(root, "terms", "terms_index_v1.csv"), index=False)
    a = argparse.Namespace(text=os.path.join(root, "repo", "Big Rig*.txt"), terms=None, seed=None, auto="Big_Rig", k=25, kb=12, tag="t", window=0, q=3, qb=2, top_edges=50, proper=False, root=root, maxdf=1.0, twin=0.8, minlift=1.2, klocal=30)
    main(a)
    N = pd.read_csv(os.path.join(root, "graph", f"{slug}__t_nodes_v4.csv")).set_index("phrase")
    assert "turn time" in list(N.index[:2]), N.head()
    assert "smith" not in N.index and N.loc["turn time", "pagerank"] > N.loc["diesel", "pagerank"]
    assert "gate hour" in N.index and "gate hours" not in N.index and N.loc["gate hour", "twin"] == "gate hours", "twin merge failed"
    assert not any(t in N.index for t in ("check units", "check physics", "units reasonable")), "template clique not dropped"
    a.seed = "chassis"; a.tag = "t2"; main(a)
    N2 = pd.read_csv(os.path.join(root, "graph", f"{slug}__t2_nodes_v4.csv")).set_index("phrase")
    assert N2.loc["chassis", "lift"] > 2, "seeded PageRank did not lift the seed (lift <= 2 within the seeded run)"
    nonseed = N2.drop(index="chassis")
    top = nonseed.lift.idxmax(); assert ("chassis" in top) or top == "pool allocation", f"top lift should be a chassis neighbour, got {top}"
    assert N2.loc["diesel", "lift"] < 1.0 and nonseed.lift.max() > 1.2, "lift did not demote the ubiquitous word or lift any neighbour"
    assert (N2.kind == "local").any(), "v0.5: no local candidates entered under seed=chassis"
    assert not any(w in STOP for w in N2[N2.kind == "local"].index), "v0.5: a stopword became a local candidate"
    print("\nselftest passed (v0.5: %d local nodes under seed=chassis):" % int((N2.kind == "local").sum()), d)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text", nargs="?"); ap.add_argument("--auto"); ap.add_argument("--terms"); ap.add_argument("--seed"); ap.add_argument("--tag", default="g")
    ap.add_argument("--k", type=int, default=40); ap.add_argument("--kb", type=int, default=40); ap.add_argument("--window", type=int, default=0); ap.add_argument("--maxdf", type=float, default=0.25); ap.add_argument("--twin", type=float, default=0.8)
    ap.add_argument("--minlift", type=float, default=1.2); ap.add_argument("--klocal", type=int, default=30); ap.add_argument("--q", type=int, default=12); ap.add_argument("--qb", type=int, default=6); ap.add_argument("--top-edges", dest="top_edges", type=int, default=200)
    ap.add_argument("--proper", action="store_true"); ap.add_argument("--root", default="text_lit"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
