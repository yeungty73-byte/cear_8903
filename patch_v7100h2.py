r"""patch_v7100h2.py -- 2026-10-13 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100g -> v7.100h (rev 2).
Rev 1 failed on L1467 because that line is a \dlw{...} derivation line in math, not prose (TL paste 22:30); rev 2 inserts a
sibling \dlw{} line after it instead. The other four insertions are unchanged and are located by line number plus a substring
test on that line; nothing is written unless every anchor is found. Every sentence cites a page in READING_NOTES_v1.md R-S or a
met/ file on main.
  L1478  Figure 9 caption   -- multiprocess result (Louisville <- Brampton | Grange): no ordering separates in any window.
  L1467  8.2 derivation     -- same, as a new \dlw line after the coupling line.
  L893   bridge Reading     -- after "keeps its status": Zimmerman-Ver Hoef p.269, the haul-road case declines to attribute.
  L850   stability paragraph-- after the Schulte p.87 sentence: Seinfeld-Pandis p.772, Turner classes and the unmeasured L.
  L1199  8.4.5              -- after "kernel peak collapses": Seinfeld-Pandis p.989, SO2 arrives unconverted.
Refuses any file that is not v7.100g (387,700 chars, sha1 0cd718e4a5d8). Changelog line added above the v7.100g line.
"""
import re, hashlib, sys
P = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert (len(t), h0) == (387700, "0cd718e4a5d8"), f"input is not v7.100g: {len(t)} {h0}"
L = t.split("\n")
RF = (lambda p: "\\repofile{" + p + "}") if "\\repofile" in t else (lambda p: "\\texttt{" + p + "}")
MP = RF("met/hh_network_mdm_multiprocess_v3_510649_510107_511113.csv")
S = {
 "fig":  "A Queen--Albers multiprocess test on the same series, scoring the two causal orderings of the arc against each other, separates them in no window around 15~July or 21~August (every dated window within $\\pm0.45$ in log Bayes factor; " + MP + "): the counts record a change in the strength of the coupling, not in its direction, and date nothing.",
 "body": "\\dlw{Multiprocess form (Queen--Albers \\S6): $p(B\\mid G)\\,p(L\\mid B,G)$ against $p(L\\mid G)\\,p(B\\mid L,G)$ day by day; no window around 07-15 or 08-21 separates the orderings ($|\\log\\mathrm{BF}|\\le0.45$ in every dated window, 183 weekdays, 57 post), so the rise is a change in strength, not in direction" + MP + "}",
 "s4":   " The published twin of this design---log lead in moss on log distance from a haul road, with a side-of-road term and a before/after year---declines to attribute a fall at $P=0.118$ to a change in the trucks \\cite[p.~269]{zimmerman2024}; the refusal here, while the route share is unidentified, is the same rule applied at the same place in the model.",
 "stab": " The class itself is Turner's scheme on 10~m wind, insolation and cloud; the similarity profiles behind it hold only in the lowest 10--15\\% of the boundary layer, and the Monin--Obukhov length is not a routinely measured quantity \\cite[p.~772]{seinfeld2016}, which is why $L$ and not the class is the open input.",
 "so2":  " At daytime gas-phase oxidation rates of 1--5\\% per hour \\cite[p.~989]{seinfeld2016}, a plume covering 1.6~km in minutes arrives at 1002 as SO$_2$ essentially unconverted: the record is a primary tracer of the stack, and the PM$_{2.5}$ decrement is not borrowed as corroboration.",
}
def ins_after(lineno, pattern, text, label):
    i = lineno - 1; m = re.search(pattern, L[i])
    assert m, f"{label}: anchor /{pattern}/ not on L{lineno}: {L[i][:90]!r}"
    L[i] = L[i][:m.end()] + text + L[i][m.end():]
def ins_before(lineno, pattern, text, label):
    i = lineno - 1; m = re.search(pattern, L[i])
    assert m, f"{label}: anchor /{pattern}/ not on L{lineno}: {L[i][:90]!r}"
    L[i] = L[i][:m.start()].rstrip() + " " + text + L[i][m.start():]
assert "fig_mdm_510649_bf" in L[1476] or "fig_mdm_510649_bf" in L[1477], "figure env not at L1477/1478"
assert L[1466].lstrip().startswith("\\dlw{") and "0.70" in L[1466], f"body: L1467 is not the dlw coupling line: {L[1466][:80]!r}"
assert re.search(r"keeps its status\.", L[892]) and re.search(r"\{schulte2018\}\.", L[849]) and re.search(r"kernel peak collapses", L[1198]), "one of L893/L850/L1199 anchors missing"
ins_before(1478, r"\\label\{fig:mdm", S["fig"], "fig")
ins_after(893,  r"keeps its status\.", S["s4"], "s4")
ins_after(850,  r"\{schulte2018\}\.", S["stab"], "stab")
ins_after(1199, r"kernel peak collapses[^.]*\.", S["so2"], "so2")
L.insert(1467, S["body"])
k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100g"))
L.insert(k, "% v7.100h: four page-anchored sentences and one derivation line from READING_NOTES R-S and the v0.3.1 multiprocess run -- Figure 9 caption and 8.2 dlw (no ordering separates), bridge Reading (Zimmerman-Ver Hoef p.269 haul road), stability paragraph (Seinfeld-Pandis p.772), 8.4.5 (Seinfeld-Pandis p.989). No other change.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100g {h0} -> v7.100h {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 4 sentences + 1 dlw line, 1 changelog line")
