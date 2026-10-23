# patch_night_reach_response_v1.py -- 2026-10-23 CEAR v1.0.34 (turn 6). Adds the counts-to-receptor foundation line to the night-reach box, before its Status line.
# Source: met/hh_diurnal_align_v1.csv pooled by hh_align_pool.py v0.1 (align_pool_v1_stdout.txt). Guard: night-reach box present, Status line present, refuses a second run; CRLF kept.
import sys, shutil
P = "hh_preliminary_analysis.tex"; ANCHOR = r"\dl{\textsc{Status.} S3--S6 are rules with literature priors"
LINE = (r"\dl{\textsc{Receptor response (foundation).} Object: $\beta$, $\mu$g\,m$^{-3}$ of receptor PM$_{2.5}$ per standard deviation of the hourly heavy count at one TADA road, by receptor, window and lag (\repofile{met/hh_diurnal_align_v1.csv}). "
        r"Premise: a nearby line source gives a response that peaks at lag~0 and decays with lag; a flat profile does not. Rule A2: the three roads are pooled per receptor, window and lag by a normal--normal hierarchy with a half-normal prior on $\tau$, graded by \hyperref[dr:grade]{the grading rule}; the roads share their hours, so the pooled interval is no wider than a single road's and counts as one road's evidence, not three. "
        r"Record (all hours, lag~0): og $0.176\,[0.074,\,0.278]$ supported positive, wv $0.133\,[0.009,\,0.257]$ supported positive, hh $0.001\,[-0.161,\,0.162]$ unresolved; weekdays: og $0.135\,[0.022,\,0.250]$ and wv $0.108\,[0.008,\,0.208]$ supported positive, hh unresolved; lag~3 against lag~0 on weekdays, $\Pr(\text{decline})$ og $0.98$, wv $0.99$, hh $0.49$. "
        r"Judgement: at the two receptors nearest the corridor the heavy count moves the hour's PM$_{2.5}$ by about a tenth to a fifth of a microgram per standard deviation and the response fades within three hours, the dispersion signature of Zhu 2002 and Karner 2010; Hudson Hill shows no response at any lag, consistent with its distance and with the night-reach rules S3--S6 that the hourly test still owes; the seasonal windows alone (ctrl25, pre26, post26) are unresolved at every receptor, so the foundation stands on the full record, not on a season (D14: a response, not an attribution).\dqed}"
        r"{\repofile{align_pool_v1_stdout.txt}; \repofile{met/align_pool_v1.csv}; \repofile{met/align_pool_v1_lagprofile.csv}; \repofile{graph_zhu86a_stdout.txt}}")
def apply(s):
    if "Receptor response (foundation)" in s: return None, "already applied"
    i = s.find(ANCHOR)
    if i < 0: return None, "night-reach Status anchor not found"
    return s[:i] + LINE + "\n" + s[i:], "receptor-response line inserted before the night-reach Status line"
def fixture():
    import re
    stub = "\\begin{derivation}{Night reach}\n\\dl{\\textsc{Rule S6.} x\\dqed}{a}\n" + ANCHOR + "; no run.\\dqed}{b}\n\\end{derivation}\n"
    s, m = apply(stub); assert s and s.index("Rule S6.") < s.index("Receptor response") < s.index("Status.} S3--S6"), m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    for tok in (" register", " close", " ledger", " carry ", " say", " matter", " name", " read "): assert tok not in LINE, tok
    assert "/" not in re.sub(r"\\repofile\{[^}]*\}", "", LINE), "slash outside paths"
    print("fixture passed: line placed between S6 and Status, idempotent, ban list and slash rule hold")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    raw = open(P, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s, m = apply(raw.replace("\r\n", "\n"))
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_response"); open(P, "wb").write(s.replace("\n", eol).encode("utf-8")); print(m)
