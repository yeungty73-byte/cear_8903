r"""patch_v7100l.py -- 2026-10-14 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100k -> v7.100l. Figure 17 brought to the caption contract.
Rule (TL, 01:08 CDT): every figure carries its own analysis and judgement -- a \judgement{H_0 ... statistic ... conclusion} -- and a return
link; the body reasons from that judgement and does not restate its numbers. The v7.100j caption wrote the numbers as prose and had neither
macro; the v7.100j body sentence restated the numbers. Two edits: (1) the Figure 17 caption is rebuilt on the pattern of the caption that
follows Figure 9 (fig:sigma_theta): description, \judgement{...}, and the same return-link token Figure 9 itself carries (copied from the
Figure 9 caption line by regex, so the macro name is never guessed); (2) the 8.2.1 sentence is rewritten as reasoning from the judgement.
Gates: v7.100k present, fig:nightgrid present once, Figure 9 caption carries a return token.
"""
import re, hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert len(t) > 300000 and "% v7.100k" in t and "% v7.100l" not in t, f"input is not v7.100k ({len(t)} chars)"
L = t.split("\n")
i9 = [i for i, l in enumerate(L) if "\\label{fig:mdm_bf}" in l]; assert len(i9) == 1, "Figure 9 caption line not found once"
m = re.search(r"(\\[A-Za-z]+\{sec:[^}]*\}(?:\{[^{}]*\})?)\s*\\label\{fig:mdm_bf\}", L[i9[0]])
assert m, f"no return-link token before \\label{{fig:mdm_bf}}: {L[i9[0]][-160:]!r}"
RET = m.group(1)
i17 = [i for i, l in enumerate(L) if "\\label{fig:nightgrid}" in l]; assert len(i17) == 1, "Figure 17 caption not found once"
CAP = ("\\caption{Heavy traffic on the two legacy streets outside gate hours, before and after the opening (\\repofile{hh_night_grid.py}; "
       "\\repofile{met/hh_night_grid_v1.csv}, \\repofile{met/hh_night_profile_v1.csv}). (a) Weekday hour-of-day share of volume at Brampton Road and "
       "Louisville Road, both directions, ctrl25 against post26, gate hours 06:00--18:00 shaded. (b) Share of volume between 18:00 and 06:00 by "
       "station and window with weekly-block bootstrap 95\\% intervals; the source counts class by day and volume by hour, so heavy night traffic is "
       "the day's class 8--13 count weighted by the day's night share of volume. "
       "\\judgement{$\\mathrm H_0$: the opening lowered the after-hours share of traffic on the legacy streets. Night share 0.20--0.24 at Brampton Road "
       "and 0.16--0.18 at Louisville Road in both summers; post26$-$ctrl25 $-0.003$ $[-0.009, 0.003]$ eastbound and $+0.018$ $[0.011, 0.024]$ westbound at "
       "Brampton, $-0.000$ $[-0.013, 0.012]$ and $-0.007$ $[-0.019, 0.003]$ at Louisville, $+0.01$ in both directions on I-516: $\\mathrm H_0$ rejected on "
       "every street --- the after-hours residual that the gate schedule produces is untouched, and the one movement is upward, westbound on Brampton.} "
       + RET + "\\label{fig:nightgrid}}")
L[i17[0]] = CAP
OLD = "The hour of day says the same from another side: Fig.~\\ref{fig:nightgrid} finds a fifth to a quarter of each weekday's volume on Brampton Road between 18:00 and 06:00 in both summers, a sixth on Louisville Road, and no fall in either after the opening, so whatever the connector carried away it did not carry away the trucks that use these streets while the gates are shut, which are the hours in which \\tabref{tab:pgclass} puts the largest port-sector increment."
NEW = "The hour of day says the same from another side: the judgement of Fig.~\\ref{fig:nightgrid} is that the after-hours residual on both legacy streets survived the opening unchanged, and since those are the hours in which \\tabref{tab:pgclass} puts the largest port-sector increment, the connector relieved the receptors of nothing that arrives while the gates are shut, which is the driver's hour and not the carrier's."
t2 = "\n".join(L); assert t2.count(OLD) == 1, "8.2.1 sentence not found once"; t2 = t2.replace(OLD, NEW)
L = t2.split("\n"); k = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100k"))
L.insert(k + 1, "% v7.100l: Figure 17 caption rebuilt to the contract (description, \\judgement, return link copied from Figure 9); 8.2.1 sentence reasons from the judgement instead of restating it.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100k {h0} -> v7.100l {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; return token {RET!r}")
