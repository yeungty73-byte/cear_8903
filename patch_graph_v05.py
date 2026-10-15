"""patch_graph_v05.py (second delivery; the 22:14 copy in Downloads was the broken draft) -- hh_reading_graph.py v0.4.1 -> v0.5. Local candidates from the
seeds' own pages: the pages on which any --seed occurs are tokenised and their top --klocal unigrams and bigrams (stopwords dropped, length >= 4, not already
candidates) enter the candidate set as kind 'local' before the graph is built, so lift has the chapter's own words to act on (the Stull case of note X).
Selftest: under seed=chassis at least one local node exists and none is a stopword. Content-anchored; refuses to run twice."""
F = "hh_reading_graph.py"; t = open(F, encoding="utf-8").read()
if "def local_candidates" in t: raise SystemExit("already v0.5")
A_FN = "def compile_terms(V):"; assert t.count(A_FN) == 1
FN = 'STOP = set(\'the of and to in is that for with as this are from which were have people place year a an at be by on or it its into than then there these those was will can may also not only such their they them we our one two three four more most other some any all each both when where while after before between over under about above below figure table section chapter example equation given find answer check units\'.split())\ndef local_candidates(U, seeds, k):\n    sx = [re.compile(r"\\b" + r"(?:\\W+\\w+){0,2}\\W+".join(re.escape(w) for w in s.split()) + r"\\w*", re.I) if " " in s else re.compile(r"\\b" + re.escape(s) + r"\\w*", re.I) for s in seeds]\n    pages = {p for p, u in U if any(r.search(u) for r in sx)}\n    if not pages: return {}\n    uni, bi = collections.Counter(), collections.Counter()\n    for p, u in U:\n        if p not in pages: continue\n        tok = [w for w in re.findall(r"[a-z][a-z\\-]{3,}", u.lower()) if w not in STOP]\n        uni.update(tok); bi.update(" ".join(b) for b in zip(tok, tok[1:]))\n    out = {}\n    for w, _ in uni.most_common(k): out[w] = "local"\n    for b, c in bi.most_common(k):\n        if c >= 3: out[b] = "local"\n    return out\n'
t = t.replace(A_FN, FN + A_FN, 1)
A_MAIN = "        U, npg = units(txt, a.window); S, pages = occurrences(U, rx)"; assert t.count(A_MAIN) == 1
t = t.replace(A_MAIN, '        U, npg = units(txt, a.window)\n        if seeds and getattr(a, "klocal", 0) > 0:\n            loc = {w: k for w, k in local_candidates(U, seeds, a.klocal).items() if w not in V}; V.update(loc); rx = compile_terms(V)\n            print(f"local candidates from the seeds\' own pages: {len(loc)} added (kind \'local\')")\n        S, pages = occurrences(U, rx)', 1)
A1 = 'ap.add_argument("--minlift", type=float, default=1.2);'; assert t.count(A1) == 1
t = t.replace(A1, A1 + ' ap.add_argument("--klocal", type=int, default=30);', 1)
A2 = "maxdf=1.0, twin=0.8, minlift=1.2)"; assert t.count(A2) == 1
t = t.replace(A2, "maxdf=1.0, twin=0.8, minlift=1.2, klocal=30)", 1)
A3 = '    print("\\nselftest passed:", d)'; assert t.count(A3) == 1, "selftest print anchor"
t = t.replace(A3, '    assert (N2.kind == "local").any(), "v0.5: no local candidates entered under seed=chassis"\n    assert not any(w in STOP for w in N2[N2.kind == "local"].index), "v0.5: a stopword became a local candidate"\n    print("\\nselftest passed (v0.5: %d local nodes under seed=chassis):" % int((N2.kind == "local").sum()), d)', 1)
t = t.replace("hh_reading_graph.py v0.4.1 --", "hh_reading_graph.py v0.5 (local candidates from the seeds' own pages; v0.4.1 lift) --", 1)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_graph.py -> v0.5")
