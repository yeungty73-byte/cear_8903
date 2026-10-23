# patch_night_reach_response_v3.py -- 2026-10-23 CEAR v1.0.34 (turn 8). Replaces the v2 receptor-response line (applied in the turn-7 TL run) with the v3 line, which carries the
# turn-7 joint run and its placebo size (align_joint_v1_stdout.txt): the day-block size was 0.195-0.280 against a nominal 0.05, so every grade of the hourly foundation is suspended
# until the week-block, placebo-calibrated run (rules J5, J6; hh_align_joint v0.2) returns. Guard: a Receptor response line must exist; refuses a second run; CRLF kept.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; HEAD = r"\dl{\textsc{Receptor response (foundation).}"
LINE = (r"\dl{\textsc{Receptor response (foundation).} Object: $\beta$, $\mu$g\,m$^{-3}$ of receptor PM$_{2.5}$ per standard deviation of the hourly heavy count on the three TADA roads nearest the corridor, by receptor, window and lag (\repofile{met/hh_diurnal_align_v1.csv}). "
        r"Premise: the roads are counted on the same receptor hours and the hours are serially dependent, so the uncertainty of $\bar\beta$ is a property of the resampling unit, not of the hour count (Bertrand, Duflo and Mullainathan 2004; Driscoll and Kraay 1998). "
        r"Rules: A5, the equal-weight road mean is graded at $\rho=0$ and $\rho=1$ and a grade stands only at $\rho=1$; J1--J4, one block-bootstrap draw per receptor and window shared across roads and lags, with the size of the grading rule measured on placebo counts shifted by a random whole number of days; J5, the block is the ISO week, the shortest block the Driscoll--Kraay bandwidth $m(T)=O(T^{\frac{1}{4}})$ admits at $T\approx 700$ days; J6, the grade is taken against the placebo reference distribution as well as against zero, and a grade that fails J6 is unresolved. "
        r"Record: under A5, og all hours $0.177$, $\Pr(\bar\beta>0)=0.997$ at $\rho=1$, and og weekdays $0.137$, $0.983$, are the only cells supported at both bounds; under J1--J4 with day blocks (B $400$, $200$ placebos) og all hours $0.170\,[0.053,\,0.297]$, $\Pr=0.995$, og weekdays $0.137\,[0.033,\,0.233]$, wv weekdays $0.102\,[0.003,\,0.205]$, $\Pr=0.975$, with weekday declines $\beta_0-\beta_3$ og $0.091\,[0.021,\,0.162]$ and wv $0.095\,[0.023,\,0.186]$; but the placebo size of that rule is $0.195$ (og, all), $0.225$ (og, weekdays), $0.280$ (wv, weekdays), $0.130$ (wv, all) against a nominal $0.05$, and the seasonal windows sit at $0.02$--$0.12$. "
        r"Judgement: the day block is shorter than the dependence it must contain, so no hourly grade is stated here as supported; the og response is the one quantity that survives A5 and it is held as a candidate until the week-block, placebo-calibrated run (J5, J6) returns its $p_{\mathrm{cal}}$; the lag profile is held likewise (D14: a response under test, not an attribution).\dqed}"
        r"{\repofile{align_joint_v1_stdout.txt}; \repofile{met/align_joint_v1_placebo_size.csv}; \repofile{met/align_pool_bounds_v1.csv}; \repofile{hh_align_joint.py}; \repofile{graph_dk86a_stdout.txt}}")
def apply(s):
    if "J6, the grade is taken" in s: return None, "already applied"
    i = s.find(HEAD)
    if i < 0: return None, "no Receptor response line to replace (run patch_night_reach_response_v2 first)"
    j = s.find("\n", i); return s[:i] + LINE + s[j:], "v2 receptor-response line replaced by the v3 line (day-block size, J5-J6 suspension)"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x\\dqed}{a}\n" + HEAD + " old v2 text\\dqed}{c}\n\\dl{\\textsc{Status.} S3--S6 are rules with literature priors; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and "old v2 text" not in s and s.count("Receptor response") == 1 and s.index("Rule S6.") < s.index("J6, the grade is taken") < s.index("Status.}"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    s3, m3 = apply("no line here"); assert s3 is None and "no Receptor" in m3
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: v3 replaces the v2 line in place, idempotent, refuses when absent; ban list and slash rule hold; the one fraction uses frac")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_response3"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
