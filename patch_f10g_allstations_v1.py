# patch_f10g_allstations_v1.py -- 2026-10-22 CEAR v1.0.34 (turn 3). Two edits to hh_preliminary_analysis.tex, both guarded, CRLF kept, idempotent.
#  (1) D20: the night-reach box cited Tab.~\ref{tab:programme}, a label the TeX does not define (prelim_log_t2_warnings.txt); the grading rule lives in the
#      admissible-statements section, so the pointer becomes \S\ref{sec:admissible} (label verified by patch_siting_fixref_v1, turn 24).
#  (2) the single-station F10g line ("Scale, heavy counts.") in the aggregation box is replaced by the 22-station result of hh_f10g_batch v0.1 (f10g_batch_t2_stdout.txt),
#      with the two zero-variance stations re-graded NO_VARIATION under F10h and the concordance test (F10j) stated as the owed step.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"
OLD_REF = r"graded by the rule of Tab.~\ref{tab:programme}"; NEW_REF = r"graded by the rule of \S\ref{sec:admissible}"
L2 = (r"\dl{\textsc{Scale, heavy counts.} Twenty-two TADA stations, weeks with at least four weekdays, 2024-01 to 2026-10, per-weekday heavy rate (rule F10g): 19 decomposed, between-year share median $0.042$ (range $0.002$ to $0.638$), week-in-month share median $0.447$; "
      r"the year holds more than a quarter of the variance at four stations only (510129 $0.415$, 510138 $0.638$, 511113 $0.375$, 519216 $0.421$), so the week stays the unit of the count series. "
      r"2025 against 2024 under F10b: supported negative at 1790018 ($-31\,[-45,\,-18]$), 290103 ($-92\,[-134,\,-50]$) and 510107 ($-39\,[-51,\,-29]$) vehicles per weekday; supported positive at 510129 ($+237\,[171,\,303]$), 510318 ($+39\,[13,\,74]$) and 510649 ($+34\,[3,\,64]$); unresolved at five; not identified (one full year) at seven. "
      r"Two stations (519816, 519818) returned $0\,[0,\,0]$ with $\Pr=0$: heavy is zero every week, so the grade is NO\_VARIATION under rule F10h, not a negative. "
      r"Rule F10j: a supported sign on heavy is attributed only after the same contrast runs on total and on heavy share; same sign on total with share unresolved reads as volume, same sign on share with total unresolved reads as class-mix, and neither is a cause (D14). The three-series run is the owed step.\dqed}"
      r"{\repofile{f10g_batch_t2_stdout.txt}; \repofile{met/f10g_heavy_all_stations_v1.csv}; \repofile{patch_scale_v031.py}}")
def apply(s):
    out = []
    if OLD_REF in s: s = s.replace(OLD_REF, NEW_REF); out.append("tab:programme pointer -> sec:admissible")
    elif NEW_REF in s: out.append("pointer already sec:admissible")
    else: out.append("night-reach pointer not found (box not applied?)")
    k = s.find("Aggregation admissibility under the screens")
    if k < 0: return s, "; ".join(out + ["aggregation box not found; F10g line untouched"])
    e = s.find(r"\end{derivation}", k); ab = s[k:e]
    if "Twenty-two TADA stations" in ab: return s, "; ".join(out + ["all-stations line already present"])
    m = None
    for cand in re.finditer(r"\\dl\{\\textsc\{Scale, heavy counts\.\}.*?\\dqed\}\{[^}]*(?:\{[^}]*\}[^}]*)*\}", ab, flags=re.S): m = cand
    if not m: return s, "; ".join(out + ["single-station F10g line not found; nothing replaced"])
    s = s[:k] + ab[:m.start()] + L2 + ab[m.end():] + s[e:]; out.append("single-station F10g line replaced by the 22-station line")
    return s, "; ".join(out)
def fixture():
    stub = ("\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x " + OLD_REF + ".\\dqed}{a}\n\\end{derivation}\n"
            "\\begin{derivation}{Aggregation admissibility under the screens of \\S\\ref{sec:st}}\n\\dl{\\textsc{Staircase 4.} 0.579\\dqed}{b}\n"
            "\\dl{\\textsc{Scale, heavy counts.} Station 290189 old text $-2.16$.\\dqed}{\\repofile{x.txt}; \\repofile{met/y.csv}}\n\\dl{\\textsc{Status.} z\\dqed}{d}\n\\end{derivation}\n")
    s, m = apply(stub); assert NEW_REF in s and OLD_REF not in s and "Twenty-two TADA" in s and "Station 290189 old text" not in s and s.index("0.579") < s.index("Twenty-two") < s.index("Status.} z"), m
    s2, m2 = apply(s); assert s2 == s and "already" in m2, m2
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in L2, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", L2), "slash outside paths"
    print("fixture passed: pointer fixed, single-station line replaced in place, idempotent, ban list and slash rule hold")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    shutil.copy(P, P + ".bak_f10g_all"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
