r"""patch_v7100m.py (rev 3) -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100k/l -> v7.100m. Written against the live file
(394,549 chars, ae9a2ce0338a, as attached by TL), not a flattened digest: (1) Figure 18 (fig:powermap) is spliced as a figure* in the
file's idiom immediately after the fig:nightgrid figure*; (2) one period is inserted into the 8.2 Reading paragraph after "which street
drives which."; (3) a changelog line follows % v7.100k. Gates: % v7.100k present, fig:powermap absent, both anchors present exactly once,
drop-in braces balanced. Content anchors only -- no hash gate, per the rule learned on v7.100h.
"""
import hashlib
P = "hh_preliminary_analysis.tex"; D = "literature/sec82_powermap_v1.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100k" in t and "fig:powermap" not in t, f"input already carries the power map or is not v7.100k+ ({len(t)} chars)"
A1 = "\\label{fig:nightgrid}\n\\end{figure*}\n"
A2 = "moved without ever declaring which street drives which."
assert t.count(A1) == 1, f"nightgrid figure close not found once ({t.count(A1)})"
assert t.count(A2) == 1, f"8.2 Reading anchor not found once ({t.count(A2)})"
drop = open(D, encoding="utf-8").read().replace("\r\n", "\n")
fig = "\n".join(l for l in drop.split("\n") if not l.startswith("%")).strip("\n") + "\n"
assert fig.count("{") == fig.count("}") and fig.count("\\label{fig:powermap}") == 1, "drop-in malformed"
BODY = " Fig.~\\ref{fig:powermap} gives that want of power its map: $\\rho_s\\ge2$ holds on $L\\cup F$ and fails on $A$, so the counters that could register a day of Brampton's trucks are the legacy streets and the far field, where a diverted truck does not run, while on the approach, where it would, the window mean moves two of its sds only if the diverted fraction exceeds $\\phi^{\\min}_A\\in[0.29,0.62]$ and holds for the whole summer."
t = t.replace(A1, A1 + fig, 1).replace(A2, A2 + BODY, 1)
L = t.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100k"))
L.insert(k + 1, "% v7.100m (2026-10-14, chat v1.0.22): Figure 18 fig:powermap (hh_power_map.py v0.3, Esri basemap, VQA 0/0/0) after fig:nightgrid; formal caption with \\judgement; one period in the 8.2 Reading paragraph.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"{h0} -> v7.100m {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; figure after fig:nightgrid; body period after {A2[-30:]!r}")
