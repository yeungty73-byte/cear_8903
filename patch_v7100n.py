r"""patch_v7100n.py -- 2026-10-14 CEAR v1.0.22: hh_preliminary_analysis.tex v7.100m -> v7.100n. Repairs the Figure 18 caption that overprinted
on p.43 of the v7.100m compile: a third \repofile path and four inline \frac terms sat on one caption line, the path letter-spaced across the
line below (the rule learned on v7.100h: paths and formulations belong in a panel's source argument, not a caption). Three edits:
(1) the definitions of sigma_s, rho_s, rho_s^(n), phi_s^min move to a two-argument \dlw line, \textsc{Power map.}, inserted after the
\textsc{Power.} line of the 8.2 MDM panel, with the three paths in its source argument -- \frac stays, because that is where formulation lives;
(2) the caption is rewritten to reference that line and carry the judgement only, no \frac, two \repofile at the head as every other caption;
(3) changelog line. Gates: % v7.100m present, % v7.100n absent, fig:powermap caption found once, Power. line found once, no Power map line yet.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert "% v7.100m" in t and "% v7.100n" not in t and "\\textsc{Power map.}" not in t, f"input is not v7.100m ({len(t)} chars)"
L = t.split("\n")
ic = [i for i, l in enumerate(L) if l.startswith("\\caption{Power of the counted network") and "\\label{fig:powermap}" in l]
assert len(ic) == 1, f"fig:powermap caption line not found once ({len(ic)})"
ip = [i for i, l in enumerate(L) if l.startswith("\\dlw{\\textsc{Power.}") and "sign undetermined" in l]
assert len(ip) == 1, f"Power. panel line not found once ({len(ip)})"
NEWCAP = "\\caption{Power of the counted network against a diversion of Brampton Road's heavy traffic (\\repofile{hh_power_map.py}; \\repofile{met/hh_power_map_v1.csv}), with $\\hat\\sigma_s$, $\\rho_s$, $\\rho_s^{(n)}$ and $\\phi_s^{\\min}$ as defined on the \\textsc{Power map} line of the panel above and $\\mathcal S=A\\cup L\\cup F$: $A=\\{0700,1113,0129\\}$ the port approach, $L=\\{0107,0649\\}$ the legacy streets, $F$ the rest. (a) $\\rho_s$ on the Esri imagery and transportation layers of Fig.~\\ref{fig:map} within $d_s\\le15$~km of Gate~3, marker area $\\propto\\rho_s$; rust $A$, navy $L$, grey $F$. (b) $\\rho_s$ ranked, log scale, dashed line $\\rho_s=2$; ticks give $\\rho_s$ on the Queen--Albers one-step forecast sd ($\\delta=0.98$) where the network model supplies one. \\judgement{$\\mathrm H_0:\\ \\forall s\\in A,\\ \\rho_s\\ge2$. Observed $\\rho_{0700}=0.55$, $\\rho_{1113}=1.17$, $\\rho_{0129}=1.53$ ($1.36$ on the forecast sd), hence $\\neg\\mathrm H_0$; $\\min_{s\\in L\\cup F}\\rho_s=2.68$ and $\\min_{s\\in L}\\rho_s=6.98$, so $\\forall s\\in L\\cup F,\\ \\rho_s\\ge2$; $\\rho^{(n)}_A\\in[3.2,\\,6.8]$ and $\\phi^{\\min}_A\\in[0.29,\\,0.62]$. Object: visibility of a diversion at each counter. Diagnostic: $\\rho_s$, $\\rho_s^{(n)}$, $\\phi_s^{\\min}$. Status: descriptive; it restates the panel's $\\bar H_B/\\sqrt{S_T}\\approx1.2$ at every station and identifies nothing new.} \\tabback{sec:s82}{8.2\\ Network flow and freight dose}}\\label{fig:powermap}"
DLPOWER = '\\dlw{\\textsc{Power map.} For station $s$ with summer-2026 weekday heavy mean $\\bar H_s$, 95\\% interval $[\\ell_s,u_s]$ and $n_s$ weekdays, $\\hat\\sigma_s=\\frac{\\sqrt{n_s}\\,(u_s-\\ell_s)}{2\\,z_{0.975}}$, \\quad $\\rho_s=\\frac{\\bar H_B}{\\hat\\sigma_s}$, \\quad $\\rho_s^{(n)}=\\rho_s\\sqrt{n_s}$, \\quad $\\phi_s^{\\min}=\\frac{2}{\\rho_s^{(n)}}$: $\\rho_s$ is the displacement, in daily sds of $s$, of a complete one-day diversion $B\\to s$; $\\rho_s^{(n)}$ the displacement of the window mean; $\\phi_s^{\\min}$ the diverted fraction below which the window mean of $s$ moves by less than two sds. On the approach $\\rho_{0700}=0.55$, $\\rho_{1113}=1.17$, $\\rho_{0129}=1.53$; on the legacy streets $9.93$ and $6.98$ (Fig.~\\ref{fig:powermap})}{\\repofile{hh_power_map.py}; \\repofile{met/tada_heavy_window_v1.csv}; \\repofile{met/hh_power_map_v1.csv}}'
assert NEWCAP.count("{") == NEWCAP.count("}") and DLPOWER.count("{") == DLPOWER.count("}") and "\\frac" not in NEWCAP
tail = L[ic[0]].split("\\label{fig:powermap}", 1)[1]; assert tail.strip() == "\\end{figure*}", f"unexpected caption tail {tail!r}"
L[ic[0]] = NEWCAP + tail
L.insert(ip[0] + 1, DLPOWER)
k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100m"))
L.insert(k + 1, "% v7.100n (2026-10-14, chat v1.0.22): Figure 18 caption repaired -- definitions (with \\frac) moved to the \\textsc{Power map.} \\dlw line of the 8.2 MDM panel with the paths in its source argument; caption carries the judgement only. hh_power_map.py v0.3.1.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100m {h0} -> v7.100n {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; Power map line after L{ip[0]+1}; caption L{ic[0]+1} rewritten")
