r"""patch_v7100o.py (rev 2) -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100n -> v7.100o. Two layout repairs from the v7.100n log.
(1) `Float too large for page` at the four single-column \scriptsize `Local computations' tables (tab:localstatus..localstatus4): each is a
    p{.55}/p{.40}\columnwidth list that overruns \textheight by 0.1-2.8 pt. \arraystretch 0.94 inside each recovers ~6% of height, no words change.
(2) p.38 carried Table 55 (tab:terrainpop, five rows) alone on a float page: [tp] behind four full-page [tp] tables leaves only [p]. The body says
    "the panel below is what they change", so it is pinned [H] where it is discussed, as the other small tables are.
Rev 2: rev 1 gated on `arraystretch}{0.94}' anywhere in the file and another table already uses it; the gate is now the four heads themselves.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100n" in t and "% v7.100o" not in t, f"input is not v7.100n ({len(t)} chars)"
A = "\\begin{table}[tp]\\centering\\scriptsize\\caption{Local computations"
B = "\\begin{table}[tp]\\centering\\footnotesize\\caption{Receptor terrain at the corrected coordinates"
assert t.count(A) == 4, f"expected 4 unstretched Local-computations heads, found {t.count(A)}"
assert t.count(B) == 1, f"expected 1 [tp] terrain head, found {t.count(B)}"
t = t.replace(A, "\\begin{table}[tp]\\centering\\scriptsize\\renewcommand{\\arraystretch}{0.94}\\caption{Local computations")
t = t.replace(B, "\\begin{table}[H]\\centering\\footnotesize\\caption{Receptor terrain at the corrected coordinates")
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100n"))
L.insert(k + 1, "% v7.100o (2026-10-14, chat v1.0.22): layout -- \\arraystretch 0.94 in the four Local-computations tables (float-too-large by 0.1-2.8 pt); tab:terrainpop pinned [H] so p.38 no longer holds a five-row table alone.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100n {h0} -> v7.100o {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 4 tables stretched 0.94, tab:terrainpop [tp]->[H]")
