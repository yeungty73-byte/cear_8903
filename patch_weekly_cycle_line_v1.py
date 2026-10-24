# patch_weekly_cycle_line_v1.py -- 2026-10-23 CEAR v1.0.34 (turn 13). Inserts the weekly-cycle exposure line into the night-reach box, after the Receptor response line and before Status.
# Source: weekly_amplitude_v1_stdout.txt (turn-12 TL run, hh_weekly_amplitude v0.2, B 2000, A-B rule applied), met/weekly_amplitude_v1_abclean.csv, met/weekly_amplitude_contrasts_v1_abclean.csv,
# met/holc_routes_osm/holc_routes_units_v1.csv. Guard: Receptor response line present; refuses a second run; CRLF kept.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; HEAD = r"\dl{\textsc{Receptor response (foundation).}"
LINE = (r"\dl{\textsc{Weekly cycle (exposure contrast).} Object: $A_x$, the weekday-minus-weekend mean of the hour~$\times$~month anomaly of series $x$, for the three receptors and Tybee in $\mu$g\,m$^{-3}$ and for the three counted roads in count standard deviations (\repofile{hh_weekly_amplitude.py}, rules E1--E5; Bayesian bootstrap over ISO weeks; hours failing the A--B channel rule removed, K5). "
        r"Premise: the hourly foundation attributed six tenths of Ogeecheeton's response to the weekend class of the anomaly cell, so the weekly cycle is the first exposure quantity to compare across receptors, and, since the receptors' block groups were graded B in 1937 or lie outside the survey, the comparison is receptor against the regional reference, not grade against grade. "
        r"Record (B $2000$): roads $A_H$ $1.07\,[1.01,\,1.13]$, $1.05\,[1.01,\,1.08]$, $1.25\,[1.21,\,1.28]$ sd, supported; receptors og $0.12\,[-0.18,\,0.42]$, wv $0.07\,[-0.29,\,0.41]$, hh $-0.29\,[-0.94,\,0.29]$ (50 weeks), Tybee $0.20\,[-0.33,\,0.74]$, all unresolved; contrasts against Tybee og $-0.08\,[-0.72,\,0.52]$, wv $-0.15\,[-0.76,\,0.50]$, hh $-0.51\,[-1.32,\,0.30]$, all unresolved; the A--B rule removed $3.5$ per cent of Hudson Hill's hours and none of the others'. "
        r"Rule E6, written from this record: a shared mean cycle can move $\beta$ by at most $A_H A_a\,p(1-p)$ with $p$ the weekend share, which is $0.03$ at og and $0.02$ at wv against the $0.10$ and $0.08$ that the weekend cell removed, so the removed quantity is the weekend-specific diurnal shape, to be measured as the covariance of the two series' hour~$\times$~weekend cell components and split into a mean part and a profile part (\repofile{patch_weekly_amplitude_v03.py}, fixture passed; run owed). "
        r"Judgement: the heavy count has a weekday cycle of about one standard deviation at every counted road, and the receptors' PM$_{2.5}$ has none that the record can resolve at the receptor or against Tybee, the detectable limit being about $0.3$ to $0.6$ $\mu$g\,m$^{-3}$ at 95 per cent; what the hourly cell removed was therefore not a weekend offset but a weekend shape, and E6 is the instrument that will measure it (D14: an exposure contrast under test; the 1937 grades of these block groups forbid a redlined-against-not reading of these receptors).\dqed}"
        r"{\repofile{weekly_amplitude_v1_stdout.txt}; \repofile{met/weekly_amplitude_v1_abclean.csv}; \repofile{met/weekly_amplitude_contrasts_v1_abclean.csv}; \repofile{met/holc_routes_osm/holc_routes_units_v1.csv}}")
def apply(s):
    if "Weekly cycle (exposure contrast)" in s: return None, "already applied"
    i = s.find(HEAD)
    if i < 0: return None, "Receptor response line not found"
    j = s.find("\n", i); return s[:j + 1] + LINE + "\n" + s[j + 1:], "weekly-cycle exposure line inserted after the receptor-response line"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n" + HEAD + " x\\dqed}{a}\n\\dl{\\textsc{Status.} S3--S6 are rules; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and s.index("Receptor response") < s.index("Weekly cycle (exposure") < s.index("Status.}"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: weekly-cycle line placed between the receptor-response line and Status, idempotent; ban list and slash rule hold; no fraction in the line")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_weekly"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
