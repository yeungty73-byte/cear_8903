"""patch_extract_v045.py -- hh_reading_extract.py v0.4.4 -> v0.4.5 (2026-10-15, CEAR v1.0.24). Strip list for pedagogy and publisher strings (READING_NOTES BO defect: Stull's `find', `check units', `sample application' outranked the chapter's own words). STRIP_DEFAULT plus text_lit/terms/strip_v1.csv (phrase[,slug_regex]) are removed after --auto/--question are assembled. Content-anchored; refuses to run twice."""
import re, sys
STRIP_BLOCK = 'STRIP_DEFAULT = ("find", "find answer", "answer given", "check units", "sample application", "physics ok", "units ok", "check physics",\n                 "units reasonable", "stull practical", "practical meteorology", "springer proceedings", "exposition", "hint")\ndef strip_terms(terms, root, slug_hint=""):\n    """v-strip: drop pedagogy/boilerplate phrases from a candidate dict. Sources: STRIP_DEFAULT and, if present,\n    <root>/terms/strip_v1.csv with columns phrase[,slug_regex]; a row applies to every book when slug_regex is empty."""\n    rules = [(p, "") for p in STRIP_DEFAULT]\n    fp = os.path.join(root, "terms", "strip_v1.csv")\n    if os.path.exists(fp):\n        try:\n            S = pd.read_csv(fp).fillna("")\n            rules += [(str(r.phrase).strip().lower(), str(getattr(r, "slug_regex", "")).strip()) for r in S.itertuples() if str(r.phrase).strip()]\n        except Exception as e: print("strip_v1.csv unreadable, defaults only:", e)\n    rx = [(re.compile(r"(?<![A-Za-z])" + re.escape(p) + r"(?![A-Za-z])"), sr) for p, sr in rules if p]\n    keep, gone = {}, []\n    for t, v in terms.items():\n        hit = any(r.search(t) and (not sr or re.search(sr, slug_hint or "", re.I)) for r, sr in rx)\n        if hit: gone.append(t)\n        else: keep[t] = v\n    if gone: print(f"strip list removed {len(gone)} candidate(s): {\', \'.join(sorted(set(gone))[:12])}{\' ...\' if len(set(gone)) > 12 else \'\'}")\n    return keep\n'
F = "hh_reading_extract.py"
t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if 'v0.4.5' in t: sys.exit("already v0.4.5 -- nothing done")
A1 = '    terms = {t: w for t, w in terms.items() if t and t != "nan"}\n'
A2 = 'r"""hh_reading_extract.py v0.4.4 -- '
A3 = 'def compile_terms(terms):\n'
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A2, 'r"""hh_reading_extract.py v0.4.5 (strip list: STRIP_DEFAULT + text_lit/terms/strip_v1.csv applied to candidate terms) -- v0.4.4 -- ')
t = t.replace(A1, A1 + '    terms = strip_terms(terms, root, a.auto or "")\n')
t = t.replace(A3, STRIP_BLOCK + "\n" + A3)
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_reading_extract.py -> v0.4.5")
