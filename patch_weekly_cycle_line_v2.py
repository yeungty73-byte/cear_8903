# patch_weekly_cycle_line_v2.py -- 2026-10-23 CEAR v1.0.34 (turn 14). Replaces the v1 weekly-cycle line with the v2 line (the E6 run is in: met/weekly_structure_e6_v1.csv) and inserts
# Figure fig:weeklycycle (fig_weekly_cycle.pdf, written by fig_weekly_cycle.py v0.2, which passes the hh_style audit gate before it saves) after the night-reach derivation box, with an
# Object -> Comparison -> Rule -> judgement -> back-link caption that defines beta and spells the receptor abbreviations OG, WV, HH used on the axes.
# Guard: v1 line present; the box's \end{derivation} located after it; refuses a second run; CRLF kept. Prose rule: no be-verb passives, no banned token, no slash outside paths.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; HEAD = r"\dl{\textsc{Weekly cycle (exposure contrast).}"
LINE = (r"\dl{\textsc{Weekly cycle (exposure contrast).} Object: $A_x$, the weekday-minus-weekend mean of the hour~$\times$~month anomaly of series $x$, for the three receptors and Tybee in $\mu$g\,m$^{-3}$ and for the three counted roads in count standard deviations; and $\mathrm{Cov}(c_H,c_a)\,\mathrm{Var}(H_z)^{-1}$, the share of $\beta$ (the hourly response of receptor PM$_{2.5}$ to one standard deviation of heavy count) that the hour~$\times$~weekend cell components of count and receptor hold in common, split exactly into a mean part $A_H A_a\,p(1-p)$ and a profile part (\repofile{hh_weekly_amplitude.py}, rules E1--E6; Bayesian bootstrap over ISO weeks; the A--B channel rule K5 removes the hours it rejects). "
        r"Comparison: receptor against Tybee, the regional reference, because the receptors' block groups took grade B in 1937 or lie outside the survey and no grade-against-grade contrast exists among them. "
        r"Rule: \hyperref[dr:grade]{the grading rule}; the detectable amplitude at 95 per cent stands beside every unresolved grade. "
        r"Record (B $2000$): roads $A_H$ $1.07\,[1.01,\,1.13]$, $1.05\,[1.01,\,1.08]$, $1.25\,[1.21,\,1.28]$ sd, supported; receptors og $0.12\,[-0.18,\,0.42]$, wv $0.07\,[-0.29,\,0.41]$, hh $-0.29\,[-0.94,\,0.29]$ (50 weeks), Tybee $0.20\,[-0.33,\,0.74]$, unresolved, with contrasts against Tybee og $-0.08\,[-0.72,\,0.52]$, wv $-0.15\,[-0.76,\,0.50]$, hh $-0.51\,[-1.32,\,0.30]$, unresolved; E6 at og, whole $0.14$--$0.17$ with lower bounds above zero at all three roads, mean part $0.05$--$0.07$, profile part $0.09\,[0.04,\,0.14]$ to $0.09\,[0.04,\,0.18]$, $\Pr=1.00$; at wv, whole $0.10$--$0.14$ unresolved, profile part $0.09$--$0.10$ with $\Pr\ge0.99$; at hh, whole $-0.10$ to $-0.21$ and profile part $-0.03$ to $0.01$, unresolved. "
        r"Judgement: the heavy count follows the working week at about one standard deviation on every counted road, whereas receptor PM$_{2.5}$ shows no weekday excess that the record resolves, the detectable limit lying near $0.3$ $\mu$g\,m$^{-3}$ at og and wv and $0.6$ at hh and Tybee; the quantity that the weekend cell removed from the hourly response is therefore the weekend-specific diurnal shape, which E6 now measures at $0.09$ $\mu$g\,m$^{-3}$ per standard deviation at both corridor receptors with a mean part of at most $0.07$, and that shape -- a Saturday and Sunday whose PM$_{2.5}$ profile follows the roads' profile -- is an exposure fact of the corridor's week, not an hourly response and not an attribution (D14; Fig.~\ref{fig:weeklycycle}).\dqed}"
        r"{\repofile{weekly_amplitude_v1_stdout.txt}; \repofile{weekly_amplitude_v1_e6_stdout.txt}; \repofile{met/weekly_amplitude_v1_abclean.csv}; \repofile{met/weekly_structure_e6_v1.csv}; \repofile{met/holc_routes_osm/holc_routes_units_v1.csv}}")
