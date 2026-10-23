r"""hh_reading_radius.py v0.1.2 (R4b: a page with no blank lines is split into paragraphs at line breaks that follow sentence punctuation and precede a capital or digit; blocks under 200 characters merge forward; fixes the one-paragraph-covers-all defect seen in hu86b and moh86b) -- 2026-10-22 CEAR v1.0.34 (turn 2).
v0.1.1 (R6 twin-resolved seeds, R7 local filter) -- v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 3). Seeded PageRank -> search radius over edge distances -> whole paragraphs.
Companion to hh_reading_graph.py (reads its *_nodes_v4.csv and *_edges_v4.csv); beside hh_reading_extract.py, which quotes sentences.
Rules fixed before the run:
  R1  edge length = 1 / PMI (strong association = short edge); distance from the seed set = Dijkstra over the undirected graph.
  R2  radius = --radius if given, else the median edge length times --rfac (default 2): phrases within two typical steps of a seed.
  R3  a phrase enters the quote set if dist <= radius and lift >= --minlift (seeded / global PageRank, as in the graph).
  R4  the unit is the paragraph (blank-line blocks inside a === p.N === page block).
  R4b a page block with no blank lines and at least three line breaks is split where a line ends in . ! ? or ) and the next line opens with a capital or a digit; blocks under 200 characters merge into the following block.
  R5  coverage: paragraphs are added in order of (number of radius phrases they contain, then shortest total distance) until the union of phrases covered reaches --cover (default 0.8) of the radius set or --maxpar paragraphs; then each chosen paragraph is widened by one neighbouring paragraph on each side when that neighbour adds a radius phrase.
  R6  seeds are resolved through the twin column; R7 local candidates that are not grep-eligible or are STOP2 words are excluded from the radius set.
Output: <root>/graph/<slug>__<tag>_radius_v1.md (quotes with page, phrases hit, distance), and _radius_v1.csv (phrase, dist, lift, in_radius).
Usage: python hh_reading_radius.py "text_lit/repo/ais_aqs*.txt" --tag ais86b --seed "hotelling;navigational status" [--radius 0.9] [--cover 0.8]
       python hh_reading_radius.py --selftest
numpy, pandas, stdlib only.
"""
import os, re, sys, glob, heapq, argparse, collections, unicodedata
import numpy as np, pandas as pd
STOP2 = set("been being has have had were also within during total number file data dataset million".split())  # R7
MINPAR = 200   # R4b merge floor
def norm(t): return unicodedata.normalize("NFKC", t).replace("\u0002", " ").replace("\u00ad", "")
def rx_for(t):
    return re.compile(r"\b" + r"(?:\W+\w+){0,2}\W+".join(re.escape(w) for w in t.split()) + r"\w*", re.I) if " " in t else re.compile(r"\b" + re.escape(t) + r"\w*", re.I)
def split_dense(b):
    blocks, cur = [], ""
    for l in b.split("\n"):
        if cur and re.search(r"[.!?)]\s*$", cur) and re.match(r"\s*[A-Z0-9]", l): blocks.append(cur.strip()); cur = l
        else: cur = (cur + "\n" + l) if cur else l
    if cur.strip(): blocks.append(cur.strip())
    out = []
    for x in blocks:
        if out and len(out[-1]) < MINPAR: out[-1] = out[-1] + "\n" + x
        else: out.append(x)
    return out
def paragraphs(txt):
    parts = re.split(r"\n=== p\.(\d+) ===\n", "\n" + txt); pg = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)} or {1: txt}
    out = []
    for p, b in pg.items():
        blocks = [x.strip() for x in re.split(r"\n\s*\n", b) if x.strip()] or [b.strip()]
        if len(blocks) == 1 and b.count("\n") >= 3: blocks = split_dense(b)   # R4b
        for k, blk in enumerate(blocks): out.append(dict(page=p, k=k, text=blk))
    return out
def dijkstra(E, seeds):
    adj = collections.defaultdict(list)
    for r in E.itertuples():
        if r.pmi > 0: w = 1.0 / r.pmi; adj[r.a].append((r.b, w)); adj[r.b].append((r.a, w))
    dist = {s: 0.0 for s in seeds}; pq = [(0.0, s) for s in seeds]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, np.inf): continue
        for v, w in adj[u]:
            if d + w < dist.get(v, np.inf): dist[v] = d + w; heapq.heappush(pq, (d + w, v))
    return dist
