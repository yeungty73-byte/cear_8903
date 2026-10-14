r"""patch_v7100v.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100u -> v7.100v. The formulation rule (TL): \frac{}{} for formulation,
the solidus only for arithmetic. Two of my own insertions broke it -- the slope force in the terrain panel, written (g/T_e) Delta-theta Delta z/Delta x
(Stull eq. 12.1 is F_x/m = (|g|/T_e) Delta-theta (Delta z/Delta x), so the form is confirmed), and \bar H_B/\sqrt{S_T} in the Figure 18 caption.
Both become \frac. Two anchored substitutions; refuses v7.100v.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100u" in t and "% v7.100v" not in t, f"input is not v7.100u ({len(t)} chars)"
R = [('the slope force $(g/T_e)\\,\\Delta\\theta\\,\\Delta z/\\Delta x$ on a 5--6~m terrace', 'the slope force $\\frac{g}{T_e}\\,\\Delta\\theta\\,\\frac{\\Delta z}{\\Delta x}$ on a 5--6~m terrace'), ("it restates the panel's $\\bar H_B/\\sqrt{S_T}\\approx1.2$ at every station", "it restates the panel's $\\frac{\\bar H_B}{\\sqrt{S_T}}\\approx1.2$ at every station")]
for o, n in R:
    assert t.count(o) == 1, f"anchor not found once ({t.count(o)}): {o[:50]!r}"
    t = t.replace(o, n, 1)
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100u"))
L.insert(k + 1, "% v7.100v (2026-10-14, chat v1.0.22): formulation rule -- slope force (terrain panel) and H_B over sqrt(S_T) (Figure 18 caption) written with \\frac; the solidus is arithmetic only.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100u {h0} -> v7.100v {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; 2 fractions")
