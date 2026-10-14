r"""patch_v7100r.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100q -> v7.100r. Repairs the four errors of the v7.100p/q compile,
which were mine: the first delivery of patch_v7100p inserted the 8.4.5 period after the first `.' it met, which was the decimal point of
PM$_{2.5}$, splitting the math (Missing } / Missing $ / Too many }'s at l.1200, and the 92 pt overfull box). The sentence is restored to its
place after the full stop. Second edit: the seinfeld2016 bibitem is corrected to the edition the page numbers come from -- the shelf copy and the
text layer are the 2nd edition (2006), not the 3rd (2016); the key is kept. Content anchors; refuses v7.100r.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100q" in t and "% v7.100r" not in t, f"input is not v7.100q ({len(t)} chars)"
BROKEN = 'the PM$_{2. The analyser reads its plume against a canopy sink---stomatal resistance $30$--$300$~s\\,m$^{-1}$ by day, closed at night \\cite[p.~937]{seinfeld2016}---so day/night contrasts at 1002 are not source contrasts alone.5}$ decrement is not borrowed as corroboration.'
FIXED = 'the PM$_{2.5}$ decrement is not borrowed as corroboration. The analyser reads its plume against a canopy sink---stomatal resistance $30$--$300$~s\\,m$^{-1}$ by day, closed at night \\cite[p.~937]{seinfeld2016}---so day/night contrasts at 1002 are not source contrasts alone.'
BIB_OLD = '\\bibitem{seinfeld2016} J. H. Seinfeld and S. N. Pandis, \\emph{Atmospheric Chemistry and Physics}, 3rd ed. Hoboken: Wiley, 2016.'
BIB_NEW = '\\bibitem{seinfeld2016} J. H. Seinfeld and S. N. Pandis, \\emph{Atmospheric Chemistry and Physics: From Air Pollution to Climate Change}, 2nd ed. Hoboken: Wiley, 2006. (Page numbers in this report follow the second edition, the copy on the shelf; the key is kept for the cross-reference history.)'
assert t.count(BROKEN) == 1, f"split PM sentence not found once ({t.count(BROKEN)})"
assert t.count(BIB_OLD) == 1, f"seinfeld2016 bibitem not found once ({t.count(BIB_OLD)})"
t = t.replace(BROKEN, FIXED, 1).replace(BIB_OLD, BIB_NEW, 1)
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100q"))
L.insert(k + 1, "% v7.100r (2026-10-14, chat v1.0.22): l.1200 repaired -- the 8.4.5 period had been inserted inside PM$_{2.5}$ by the first delivery of patch_v7100p (4 errors, 92 pt overfull); seinfeld2016 bibitem corrected to the 2nd ed. (2006), the edition the page numbers follow.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100q {h0} -> v7.100r {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; l.1200 restored, seinfeld2016 -> 2nd ed. 2006")
