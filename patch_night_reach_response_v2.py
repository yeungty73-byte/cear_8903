# patch_night_reach_response_v2.py -- 2026-10-23 CEAR v1.0.34 (turn 7). Supersedes patch_night_reach_response_v1 (never to be applied): the v1 line rested on hh_align_pool v0.1,
# whose pooling treated three roads sharing every receptor hour as independent evidence. v2 states the record under the dependence bounds of rule A5 (met/align_pool_bounds_v1.csv)
# and defers the lag profile to the joint estimator hh_align_joint.py (rules J1-J4). If the v1 line is present it is replaced; otherwise the v2 line is inserted before the Status line.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; ANCHOR = r"\dl{\textsc{Status.} S3--S6 are rules with literature priors"
LINE = (r"\dl{\textsc{Receptor response (foundation).} Object: $\beta$, $\mu$g\,m$^{-3}$ of receptor PM$_{2.5}$ per standard deviation of the hourly heavy count at one TADA road, by receptor, window and lag (\repofile{met/hh_diurnal_align_v1.csv}). "
        r"Premise: the three roads are counted on the same receptor hours, so their $\beta$ are one body of evidence whose correlation $\rho$ is unknown from the summaries. Rule A5: the equal-weight mean $\bar\beta$ is graded at both ends of the dependence range, $\rho=0$ and $\rho=1$; a grade stands only if it holds at $\rho=1$ (Bertrand, Duflo and Mullainathan 2004: dependence ignored is a rejection rate inflated). "
        r"Record (lag~0): og, all hours $0.177$, $\Pr(\bar\beta>0)$ $1.000$ at $\rho=0$ and $0.997$ at $\rho=1$, interval under full dependence $[0.050,\,0.305]$, supported positive; og, weekdays $0.137$, $0.983$ at $\rho=1$, $[0.010,\,0.264]$, supported positive; wv, all hours $0.134$, $0.996$ at $\rho=0$ but $0.937$ at $\rho=1$, unresolved; wv, weekdays $0.952$ at $\rho=1$, unresolved; hh unresolved at every window and both bounds; ctrl25, pre26 and post26 unresolved at every receptor once $\rho=1$ is admitted. "
        r"Judgement: the one response that survives any correlation among the roads is Ogeecheeton's, about a sixth of a microgram per standard deviation of the heavy count within the hour; Woodville's sign is positive at every road and lag but its grade depended on the independence the design cannot grant, so it is unresolved until the joint estimator (rules J1--J4, \repofile{hh_align_joint.py}) returns the covariance the data impose; the lag profile and its $\Pr(\text{decline})$ are owed by that estimator and are not stated here (D14: a response, not an attribution).\dqed}"
        r"{\repofile{met/align_pool_bounds_v1.csv}; \repofile{align_joint_v01_selftest_stdout.txt}; \repofile{graph_bdm86a_stdout.txt}}")
def apply(s):
    if "Rule A5" in s: return None, "already applied"
    i = s.find(r"\dl{\textsc{Receptor response (foundation).}")
    if i >= 0:
        j = s.find("\n", i); return s[:i] + LINE + s[j:], "v1 receptor-response line replaced by the v2 line (A5 bounds)"
    i = s.find(ANCHOR)
    if i < 0: return None, "night-reach Status anchor not found"
    return s[:i] + LINE + "\n" + s[i:], "v2 receptor-response line inserted before the night-reach Status line"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x\\dqed}{a}\n" + ANCHOR + "; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and s.index("Rule S6.") < s.index("Rule A5") < s.index("Status.} S3--S6"), m
    old = stub.replace(ANCHOR, "\\dl{\\textsc{Receptor response (foundation).} old v1 text\\dqed}{c}\n" + ANCHOR)
    s2, m2 = apply(old); assert s2 and "old v1 text" not in s2 and s2.count("Receptor response") == 1 and "replaced" in m2, m2
    s3, m3 = apply(s2); assert s3 is None and "already" in m3
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: v2 inserts before Status, replaces a v1 line when present, idempotent; ban list and slash rule hold")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_response2"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
