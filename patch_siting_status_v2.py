# patch_siting_status_v2.py -- 2026-10-22 CEAR v1.0.33 (turn 26). Rewrites the Status line of the siting-on box with the T2 runs (26 HOLC polygons as units;
# holc_routes_t2_osm_stdout.txt, holc_routes_t2_ors_stdout.txt) and the native re-analysis (holc_routes_t2_reanalysis_stdout.txt), beside the block-group
# run of turn 24. Guard: requires the turn-25 Status text; refuses a second run; CRLF preserved. Run hh_tex_hygiene.py and recompile (D20).
import re, sys, shutil
p = "hh_preliminary_analysis.tex"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
i = s.find("Siting on, not siting of: the redlining--route test")
if i < 0: sys.exit("siting-on box not found")
j = s.find(r"\end{derivation}", i); blk = s[i:j]
m = re.search(r"\\dl\{\\textsc\{Status\.\}.*?\\dqed\}\{[^}]*\}", blk, flags=re.S)
if not m: sys.exit("Status line not found")
if "26 HOLC polygons as units" in m.group(0): sys.exit("Status already at the T2 version; nothing to do")
if "block groups, 246 units" not in m.group(0): sys.exit("Status line is not the turn-25 text; refusing")
new = (r"\dl{\textsc{Status.} Two grains, two route sets, no siting verdict. Block groups (246; 41 inside the 1937 survey): every grade contrast too thin under rule T1; inside against outside the survey $0.022\,[-0.024,\,0.094]$, unresolved. "
       r"The 26 HOLC polygons as units (rule T2), designated truck roads: $D$ holds the largest route share ($0.198$ against $A$ $0.096$, $B$ $0.054$, $C$ $0.062$, $E$ $0.100$), yet $r(D)-r(A\cup B)=0.115\,[-0.054,\,0.409]$, $\Pr=0.90$, unresolved, "
       r"and one polygon carries it: without the single $D$ polygon lying wholly inside the 300~m band the contrast is $0.014\,[-0.105,\,0.170]$, $\Pr=0.59$; the share of polygons touched by a designated road is flat across grades ($A$ 0.33, $B$ 0.25, $C$ 0.25, $D$ 0.38). "
       r"The driven gate-to-interstate paths touch no 1937 polygon within 300~m (rule T1b, no variation): the connectors run outside the 1937 city. Of the four communities, West Savannah alone lies on the 1937 map (graded $B$); Hudson Hill, Woodville and Ogeecheeton lie outside it, "
       r"so the redlining grade is not the instrument for them, and the post-1937 annexation and land-use record is. The pollutant-by-grade gap of the block file stands on its own evidence, not on route proximity.\dqed}"
       r"{\repofile{holc_routes_t2_osm_stdout.txt}; \repofile{holc_routes_t2_ors_stdout.txt}; \repofile{holc_routes_t2_reanalysis_stdout.txt}; \repofile{holc_routes_bg_osm_v3_stdout.txt}}")
s = s[:i] + blk.replace(m.group(0), new, 1) + s[j:]
shutil.copy(p, p + ".bak_status2"); open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("Status line of the siting-on box rewritten with the T2 runs")
