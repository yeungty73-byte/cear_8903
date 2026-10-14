r"""patch_v7100h7.py -- 2026-10-13 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100h rev 4 (with TL hand edits) -> rev 7.
The 8.2 derivation panel (TL's verbatim print of L1464-1476) uses two-argument lines, \dlw{text}{sources} / \dl{text}{sources};
revs 2-3 inserted a one-argument \dlw, which swallowed the next line as its second argument. This script inserts a two-argument
\dlw after the existing "Multiprocess test." line and extends the Reading sentence by one clause. Gates: the Louisville-arc line
must not already be present, and the three line anchors below must hold. No hash or length gate -- TL has hand-edited the file
(caption) since rev 4 and the hash is not known. The caption is not touched.
"""
import hashlib, sys
P = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
L = t.split("\n")
assert not any(l.startswith("\\dlw{\\textsc{Multiprocess test, Louisville arc") for l in L), "the Louisville-arc dlw line is already present"
m = [i for i, l in enumerate(L) if l.startswith("\\dlw{\\textsc{Multiprocess test.}") and l.rstrip().endswith("\\repofile{met/hh_network_mdm_multiprocess_v1.csv}}")]
assert len(m) == 1, f"Multiprocess test line found {len(m)} times"
i = m[0]
assert L[i + 1].startswith("\\dl{$\\kappa_I=0.035$"), f"line after it is not the kappa line: {L[i+1][:60]!r}"
A = "moved the wrong way for a drain."
r = [j for j, l in enumerate(L) if l.startswith("\\lead{Reading.}") and A in l]
assert len(r) == 1, f"Reading anchor found {len(r)} times"
NEW = ("\\dlw{\\textsc{Multiprocess test, Louisville arc.} The same two orderings on $B\\to L$ with $G$ exogenous, $p(B_t\\mid G_t)\\,p(L_t\\mid B_t,G_t)$ against $p(L_t\\mid G_t)\\,p(B_t\\mid L_t,G_t)$, "
       "183 common weekdays, 57 after $\\tau$: $|\\sum\\log\\mathrm{BF}|\\le0.45$ in every dated window, $\\tau\\pm10$~d and the ten days either side of the 21~August inventory date included, and the cumulative from 27~April never reaches 2 "
       "$\\Rightarrow$ the rise in $\\hat\\alpha_B$ is a change in the strength of the coupling, not in its direction, and the counts date nothing}"
       "{\\cite[\\S6]{queenalbers2009}; \\repofile{hh_network_mdm_multiprocess.py}; \\repofile{met/hh_network_mdm_multiprocess_v3_510649_510107_511113.csv}}")
L[r[0]] = L[r[0]].replace(A, "moved the wrong way for a drain and, when the two orderings of that arc are scored against each other day by day, moved without ever declaring which street drives which.", 1)
L.insert(i + 1, NEW)
k = next((j for j, l in enumerate(L) if l.lstrip().startswith("% v7.100h")), None); assert k is not None, "no v7.100h changelog line"
L.insert(k + 1, "% v7.100h rev 7: Louisville-arc multiprocess line inserted as a two-argument \\dlw after the Multiprocess test line (revs 2-3 used one argument); Reading clause; Figure 9 caption as hand-edited by TL.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"{h0} -> rev7 {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; dlw line after L{i+1}, Reading clause L{r[0]+1}")