def select(N, E, seeds, radius, rfac, minlift):
    dist = dijkstra(E, seeds); lens = (1.0 / E.pmi[E.pmi > 0]); R = radius if radius else float(np.median(lens)) * rfac if len(lens) else 1.0
    N = N.copy(); N["dist"] = N.phrase.map(lambda p: dist.get(p, np.inf)); N["in_radius"] = (N.dist <= R) & ((N.lift >= minlift) | N.phrase.isin(seeds))
    if "kind" in N: N["in_radius"] &= ~(N.kind.eq("local") & (~N.get("grep_ok", True).astype(bool) | N.phrase.isin(STOP2)))  # R7
    return N.sort_values(["in_radius", "dist"], ascending=[False, True]), R
def cover(P, phrases, dist, cov, maxpar):
    rx = {t: rx_for(t) for t in phrases}; hits = [{t for t, r in rx.items() if r.search(p["text"])} for p in P]
    chosen, covered = [], set()
    while len(covered) < cov * len(phrases) and len(chosen) < maxpar:
        best = max((i for i in range(len(P)) if i not in chosen), key=lambda i: (len(hits[i] - covered), -sum(dist.get(t, 9) for t in hits[i])), default=None)
        if best is None or not (hits[best] - covered): break
        chosen.append(best); covered |= hits[best]
    widened = set(chosen)
    for i in list(chosen):
        for j in (i - 1, i + 1):
            if 0 <= j < len(P) and P[j]["page"] == P[i]["page"] and j not in widened and (hits[j] - covered | (hits[j] & set(phrases))): widened.add(j); covered |= hits[j]
    return sorted(widened), hits, covered
def main(a):
    root = a.root; out = os.path.join(root, "graph"); seeds = [s.strip().lower() for s in (a.seed or "").split(";") if s.strip()]
    files = sorted(f for f in glob.glob(a.text) if not re.search(r"\.part\d+\.txt$", f))
    if not files: raise SystemExit(f"no whole-text file matches {a.text}")
    for f in files:
        slug = re.sub(r"[^A-Za-z0-9]+", "_", os.path.basename(f)[:-4])[:60]
        N = pd.read_csv(os.path.join(out, f"{slug}__{a.tag}_nodes_v4.csv")); E = pd.read_csv(os.path.join(out, f"{slug}__{a.tag}_edges_v4.csv"))
        if not seeds: seeds = list(N[N.kind == "seed"].phrase)
        tw = {str(t): ph for ph, t in zip(N.phrase, N.twin.fillna("")) if str(t)}; seeds = [tw.get(x, x) for x in seeds]  # R6
        gone = [x for x in seeds if x not in set(N.phrase)]
        if gone: print("R6: seeds absent from the nodes table (not in the text, or dropped by the graph):", gone)
        seeds = [x for x in seeds if x in set(N.phrase)]
        S, R = select(N, E, seeds, a.radius, a.rfac, a.minlift); phrases = list(S[S.in_radius].phrase); dist = dict(zip(S.phrase, S.dist))
        with open(f, encoding="utf-8", errors="ignore") as fh: P = paragraphs(norm(fh.read()))
        idx, hits, covered = cover(P, phrases, dist, a.cover, a.maxpar)
        S.to_csv(os.path.join(out, f"{slug}__{a.tag}_radius_v1.csv"), index=False)
        with open(os.path.join(out, f"{slug}__{a.tag}_radius_v1.md"), "w", encoding="utf-8") as fh:
            fh.write(f"# {os.path.basename(f)} -- radius {R:.3f} (edge length 1/PMI), seeds {seeds}, {len(phrases)} phrases in radius, {len(idx)} paragraphs of {len(P)} (R4b), coverage {len(covered)}/{len(phrases)}\n\n")
            for i in idx: fh.write(f"## p.{P[i]['page']} para {P[i]['k'] + 1} -- hits: {'; '.join(sorted(hits[i], key=lambda t: dist.get(t, 9)))}\n\n{P[i]['text']}\n\n")
        print(f"{os.path.basename(f)}: radius {R:.3f}; {len(phrases)} phrases in radius: {'; '.join(f'{t} ({dist[t]:.2f})' for t in phrases[:14])}; {len(idx)} of {len(P)} paragraphs cover {len(covered)}/{len(phrases)} -> {slug}__{a.tag}_radius_v1.md")
