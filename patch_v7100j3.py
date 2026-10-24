r"""patch_v7100j3.py -- 2026-10-14 CEAR v1.0.20: hh_preliminary_analysis.tex v7.100i -> v7.100j (rev 3).
Rev 2 stopped on StopIteration: the document is two-column and its full-width figures are figure* environments, so the closer is
\end{figure*}, which "\end{figure}" does not match. Rev 3 matches the prefix and copies the closer it finds. Three content-anchored edits:
 1. L1518 regulatory-standing line rewritten (the FRM/FEM record is in hand and read in tab:femrecon; it is the standing the sensors lack).
 2. Figure 17 (fig_night_grid) after the Figure 9 environment -- opening line copied whole from Figure 9 with the file name swapped,
    whatever macro it uses; closer copied from Figure 9's closer -- caption in the Object--Diagnostic--Status form.
 3. One sentence in 8.2.1 after the paragraph ending "attribute nothing".
Gates: v7.100i present, no fig:nightgrid / fig_night_grid yet, each anchor exactly once. Nothing is written unless all pass.
RUN ONLY ON THE REAL FILE: `git checkout -- hh_preliminary_analysis.tex` first if the working copy is the 5,845-byte fixture.
"""
import hashlib
P = "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n"); h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert len(t) > 300000, f"this is not the paper ({len(t)} chars) -- restore it with: git checkout -- hh_preliminary_analysis.tex"
assert "% v7.100i" in t and "fig:nightgrid" not in t and "fig_night_grid" not in t, "input is not v7.100i or already has F17"
OLD = "\\dl{Regulatory standing, settled by rule: NAAQS comparison requires FRM/FEM data \\cite{cfr58}. The PurpleAir difference has no standing; the T640 difference is matched by its placebo. The actionable form is a \\S58.10 network-plan request for a west-side site, with the record that the west side had three FRM sites and now has one (Fig.~\\ref{fig:westside})}{\\dqed}"
NEWL = "\\dl{Regulatory standing, settled by rule: comparison with the NAAQS requires an FRM or FEM record \\cite{cfr58}, which the county holds at one site and this report reads in \\tabref{tab:femrecon}; it is the standing the sensors lack, and the T640 difference, which has it, is matched by its own placebo dates. The actionable form is a \\S58.10 network-plan request for a west-side site, with the record that the west side had three FRM sites and now has one (Fig.~\\ref{fig:westside})}{\\dqed}"
assert t.count(OLD) == 1, f"standing line found {t.count(OLD)} times"
L = t.split("\n")
i_beg_l = [i for i, l in enumerate(L) if l.lstrip().startswith("\\begin{figure") and "fig_mdm_510649_bf" in l]
assert len(i_beg_l) == 1, f"Figure 9 opening line found {len(i_beg_l)} times"
i_beg = i_beg_l[0]; i_end = next(j for j in range(i_beg, len(L)) if "\\end{figure" in L[j])
ENDL = L[i_end][L[i_end].index("\\end{figure"):].split("}")[0] + "}"
k = [i for i, l in enumerate(L) if "co-timing" in l and "attribute nothing" in l]
assert len(k) == 1, f"8.2.1 reading paragraph found {len(k)} times"
CAP = ("\\caption{Heavy traffic on the two residential streets outside gate hours, before and after the opening (\\repofile{hh_night_grid.py}; "
       "\\repofile{met/hh_night_grid_v1.csv}, \\repofile{met/hh_night_profile_v1.csv}). (a) Weekday hour-of-day share of volume at Brampton Road and "
       "Louisville Road, both directions, ctrl25 against post26, gate hours 06:00--18:00 shaded. (b) Share of volume between 18:00 and 06:00 by "
       "station and window, weekly-block bootstrap 95\\% intervals; the heavy count is daily in the source, so the night share of heavy traffic is "
       "the day's class 8--13 count weighted by the day's night share of volume. Object: the after-hours residual on the legacy grid. Diagnostic: "
       "night share 0.20--0.24 at Brampton Road and 0.16--0.18 at Louisville Road in both summers; post26$-$ctrl25 at Brampton $-0.003$ "
       "$[-0.009, 0.003]$ eastbound and $+0.018$ $[0.011, 0.024]$ westbound, at Louisville $-0.000$ $[-0.013, 0.012]$ and $-0.007$ $[-0.019, 0.003]$, "
       "at I-516 $+0.01$ in both directions. Status: descriptive; the opening removed none of the after-hours traffic from either street, and the "
       "stable-hour dose that traffic implies is read through \\tabref{tab:pgclass}, not here.\\label{fig:nightgrid}}")
SENT = "The hour of day says the same from another side: Fig.~\\ref{fig:nightgrid} finds a fifth to a quarter of each weekday's volume on Brampton Road between 18:00 and 06:00 in both summers, a sixth on Louisville Road, and no fall in either after the opening, so whatever the connector carried away it did not carry away the trucks that use these streets while the gates are shut, which are the hours in which \\tabref{tab:pgclass} puts the largest port-sector increment."
L = "\n".join(L).replace(OLD, NEWL).split("\n")
L[i_end + 1:i_end + 1] = [L[i_beg].rstrip().replace("fig_mdm_510649_bf", "fig_night_grid"), CAP, ENDL]
L.insert(k[0] + 1, SENT)
c = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100i"))
L.insert(c + 1, "% v7.100j: regulatory-standing line rewritten (FRM/FEM record is in hand, tab:femrecon); Figure 17 fig_night_grid with Object--Diagnostic--Status caption after Figure 9; one sentence in 8.2.1 reading it.")
s = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"v7.100i {h0} -> v7.100j {hashlib.sha1(s.encode()).hexdigest()[:12]}, {len(s)} chars; standing line, Figure 17 after L{i_end+1} ({ENDL}), 8.2.1 sentence after L{k[0]+1}")
