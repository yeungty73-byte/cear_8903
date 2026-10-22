# patch_siting_box_v1.py -- 2026-10-21 CEAR v1.0.33 (turn 23). Inserts one derivation box, "Siting on, not siting of: the redlining-route test",
# immediately after the aggregation-admissibility box (anchor: the Staircase 4 scale line of turn 21, then its \end{derivation}). The box states the
# rule of hh_holc_routes.py (Mohai and Saha's siting-on design: HOLC grades fixed in 1937, connector roads after), the inputs it needs, the two
# literature premises from Hricko 2008 and Karner 2010, and its status (selftest passed on a planted pattern; the Savannah run waits on four inputs).
# secref stylometry throughout; guard on the box title; .bak written; CRLF preserved. Run hh_tex_hygiene.py and recompile (D20).
import sys, shutil
p = "hh_preliminary_analysis.tex"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
TITLE = "Siting on, not siting of: the redlining--route test"
if TITLE in s: sys.exit("box already present; nothing to do")
anchor = r"\dl{\textsc{Staircase} 4, scale (rule F10)."
i = s.find(anchor)
if i < 0 or s.count(anchor) != 1: sys.exit(f"anchor count {s.count(anchor)} (need 1): Staircase 4 line")
j = s.find(r"\end{derivation}", i)
if j < 0: sys.exit("no \\end{derivation} after the anchor")
j += len(r"\end{derivation}")
box = "\n".join([
 r"\begin{derivation}{" + TITLE + "}",
 r"\dgoal{Decide whether the designated truck routes of the terminal sit on the 1937 HOLC grades and on the four communities, before any pollutant is read against grade.}",
 r"\dl{\textsc{Stage.} Units $u$ are the Chatham block groups; $g(u)\in\{A,B,C,D,N\}$ is the area-weighted HOLC grade of 1937 ($N$: under half the unit inside the 1937 survey); $r(u)\in[0,1]$ is the share of the unit's area within 300~m of a designated truck route; $h(u)\in\{0,1\}$ marks the four communities.}{\repofile{hh_holc_routes.py}; \repofile{met/corridor_tags_v1.csv}}",
 r"\dl{\textsc{Oath} 1 (order of events). The grades were fixed in 1937; the terminal and its connectors came after; therefore $\Pr\{r(D)-r(A\cup B)>0\}$ is a test of siting \emph{on} the graded map, not of grading around the roads.}{Mohai and Saha (2015), \secref{sec:admissible}{\S8 Admissible Statements}}",
 r"\dl{\textsc{Oath} 2 (the quantity). Contrasts $r(D)-r(A\cup B)$, $r(D)-r(C)$ and $r(h{=}1)-r(h{=}0)$, each a Bayesian bootstrap over units with Dirichlet$(1,\dots,1)$ weights, graded by the rule of \hyperref[dr:grade]{the grading rule}; the same three contrasts on the EJScreen burden percentile.}{\repofile{hh_holc_routes.py}, selftest}",
 r"\dl{\textsc{Note} (premise from the literature). An access road and off-ramp through a low-income Black neighbourhood between terminal and interstate is the recorded pattern at Charleston's Rosemont; the daytime reach of such a corridor is 115--570~m and its stable-night reach 2--3~km.}{Hricko (2008) p.~A80; Karner et al. (2010); Hu et al. (2009)}",
 r"\dl{\textsc{Pigeonholes.} Inputs, each recorded in the inventory before the script reads it: the 1937 Savannah polygons (26: A~3, B~8, C~4, D~8, E~3, $E$ excluded), the designated-route subset of the corridor tags, the four perimeters as a unit list, the Chatham block-group EJScreen table.}{\repofile{inventory/inventory_3roots.csv}}",
 r"\dl{\textsc{Status.} The selftest recovers a planted pattern ($r(D)-r(A\cup B)=0.55\,[0.31,0.79]$, $\Pr=1.000$); the Savannah run has not been made, so no verdict on siting stands in this document; the block-level pollutant contrasts of \hyperref[dr:redline]{the redlining derivation} are the only redlining statements in force.\dqed}{\repofile{holc_routes_selftest_stdout.txt}}",
 r"\end{derivation}"])
s = s[:j] + "\n" + box + s[j:]
shutil.copy(p, p + ".bak_siting"); open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("siting-on box inserted after the aggregation-admissibility box; backup", p + ".bak_siting")
