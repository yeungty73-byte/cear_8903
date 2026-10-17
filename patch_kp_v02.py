#!/usr/bin/env python
r"""patch_kp_v02.py -- hh_corpus_keyphrase v0.1 -> v0.2 (2026-10-17, CEAR v1.0.28)
Faults in TL's lit86a run, both mine: (1) cp1252 console died on U+2011 in a filename, killing the whole literature pass
after 13 PDFs; (2) the cache used form feeds, but hh_reading_graph.units() and hh_text_pages split on '=== p.N ===',
so a cached book fed to the graph is one page and nothing is grep-eligible (df_pages = 1 > maxdf 0.25).
v0.2: utf-8 stdout; pymupdf import; '=== p.N ===' markers on write, old form-feed caches converted on read;
.txt inputs split on the same markers; per document a --terms list (all kept phrases) and a --seed list chosen by
the project pattern SEEDPAT among the document's own phrases (fallback: top 5 by G2), plus one runnable line
per document in text_lit/grep/run_graph_<tag>.cmd for hh_reading_graph.py (seeded PageRank, lift ranking).
Idempotent; every anchor must occur exactly once."""
import re, sys
P = "hh_corpus_keyphrase.py"
E = [
 ('import pandas as pd\n\nSTOP', 'import pandas as pd\ntry: sys.stdout.reconfigure(encoding="utf-8", errors="replace")\nexcept Exception: pass\nSEEDPAT = (r"road|traffic|truck|diesel|freight|port|drayage|dispersion|plume|line source|background|distance|exposure|"\n           r"justice|pm2|particle|black carbon|ultrafine|no2|so2|separab|covariance|bayes|kalman|boundary layer|stability|wind")\n\nSTOP'),
 ('        import fitz\n        with fitz.open(path) as d:', '        try:\n            import pymupdf as fitz\n        except ImportError:\n            import fitz\n        with fitz.open(path) as d:'),
 ('        pages = raw.split("\\f") if "\\f" in raw else [raw[i:i + 3000] for i in range(0, len(raw), 3000)]',
  '        pages = (re.split(r"\\n=== p\\.\\d+ ===\\n", "\\n" + raw)[1:] if "=== p." in raw else raw.split("\\f") if "\\f" in raw\n                 else [raw[i:i + 3000] for i in range(0, len(raw), 3000)])'),
 ('        return stem, open(cp, encoding="ascii", errors="replace").read().split("\\f")',
  '        raw = open(cp, encoding="ascii", errors="replace").read()\n        if "=== p." in raw:\n            return stem, re.split(r"\\n=== p\\.\\d+ ===\\n", "\\n" + raw)[1:]\n        pages = raw.split("\\f")\n        open(cp, "w", encoding="ascii", errors="replace").write("".join(f"\\n=== p.{k} ===\\n{p}" for k, p in enumerate(pages, 1)))\n        return stem, pages'),
 ('    open(cp, "w", encoding="ascii", errors="replace").write("\\f".join(pages))',
  '    open(cp, "w", encoding="ascii", errors="replace").write("".join(f"\\n=== p.{k} ===\\n{p}" for k, p in enumerate(pages, 1)))'),
 ('def write(res, tag):', 'def write(res, tag, src=None, seedpat=SEEDPAT):\n    cmds = []'),
 ('        open(f"text_lit/grep/{safe}_seed_arg_v1.txt", "w").write(";".join(terms[:15]))',
  '        open(f"text_lit/grep/{safe}_seed_arg_v1.txt", "w").write(";".join(terms[:15]))\n        G = df.sort_values("G2", ascending=False) if len(df) else df\n        seeds = [t for t in (G.term if len(G) else []) if re.search(seedpat, t)][:6] or list(G.term[:5]) if len(G) else []\n        open(f"text_lit/grep/{safe}_terms_arg_v1.txt", "w").write(";".join(terms))\n        open(f"text_lit/grep/{safe}_seeds_proj_v1.txt", "w").write(";".join(seeds))\n        if src and s in src and terms:\n            cmds.append(f\'python hh_reading_graph.py "{src[s]}" --terms "{";".join(terms)}" --seed "{";".join(seeds)}" --tag {tag} > "text_lit\\\\graph\\\\{safe}__{tag}_stdout.txt" 2>&1\')'),
 ('        print(f"{s[:70]:70s} terms {len(terms):3d} top: " + "; ".join(terms[:6]))',
  '        print(f"{s[:70]:70s} terms {len(terms):3d} top: " + "; ".join(terms[:6]))\n    if cmds:\n        os.makedirs("text_lit/graph", exist_ok=True)\n        open(f"text_lit/grep/run_graph_{tag}.cmd", "w", encoding="utf-8").write("\\n".join(cmds) + "\\n")\n        print(f"wrote text_lit/grep/run_graph_{tag}.cmd ({len(cmds)} lines)")'),
 ('    docs = {}\n    for p in paths:\n        try:\n            s, pg = load_pages(p); docs[s] = pg;',
  '    docs, src = {}, {}\n    for p in paths:\n        try:\n            s, pg = load_pages(p); docs[s] = pg; src[s] = p if p.lower().endswith((".txt", ".md")) else os.path.join("text_lit", "kp_cache", s + ".txt");'),
 ('    write(mine(docs, bg, top=a.top), a.tag)', '    write(mine(docs, bg, top=a.top), a.tag, src)'),
 ('r"""hh_corpus_keyphrase.py v0.1', 'r"""hh_corpus_keyphrase.py v0.2 (patch_kp_v02: utf-8 stdout, page markers, --terms/--seed lists, run_graph cmd) -- v0.1'),
]
def apply(t):
    if "v0.2 (patch_kp_v02" in t: return t, "already v0.2"
    for a, b in E:
        n = t.count(a)
        if n != 1: raise SystemExit(f"anchor count {n} != 1: {a[:70]!r}")
        t = t.replace(a, b)
    return t, f"{len(E)} edits"
if __name__ == "__main__":
    raw = open(P, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, msg = apply(t); compile(t2, P, "exec")
    open(P, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8")); print(P, "->", msg)