def selftest():
    import tempfile; d = tempfile.mkdtemp(); root = os.path.join(d, "text_lit"); os.makedirs(os.path.join(root, "graph")); os.makedirs(os.path.join(root, "repo"))
    txt = ("=== p.1 ===\nA vessel at anchor sends a report every three minutes. Hotelling at anchorage is counted by the status field.\n\n"
           "Filler paragraph about weather with no phrase of interest at all.\n\nMoored vessels at berth hotel on auxiliary engines; the navigational status separates moored from at anchor.\n"
           "=== p.2 ===\nTransit mode is any speed above one knot. Underway reports arrive every two to ten seconds.\n\nAnother filler paragraph.\n"
           "=== p.3 ===\nDense page without blank lines, first sentence about hotelling and the navigational status field of moored ships at the berth, long enough to stand alone as a block of text for the rule under test here.\n"
           "Second block of the dense page is about weather and filler only, and it is written long enough that the two hundred character merge rule leaves it standing as its own paragraph for the test to check against afterwards, with no phrase of interest.\n"
           "Third block returns to at anchor reports and moored vessels and the navigational status field once more, with enough words in it to exceed the two hundred character merge floor and stand as a third paragraph of the page on its own.\n")
    f = os.path.join(root, "repo", "fixture.txt"); open(f, "w", encoding="utf-8").write(txt)
    N = pd.DataFrame(dict(phrase=["hotelling", "at anchor", "moored", "navigational status", "transit mode", "weather", "filler"], kind=["seed", "local", "given", "seed", "local", "local", "local"], lift=[4, 1.5, 1.4, 2.5, 1.3, 0.5, 0.4], pagerank=[.1] * 7, twin=[""] * 7, grep_ok=[True] * 7))
    E = pd.DataFrame(dict(a=["hotelling", "moored", "at anchor", "transit mode", "weather"], b=["at anchor", "navigational status", "navigational status", "underway", "filler"], n_sent_together=[2] * 5, pmi=[2.0, 2.2, 1.5, 1.0, 1.0]))
    N.to_csv(os.path.join(root, "graph", "fixture__t_nodes_v4.csv"), index=False); E.to_csv(os.path.join(root, "graph", "fixture__t_edges_v4.csv"), index=False)
    P = paragraphs(norm(txt)); p3 = [p for p in P if p["page"] == 3]; assert len(p3) == 3, [p["text"][:30] for p in p3]
    a = argparse.Namespace(text=f, tag="t", seed="hotelling;navigational status", radius=None, rfac=2.0, minlift=1.2, cover=0.8, maxpar=6, root=root); main(a)
    S = pd.read_csv(os.path.join(root, "graph", "fixture__t_radius_v1.csv")).set_index("phrase")
    assert S.loc["moored", "in_radius"] and S.loc["at anchor", "in_radius"] and not S.loc["weather", "in_radius"] and not S.loc["transit mode", "in_radius"], S
    md = open(os.path.join(root, "graph", "fixture__t_radius_v1.md"), encoding="utf-8").read()
    assert ("Moored vessels at berth" in md or "Dense page without blank lines" in md) and "Filler paragraph about weather" not in md and "Second block of the dense page" not in md and "Another filler" not in md, md
    print("selftest passed: R1-R7 as in v0.1.1; R4b split the dense page into 3 paragraphs and its weather block stayed out of the cover:", d)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("text", nargs="?"); ap.add_argument("--tag", default="g"); ap.add_argument("--seed"); ap.add_argument("--radius", type=float); ap.add_argument("--rfac", type=float, default=2.0)
    ap.add_argument("--minlift", type=float, default=1.2); ap.add_argument("--cover", type=float, default=0.8); ap.add_argument("--maxpar", type=int, default=8); ap.add_argument("--root", default="text_lit"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); selftest() if a.selftest else main(a)