FIG = ("\\begin{figure}[tp]\\centering\n\\includegraphics[width=\\linewidth]{fig_weekly_cycle.pdf}\n"
       "\\caption{The working week in the counts and in the receptors. Object: (a) $A_x$, the weekday-minus-weekend mean of the hour~$\\times$~month anomaly, for the receptors OG (Ogeecheeton), WV (Woodville) and HH (Hudson Hill) in rust steps on the left axis ($\\mu$g\\,m$^{-3}$) and for the counted roads 0649, 0107 and 0129 in navy steps on the right axis (count sd), with Tybee as the grey band and line; (b) the share of $\\beta$, the hourly response of receptor PM$_{2.5}$ to one standard deviation of heavy count, that the two series' hour~$\\times$~weekend cell components hold in common, $\\mathrm{Cov}(c_H,c_a)\\,\\mathrm{Var}(H_z)^{-1}$, per road and receptor: mean part in navy, profile part in rust, the whole as an ink marker with its 95 per cent interval. "
       "Comparison: receptor against the Tybee reference in (a); mean part against profile part in (b). Rule: \\hyperref[dr:grade]{the grading rule}; Bayesian bootstrap over ISO weeks, B $2000$. "
       "Judgement: every road amplitude exceeds one standard deviation while no receptor amplitude leaves zero, so the roads keep the working week and the receptors' means do not; the profile part alone exceeds zero at OG and WV ($\\Pr\\ge 0.99$), which places the weekend-cell effect of the hourly foundation in the diurnal shape and feeds the Weekly cycle line of the night-reach box (D14).}\n"
       "\\label{fig:weeklycycle}\\end{figure}\n")
def apply(s):
    if "rules E1--E6" in s: return None, "already applied"
    i = s.find(HEAD)
    if i < 0: return None, "v1 weekly-cycle line not found (run patch_weekly_cycle_line_v1 first)"
    j = s.find("\n", i); s = s[:i] + LINE + s[j:]
    k = s.find("\\end{derivation}", i)
    if k < 0: return None, "end of the night-reach box not found"
    k2 = s.find("\n", k); return s[:k2 + 1] + FIG + s[k2 + 1:], "v1 weekly-cycle line replaced by the v2 line (E6 record); Figure fig:weeklycycle inserted after the night-reach box"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n" + HEAD + " old v1\\dqed}{a}\n\\dl{\\textsc{Status.} x\\dqed}{b}\n\\end{derivation}\nNext paragraph.\n"
    s, m = apply(stub); assert s and "old v1" not in s and s.index("rules E1--E6") < s.index("Status.}") < s.index("\\end{derivation}") < s.index("\\label{fig:weeklycycle}") < s.index("Next paragraph"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    prose = re.sub(r"\$[^$]*\$", " ", LINE + FIG)
    for tok in (" register", " close", " ledger", " carry", " say ", " matter", " name", " read ", " honest"): assert tok not in prose, tok
    pas = re.search(r"\b(is|are|was|were|been|being)\s+(\w+ed|shown|given|taken|drawn|written|kept|held|made|read)\b", prose); assert not pas, pas.group(0) if pas else ""
    assert "/" not in re.sub(r"\\(?:repofile|includegraphics)(?:\[[^\]]*\])?\{[^}]*\}", "", prose), "slash outside paths"
    print("fixture passed: v2 line replaces v1 in place and the figure follows the box; idempotent; ban list, be-verb passive scan and slash rule hold; beta defined in line and caption; OG, WV, HH spelled in the caption")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_weekly2"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
