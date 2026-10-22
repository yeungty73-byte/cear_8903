# patch_siting_status_v1.py -- 2026-10-22 CEAR v1.0.33 (turn 25). Replaces the Status line of the siting-on box with the first Savannah run (turn 24,
# designated OSM truck roads, 300 m, block groups) read under rule T1 (fewer than 8 units on a side -> TOO-THIN) and the native re-analysis
# (holc_routes_osm_reanalysis_stdout.txt). No verdict on siting is claimed: every grade contrast is TOO-THIN at block-group grain, the one contrast
# with enough units (inside against outside the 1937 survey) is UNRESOLVED, and the HOLC-polygon run (T2) is named as the next step. Guard on the
# old Status text; refuses a second run; CRLF preserved. Run hh_tex_hygiene.py and recompile (D20).
import re, sys, shutil
p = "hh_preliminary_analysis.tex"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
i = s.find("Siting on, not siting of: the redlining--route test")
if i < 0: sys.exit("siting-on box not found")
j = s.find(r"\end{derivation}", i); blk = s[i:j]
m = re.search(r"\\dl\{\\textsc\{Status\.\}.*?\\dqed\}\{[^}]*\}", blk, flags=re.S)
if not m: sys.exit("Status line not found in the box")
if "block groups, 246 units" in m.group(0): sys.exit("Status already updated; nothing to do")
new = (r"\dl{\textsc{Status.} First run (designated truck roads, 300~m, Chatham block groups, 246 units, 41 inside the 1937 survey): under rule T1 (a side with fewer than 8 units is too thin) "
       r"every grade contrast is too thin ($D$ 4 units, $A$ 4, $E$ 6, the four communities 5), so no siting verdict stands; the one contrast with enough units, inside against outside the 1937 survey, "
       r"is $0.022\,[-0.024,\,0.094]$, $\Pr=0.81$, unresolved. Descriptively, the four $D$ block groups carry no designated-route area, the $E$ (1937 industrial) polygons the most ($0.23$), and three of the five "
       r"community block groups were graded $B$ in 1937, the other two lying outside the survey; the next run takes the 26 HOLC polygons as units (rule T2) and Kait's perimeters as the community list.\dqed}"
       r"{\repofile{holc_routes_osm_stdout.txt}; \repofile{holc_routes_osm_reanalysis_stdout.txt}; \repofile{met/holc_routes_osm/holc_routes_units_v1.csv}}")
s = s[:i] + blk.replace(m.group(0), new, 1) + s[j:]
shutil.copy(p, p + ".bak_status"); open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("Status line of the siting-on box replaced with the turn-24 run under T1")
