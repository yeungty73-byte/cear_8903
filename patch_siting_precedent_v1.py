# patch_siting_precedent_v1.py -- 2026-10-22 CEAR v1.0.34 (turn 1). Two derivation-box lines, both guarded, CRLF preserved, refuses a second run.
#  (1) siting-on box ("Siting on, not siting of: the redlining--route test"): a Precedent line (Mohai & Saha 2015, rules M1, M2) after the Status line.
#  (2) aggregation box ("Aggregation admissibility under the screens"): a heavy-count scale line (F10g, station 290189) after the F10 scale line (the \dl whose text holds 0.579).
# Run hh_tex_hygiene.py and recompile afterwards (D20). --fixture runs the patch on a stub with the same anchors and asserts.
import re, sys, shutil
P = "hh_preliminary_analysis.tex"
L1 = (r"\dl{\textsc{Precedent.} Mohai and Saha (2015), national longitudinal TSDF record 1966--1995: under unit--hazard coincidence neither disparate siting nor post-siting demographic change is detected; "
      r"under distance-based units (50 per cent areal containment) disparate siting is supported in every cohort, racial composition remains a predictor with mean property values held fixed, and the demographic shift precedes the siting by one to two decades. "
      r"Rule M1: the siting-on contrast of this box is distance-based by construction (300~m band), so an unresolved result here is not the unit--hazard null. "
      r"Rule M2: the pre-1937 and 1937--1960 composition of the four communities is the pre-siting series the design still lacks; no `which came first' statement is admissible until it is in hand.\dqed}"
      r"{\repofile{graph_moh86a_stdout.txt}; \repofile{radius_moh86a_stdout.txt}; \repofile{text_lit/graph/mohai2015_whichcamefirst_excerpt__moh86a_radius_v1.md}}")
L2 = (r"\dl{\textsc{Scale, heavy counts.} Station 290189 (heavy share 0.21, the highest among the stations retrieved natively this turn), weeks with at least four weekdays, 2024-01 to 2026-10, per-weekday rate, identity scale (skew $-2.16$: holiday weeks form the lower tail): "
      r"shares year $0.002$, month-in-year $0.236$, week-in-month $0.762$; 2025 against 2024, $49\,[-248,\,338]$ heavy vehicles per weekday, $\Pr=0.62$, unresolved. "
      r"Rule F10g: the week is the unit of the count series, so a year-scale count statement waits on the remaining seventeen stations under the same rule, and pooling across stations follows the station-specific season of \S\ref{sec:st}.\dqed}"
      r"{\repofile{scale_decomp_heavy_290189_week_stdout.txt}; \repofile{met/scale_decomp_heavy_290189_week.csv}; \repofile{met/year_effect_heavy_290189_week.csv}}")
def apply(s):
    out = []
    i = s.find("Siting on, not siting of: the redlining--route test")
    if i < 0: return None, "siting-on box not found"
    j = s.find(r"\end{derivation}", i); blk = s[i:j]
    if "Mohai and Saha (2015)" in blk: return None, "Precedent line already present; nothing to do"
    m = re.search(r"\\dl\{\\textsc\{Status\.\}.*?\\dqed\}\{[^}]*(?:\{[^}]*\}[^}]*)*\}", blk, flags=re.S)
    if not m: return None, "Status line not found"
    blk2 = blk[:m.end()] + "\n" + L1 + blk[m.end():]; s = s[:i] + blk2 + s[j:]; out.append("Precedent line added after Status")
    k = s.find("Aggregation admissibility under the screens")
    if k < 0: return s, "; ".join(out + ["aggregation box not found: F10g line skipped"])
    e = s.find(r"\end{derivation}", k); ab = s[k:e]
    if "Scale, heavy counts" in ab: return s, "; ".join(out + ["F10g line already present"])
    mm = None
    for cand in re.finditer(r"\\dl\{.*?\\dqed\}\{[^}]*(?:\{[^}]*\}[^}]*)*\}", ab, flags=re.S):
        if "0.579" in cand.group(0): mm = cand
    if not mm: return s, "; ".join(out + ["F10 scale line (0.579) not found in the aggregation box: F10g line skipped, send me the box lines"])
    ab2 = ab[:mm.end()] + "\n" + L2 + ab[mm.end():]; s = s[:k] + ab2 + s[e:]; out.append("F10g heavy-count line added after the F10 scale line")
    return s, "; ".join(out)
def fixture():
    stub = ("\\begin{derivation}{Siting on, not siting of: the redlining--route test}\n\\dl{\\textsc{Oath 1.} x\\dqed}{a}\n"
            "\\dl{\\textsc{Status.} Two grains, \\repofile{x.txt}.\\dqed}{\\repofile{holc_routes_t2_osm_stdout.txt}; \\repofile{b.txt}}\n\\end{derivation}\n"
            "\\begin{derivation}{Aggregation admissibility under the screens of \\S\\ref{sec:st}}\n\\dl{\\textsc{Oath 1.} y\\dqed}{c}\n"
            "\\dl{\\textsc{Staircase 4.} shares year 0.035, month 0.122, week 0.264, day 0.579\\dqed}{\\repofile{scale_decomp_pm25_1002_west_v02_stdout.txt}}\n\\dl{\\textsc{Status.} z\\dqed}{d}\n\\end{derivation}\n")
    s, msg = apply(stub); assert s and "Precedent" in s and "Scale, heavy counts" in s, msg
    a = s.find("Status.} Two grains"); b = s.find("Precedent."); c = s.find("0.579"); d = s.find("Scale, heavy counts"); e = s.find("Status.} z")
    assert a < b and c < d < e, (a, b, c, d, e)
    s2, msg2 = apply(s); assert s2 is None and "already" in msg2, msg2
    for tok in (" register", " close", " ledger", " carry", " say", " matter", " name", " read"):
        assert tok not in L1 + L2, tok
    assert "/" not in (L1 + L2).replace("\\S\\ref", "").replace("text_lit/graph/", "").replace("met/", ""), "slash outside paths"
    print("fixture passed: both lines placed after their anchors, idempotent, banned tokens and slashes absent"); return 0
if __name__ == "__main__":
    if "--fixture" in sys.argv: sys.exit(fixture())
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s0 = raw.replace("\r\n", "\n")
    s, msg = apply(s0)
    if s is None: sys.exit(msg)
    shutil.copy(P, P + ".bak_precedent"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(msg)
