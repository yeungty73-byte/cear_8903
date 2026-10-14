r"""patch_v7100k.py -- 2026-10-14 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100j -> v7.100k. Three content-anchored edits.
 1. The one ticket use of "close" in the body (audit L1092): "That deficit closes by the summer of 2026." becomes the relation the table
    states -- the deficit is gone by July, when Brampton Road runs at 0.88-1.08 of its 2024 heavy count (tab:heavydose footnote).
 2. 8.4.5: the p.989 sentence (v7.100h) gains Seinfeld-Pandis p.990 inside the same period -- a fresh plume is neither converted nor scavenged
    over 1.6 km -- rather than as a second sentence.
 3. Stability paragraph (8.3): after the p.772 sentence (v7.100h), one period carrying Haeger-Eugensson et al. (mensink2021): the west-side
    grid is the open-road case in the one comparison that ran Gaussian, OSPM-type and CFD models on one input.
Gates: v7.100j present, each anchor exactly once, keys mensink2021 and seinfeld2016 present. Changelog line under v7.100j.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert len(t) > 300000 and "% v7.100j" in t and "% v7.100k" not in t, f"input is not v7.100j ({len(t)} chars)"
assert "\\bibitem{mensink2021}" in t and "\\bibitem{seinfeld2016}" in t, "bib keys missing"
E = [
("That deficit closes by the summer of 2026.",
 "That deficit is gone by the summer of 2026, when Brampton Road runs at 0.88--1.08 of its 2024 heavy count."),
("a plume covering 1.6~km in minutes arrives at 1002 as SO$_2$ essentially unconverted: the record is a primary tracer of the stack, and the PM$_{2.5}$ decrement is not borrowed as corroboration.",
 "a plume covering 1.6~km in minutes arrives at 1002 as SO$_2$ essentially unconverted and, because a fresh plume is not scavenged efficiently until it has aged and diluted \\cite[p.~990]{seinfeld2016}, essentially undepleted: the record is a primary tracer of the stack, and the PM$_{2.5}$ decrement is not borrowed as corroboration."),
("\\cite[p.~772]{seinfeld2016}, which is why $L$ and not the class is the open input.",
 "\\cite[p.~772]{seinfeld2016}, which is why $L$ and not the class is the open input. The geometry under the class is the open-road one: in the comparison that ran two Gaussian models, an OSPM-type model and CFD on the same input across four Swedish sites, the open-road site showed almost no difference between the Gaussian and CFD results while a street canyon raised NO$_2$ up to fivefold \\cite{mensink2021}, and the west-side blocks, one and two storeys on wide lots, are the former case, so the kernel's Gaussian lineage costs little here and would cost a factor of five only if the method were moved downtown."),
]
for a, b in E:
    c = t.count(a); assert c == 1, f"anchor count {c}: {a[:70]!r}"
    t = t.replace(a, b)
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100j"))
L.insert(k + 1, "% v7.100k: 'close' ticket use at the Brampton deficit replaced by the table's relation; Seinfeld-Pandis p.990 folded into the 8.4.5 period; Haeger-Eugensson et al. (mensink2021) open-road vs canyon into the stability paragraph. No other change.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100j {h0} -> v7.100k {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 3 edits, 1 changelog line")
