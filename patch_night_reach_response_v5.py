# patch_night_reach_response_v5.py -- 2026-10-23 CEAR v1.0.34 (turn 10). Replaces the v4 receptor-response line with the v5 line: the J7+J8 run (align_joint_v1_week_s7_dow_stdout.txt,
# met/align_joint_v1_week_s7_dow.csv) is the record, and it changes what the foundation claims. Guard: a Receptor response line must exist; refuses a second run; CRLF kept.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"; HEAD = r"\dl{\textsc{Receptor response (foundation).}"
LINE = (r"\dl{\textsc{Receptor response (foundation).} Object: $\beta$, $\mu$g\,m$^{-3}$ of receptor PM$_{2.5}$ per standard deviation of the hourly heavy count on the three TADA roads nearest the corridor, by receptor, window and lag (\repofile{met/hh_diurnal_align_v1.csv}). "
        r"Premise: the roads share the receptor hours, the hours are dependent, and both series hold a weekday cycle; the uncertainty of $\bar\beta$ belongs to the resampling unit, the grade to a reference distribution, and the estimand to the anomaly cell that defines it (Bertrand, Duflo and Mullainathan 2004; Driscoll and Kraay 1998; Rubin 1981). "
        r"Rules: A5; J1--J4; J5 (ISO-week block); J6 ($p_{\mathrm{cal}}$ against the placebo reference); J7 (placebo shifts of whole weeks); J8 (the weekend flag joins the hour~$\times$~month anomaly cell of both series); J9 (dropped draws counted); J10 (a grade is stated only when the posterior is supported, $p_{\mathrm{cal}}\le 0.025$ and the rule's own size is at most $0.08$, the three printed side by side); J11 (the placebo reference is kept and its centre tested against zero). "
        r"Record (week blocks, whole-week placebos, weekend class; B $400$, $200$ placebos): og all hours $0.074\,[-0.020,\,0.180]$, $\Pr=0.92$, $p_{\mathrm{cal}}=0.045$, size $0.000$; wv all hours $0.064\,[-0.034,\,0.156]$, $p_{\mathrm{cal}}=0.120$; hh all hours $0.120\,[-0.064,\,0.334]$, $p_{\mathrm{cal}}=0.000$ against a reference centred at $-0.038$; the weekday declines $\beta_0-\beta_3$ that were $0.09$ under the hour~$\times$~month cell are $0.03$ and $0.04$ and unresolved; pre26 alone holds a posterior-supported pair, og $0.110\,[0.033,\,0.195]$ and wv $0.171\,[0.084,\,0.255]$, with sizes $0.25$ and $0.20$ that fail J10; thirteen of fourteen placebo centres are negative ($-0.004$ to $-0.078$), largest in the single-season windows. "
        r"Comparison: under the hour~$\times$~month cell the same roads gave og $0.172\,[0.075,\,0.302]$ and declines of $0.09$ with $p_{\mathrm{cal}}=0.000$; adding the weekend flag removes six tenths of the og response and the whole of the decline. "
        r"Judgement: the hourly response that the first three estimators reported was in the main the weekday cycle that heavy traffic and receptor PM$_{2.5}$ share, since removing that cycle from the estimand leaves no cell that passes J10 on the full record; what remains is a within-week association of about a thirteenth of a microgram per standard deviation at Ogeecheeton and Woodville, positive at every lag and unresolved, and a pre26 pair whose size forbids a grade; the negative placebo centres show a slow co-variation of opposite sign still shared by the two series, so a holiday flag and a within-month trend term are owed before the reference is trusted (D14: an association under test, not an attribution; the weekly cycle is an exposure fact about the corridor, not a mechanism).\dqed}"
        r"{\repofile{align_joint_v1_week_s7_dow_stdout.txt}; \repofile{met/align_joint_v1_week_s7_dow.csv}; \repofile{met/align_joint_v1_placebo_size_week_s7_dow.csv}; \repofile{patch_align_joint_v04.py}; \repofile{graph_bark86a_stdout.txt}}")
def apply(s):
    if "J10 (a grade is stated only" in s: return None, "already applied"
    i = s.find(HEAD)
    if i < 0: return None, "no Receptor response line to replace"
    j = s.find("\n", i); return s[:i] + LINE + s[j:], "v4 receptor-response line replaced by the v5 line (J7+J8 record: the weekday cycle was most of the response)"
def fixture():
    stub = "\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x\\dqed}{a}\n" + HEAD + " old v4 text\\dqed}{c}\n\\dl{\\textsc{Status.} S3--S6 are rules with literature priors; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and "old v4 text" not in s and s.count("Receptor response") == 1 and s.index("Rule S6.") < s.index("J10 (a grade") < s.index("Status.}"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: v5 replaces the v4 line in place, idempotent; ban list and slash rule hold; no fraction in the line")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_response5"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
