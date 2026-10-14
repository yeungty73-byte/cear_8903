r"""patch_v7100f.py -- 2026-10-13 CEAR v1.0.20 (rev 3): reading insertions on TL's hand-repaired v7.100e -> v7.100f.
rev 3: TL repaired the four heading phrases by hand (SO_2 -> S$\text{O}_2$) and reworded the Positionality verb ("posited"), so the
underscore step is now OPTIONAL (applied only if any bare-underscore \secref phrase remains) and the Positionality regex accepts any
verb. Remaining edits unchanged: Schulte & Venkatram 2018 pp. 87, 104 into Obs. dilution, C6 and the stability paragraph;
Jason's Law 2015 pp. 13, 18, 89 into the parking row of tab:measures. Each anchor asserted to occur exactly once.
Refuses any file that is not v7.100e. Usage: python patch_v7100f.py
"""
import hashlib, re
P = "hh_preliminary_analysis.tex"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100e:" in s and "% v7.100f:" not in s, f"not v7.100e ({h0}, {len(s)} chars)"
n = 0
SEC = re.compile(r"(\\secref\{[^{}]*\}\{)([^{}]*(?:\{[^{}]*\}[^{}]*)*)(\})")
SUB = re.compile(r"([A-Za-z\)])_(\{[^{}]*\}|[A-Za-z0-9])")
fixed = []
def fix(m):
    head, phrase, tail = m.groups()
    if "_" not in phrase or "$" in phrase: return m.group(0)
    new = SUB.sub(lambda k: f"{k.group(1)}$_{k.group(2)}$", phrase)
    if new != phrase: fixed.append(f"{phrase!r} -> {new!r}")
    return head + new + tail
s = SEC.sub(fix, s)
print(f"  bare-underscore secref phrases re-wrapped: {len(fixed)}" + ("" if not fixed else " -> " + "; ".join(fixed)))
n += len(fixed)
pat = re.compile(r"An analyst's role here is the one Corburn \w+:? an intermediary who")
m = pat.findall(s)
if len(m) == 1:
    s = pat.sub("An analyst's role here is the one Corburn reserves for the intermediary, who", s); n += 1; print("  positionality verb slot rewritten")
else:
    print(f"  positionality anchor not found once ({len(m)}); left as is")
EDITS = [
 ("Weak near-field source, visible in light winds.\\end{obs}",
  "Weak near-field source, visible in light winds. Below about $1.5$~m\\,s$^{-1}$ the hourly vector mean no longer locates the plume, which "
  "meanders to receptors upwind of it \\cite[p.~87]{schulte2018}; calm hours therefore leave the port predicate.\\end{obs}"),
 ("(Obs.~\\ref{o:dil}; \\cite[Ch.~3--4]{schulte2018}).}",
  "(Obs.~\\ref{o:dil}; \\cite[Ch.~3--4]{schulte2018}). In the kernel's own closed form, $\\sigma_z = h_0 + \\sigma_w x/U$, the governing ratio "
  "is $\\sigma_w/U$ at the road, which the one-minute record measures and the hourly record does not \\cite[p.~104]{schulte2018}.}"),
 ("$\\sigma_z$ being smallest in classes E--G \\cite[Ch.~18]{seinfeld2016}\\cite[Ch.~3--4]{schulte2018}.",
  "$\\sigma_z$ being smallest in classes E--G \\cite[Ch.~18]{seinfeld2016}\\cite[Ch.~3--4]{schulte2018}. Near the road the kernel is bounded "
  "below by the vehicle-height initial spread $h_0$, so its 500~m range is a property of $h_0$ and $\\sigma_w$ rather than of the emission "
  "factor \\cite[p.~87]{schulte2018}."),
 ("drayage labour studies; truck-parking shortage surveys \\cite{belzer2000,viscelli2016,fhwa_parking2019} & intercept interviews; parking occupancy counts\\\\",
  "drayage labour studies; truck-parking surveys: shortages sit on shoulders, ramps and local streets along major truck corridors, peak from late "
  "night to late morning, and a restriction without a safe alternative relocates the shortage rather than resolving it "
  "\\cite{belzer2000,viscelli2016,fhwa_parking2019} & intercept interviews; parking occupancy by hour, official and unofficial\\\\"),
]
for a, b in EDITS:
    c = s.count(a); assert c == 1, f"anchor count {c}: {a[:70]}"
    s = s.replace(a, b); n += 1
k = s.index("% v7.100e:")
s = s[:k] + ("% v7.100f: heading-phrase math repaired by TL (SO_2 -> S$\\text{O}_2$, the 16 errors); Positionality verb slot; "
             "Schulte--Venkatram 2018 pp.~87, 104 into Obs.~dil, C6 and the stability paragraph; Jason's Law 2015 into the parking row.\n") + s[k:]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100e {h0} -> v7.100f {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; {n} edits")
