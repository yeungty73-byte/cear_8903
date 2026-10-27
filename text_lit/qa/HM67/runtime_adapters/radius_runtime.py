import os, re, sys, glob, heapq, argparse, collections, unicodedata
import numpy as np, pandas as pd
STOP2 = set("been being has have had were also within during total number file data dataset million".split())
MINPAR = 200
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
        if len(blocks) == 1 and b.count("\n") >= 3: blocks = split_dense(b)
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
    if "kind" in N: N["in_radius"] &= ~(N.kind.eq("local") & (~N.get("grep_ok", True).astype(bool) | N.phrase.isin(STOP2)))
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
        tw = {str(t): ph for ph, t in zip(N.phrase, N.twin.fillna("")) if str(t)}; seeds = [tw.get(x, x) for x in seeds]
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
