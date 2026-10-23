# patch_f10g_allstations_v2.py -- 2026-10-23 CEAR v1.0.34 (turn 4). v1's regex assumed the siting-box line form \dl{...\dqed}{refs}; the aggregation box's lines end
# as \dl{...}{\dqed} (femrecon_lines_t3.txt l.1967 shows the form), so v1 found no F10g line ("nothing replaced"). v2 works on physical lines inside the box:
#  (1) the 22-station F10g line and the F10k class-boundary line are inserted after the physical line of the aggregation box that holds "0.579" (the F10 scale line);
#      if no such line exists they go immediately before the box's \end{derivation}. Both lines use the box's own form, \dl{...}{\dqed}.
#  (2) D20: the fig_femrecon page overfull (3.0 pt) -- the figure is placed by \figfile{fig_femrecon} (l.1975), so \vspace*{-4pt} goes before that call.
# Guards: refuses a second run of each part; CRLF kept. --fixture tests both line forms and both insertion paths.
import sys, shutil, re
P = "hh_preliminary_analysis.tex"
L_ALL = (r"\dl{\textsc{Scale, heavy counts.} Twenty-two TADA stations, weeks with at least four weekdays, 2024-01 to 2026-10, per-weekday heavy rate (F8--F13; rule F10g): 19 decomposed, between-year share median $0.042$ (range $0.002$ to $0.638$), week-in-month share median $0.447$; the year holds more than a quarter of the variance at four stations only (510129, 510138, 511113, 519216), so the week stays the unit of the count series. "
         r"2025 against 2024 under F10b, three series per station (rule F10j; \repofile{met/f10g_heavy_all_stations_v2.csv}): heavy supported negative at 1790018, 290103 and 510107 and supported positive at 510129, 510318 and 510649; the triple reads class-mix at 1790018 (total rises while heavy falls), 290103, 510129 and 510649, volume at 510318, volume with class-mix at 510107; five unresolved, seven not identified (one full year), four no-variation (heavy zero every week; rule F10h, not a negative).}{\dqed}")
L_K = (r"\dl{\textsc{Class boundary (rule F10k).} Premise: a change in the heavy series is a classifier event rather than a volume event when the moved mass sits between adjacent FHWA classes with trucks per weekday near unchanged, and when the quarter's jump flags cluster across stations. "
       r"Record (\repofile{met/tada_class_share_v1.csv}; \repofile{met/tada_class_ratio_2025_vs_2024_v1.csv}): at 029-0103 the F5 count halves ($0.52$) while F8 rises ($1.18$) and F9 falls ($0.83$), trucks $0.84$, heavy $0.94$, so the supported negative on heavy is an F9 to F8 and F5 to F3 reshuffle at one station, not a corridor-wide decline; at 179-0018 F9 alone falls ($0.84$) with light classes flat. "
       r"At 2026Q1 eight of eighteen stations flag a class jump (median per quarter four): F5 to F4 at 029-0178 ($-330$, $+23$ per weekday) and 051-0649 ($-141$, $+108$), F8 to F6 at 051-0138 ($-81$) and 051-9216 ($-80$), the latter two crossing the heavy boundary. "
       r"Rule: every pre26 against post26 heavy contrast is rerun with heavy defined as F9--F13 beside F8--F13, and a station whose 2026Q1 move crosses the heavy boundary is flagged in the contrast's table; no count verdict in 2026 stands on F8 alone.}{\dqed}")
MARK = "\\vspace*{-4pt}% D20 femrecon page overfull 3.0 pt"
def apply(s):
    out = []; lines = s.split("\n")
    k = next((i for i, l in enumerate(lines) if "Aggregation admissibility under the screens" in l), None)
    if k is None: out.append("aggregation box not found; lines not inserted")
    else:
        e = next(i for i in range(k, len(lines)) if "\\end{derivation}" in lines[i]); box = lines[k:e]
        if any("Twenty-two TADA stations" in l for l in box): out.append("22-station and F10k lines already present")
        else:
            at = next((i for i in range(k, e) if "0.579" in lines[i]), None); ins = at + 1 if at is not None else e
            lines[ins:ins] = [L_ALL, L_K]; out.append(f"22-station and F10k lines inserted {'after the 0.579 scale line' if at is not None else 'before the box end'}")
    s = "\n".join(lines)
    hits = [m for m in re.finditer(r"^([ \t]*)(\\begin\{figure\*?\}\[[^\]]*\]\\centering)?\\figfile\{fig_femrecon\}", s, flags=re.M)]
    if MARK in s: out.append("femrecon vspace already applied")
    elif len(hits) == 1:
        m = hits[0]; j = s.rfind("\\figfile{fig_femrecon}", 0, m.end()); s = s[:j] + MARK + s[j:]; out.append("vspace*{-4pt} inserted before \\figfile{fig_femrecon}")
    else: out.append(f"expected one \\figfile{{fig_femrecon}} at a line start, found {len(hits)}; vspace not inserted")
    return s, "; ".join(out)
def fixture():
    stub1 = "x\n\\begin{derivation}{Aggregation admissibility under the screens of \\S\\ref{sec:st}}\n\\dl{\\textsc{Oath 1.} y}{\\dqed}\n\\dl{\\textsc{Staircase 4.} shares year 0.035, month 0.122, week 0.264, day 0.579}{\\dqed}\n\\dl{\\textsc{Status.} z}{\\dqed}\n\\end{derivation}\n\\begin{figure*}[tp]\\centering\\figfile{fig_femrecon}\n\\caption{c}\\label{fig:femrecon}\\end{figure*}\n"
    s, m = apply(stub1); L = s.split("\n"); i579 = next(i for i, l in enumerate(L) if "0.579" in l)
    assert L[i579 + 1].startswith("\\dl{\\textsc{Scale, heavy counts.}") and L[i579 + 2].startswith("\\dl{\\textsc{Class boundary") and L[i579 + 3].startswith("\\dl{\\textsc{Status.}"), m
    assert MARK + "\\figfile{fig_femrecon}" in s and s.count("\\figfile{fig_femrecon}") == 1, m
    s2, m2 = apply(s); assert s2 == s and "already" in m2, m2
    stub2 = "\\begin{derivation}{Aggregation admissibility under the screens of \\S\\ref{sec:st}}\n\\dl{\\textsc{Oath 1.} y\\dqed}{a}\n\\end{derivation}\n"
    s3, m3 = apply(stub2); L3 = s3.split("\n"); assert L3[-2] == "\\end{derivation}" and L3[-3].startswith("\\dl{\\textsc{Class boundary") and "before the box end" in m3 and "found 0" in m3, m3
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in L_ALL + L_K, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", L_ALL + L_K), "slash outside paths"
    print("fixture passed: insertion after the 0.579 line and before the box end both work, femrecon vspace placed once, idempotent, ban list and slash rule hold")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    shutil.copy(P, P + ".bak_f10g_all_v2"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
