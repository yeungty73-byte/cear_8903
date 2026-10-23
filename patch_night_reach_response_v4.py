# patch_night_reach_response_v4.py -- 2026-10-23 CEAR v1.0.34 (turn 9). Replaces the v3 receptor-response line with the v4 line: the week-block run (align_joint_v1_week_stdout.txt)
# did not lower the size, the J6 calibrated grades are stated, and the diagnosis (a wrong-weekday placebo) and the rules it forces (J7-J9) are entered. Guard: a Receptor response
# line must exist; refuses a second run; CRLF kept.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; HEAD = r"\dl{\textsc{Receptor response (foundation).}"
LINE = (r"\dl{\textsc{Receptor response (foundation).} Object: $\beta$, $\mu$g\,m$^{-3}$ of receptor PM$_{2.5}$ per standard deviation of the hourly heavy count on the three TADA roads nearest the corridor, by receptor, window and lag (\repofile{met/hh_diurnal_align_v1.csv}). "
        r"Premise: the roads share the receptor hours and the hours are dependent, so the uncertainty of $\bar\beta$ belongs to the resampling unit and the grade to a reference distribution, not to the hour count (Bertrand, Duflo and Mullainathan 2004; Driscoll and Kraay 1998; Rubin 1981 on the model every bootstrap carries). "
        r"Rules: A5 (grade at $\rho=0$ and $\rho=1$, stands only at $\rho=1$); J1--J4 (one block draw shared across roads and lags; size measured on placebo counts); J5 (ISO-week block, the Driscoll--Kraay bandwidth $m(T)=O(T^{\frac{1}{4}})$ at $T\approx700$ days); J6 ($p_{\mathrm{cal}}$, the observed $\bar\beta$ placed in the placebo reference, supported only at $p_{\mathrm{cal}}\le 0.025$); J7--J9, written from the record below and not yet run: placebo shifts of whole weeks, the weekend flag added to the hour~$\times$~month anomaly cell of both series, and dropped draws counted. "
        r"Record (week blocks, B $400$, $200$ placebos): og all hours $0.172\,[0.075,\,0.302]$, $p_{\mathrm{cal}}=0.000$; og weekdays $0.131\,[0.014,\,0.250]$, $p_{\mathrm{cal}}=0.080$; wv all hours $0.140\,[-0.009,\,0.320]$, $p_{\mathrm{cal}}=0.005$; wv weekdays $0.105\,[0.003,\,0.220]$, $p_{\mathrm{cal}}=0.280$; hh unresolved at every window; weekday declines $\beta_0-\beta_3$ og $0.094\,[0.026,\,0.164]$ and wv $0.095\,[0.025,\,0.174]$, both $p_{\mathrm{cal}}=0.000$; the J4 size did not fall with the longer block ($0.200$, $0.190$, $0.310$, $0.235$ at og all, og weekdays, wv weekdays, hh weekdays), and the weekday windows are the worst. "
        r"Judgement: a size that ignores the block and peaks on weekdays is not serial dependence but a wrong-weekday placebo, since a shift of $k$ days with $7\nmid k$ misaligns the weekly cycle the count and the receptor share and the hour~$\times$~month anomaly removes none of it; the J6 grades above therefore test the response against a wrong-weekday world and are held, not stated, until J7--J9 return the whole-week reference; Ogeecheeton's all-hours response and both weekday declines are the candidates that exceeded every one of two hundred such placebos (D14: a response under test, not an attribution).\dqed}"
        r"{\repofile{align_joint_v1_week_stdout.txt}; \repofile{met/align_joint_v1_placebo_size_week.csv}; \repofile{patch_align_joint_v03.py}; \repofile{graph_rub86a_stdout.txt}}")
def apply(s):
    if "J7--J9, written from the record" in s: return None, "already applied"
    i = s.find(HEAD)
    if i < 0: return None, "no Receptor response line to replace"
    j = s.find("\n", i); return s[:i] + LINE + s[j:], "v3 receptor-response line replaced by the v4 line (week-block record, J6 grades held, J7-J9 entered)"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x\\dqed}{a}\n" + HEAD + " old v3 text\\dqed}{c}\n\\dl{\\textsc{Status.} S3--S6 are rules with literature priors; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and "old v3 text" not in s and s.count("Receptor response") == 1 and s.index("Rule S6.") < s.index("J7--J9, written") < s.index("Status.}"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: v4 replaces the v3 line in place, idempotent; ban list and slash rule hold; the one fraction uses frac")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_response4"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
