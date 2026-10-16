#!/usr/bin/env python
"""patch_v7100bk.py (2026-10-16, CEAR v1.0.25 -> v7.100bk): fig:neutralslice and its derivation joined; float placement. Line-start anchors
with expected count 1; mismatches skipped and listed. Idempotent. Usage: python patch_v7100bk.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
R = {'cap_anchor': '\\caption{Dose or indicator on the neutral slice.', 'cap_new': "\\caption{Dose or indicator on the neutral slice. (a) Decile means of receptor excess against $\\log_{10}X$ for og (navy), wv (rust) and hh (grey); the open marker is the lowest decile, $X\\le q_{10}$, the hours in which the kernel places almost no counted-road dose because the wind is off the two roads; the dashed line is the fit within the exposed deciles. (b) The two statistics that decide, with 95\\% day-block intervals: $\\Delta$, exposed minus unexposed, and $\\beta$, the slope within exposed hours per decade of $X$. Rule, fixed before the run: $\\mathrm{indicator}\\Leftrightarrow 0\\notin\\mathrm{CI}(\\Delta)\\wedge 0\\in\\mathrm{CI}(\\beta)$; $\\mathrm{dose}\\Leftrightarrow 0\\notin\\mathrm{CI}(\\beta)$. og: $\\Delta=0.59\\,(0.16,\\,1.09)$, $\\beta=0.02\\,(-0.30,\\,0.32)$, indicator; wv: $\\beta=0.51\\,(0.20,\\,0.81)$, dose-shaped; hh: neither on 984 hours (\\repofile{hh_bridge_neutral_sector.py}; \\repofile{hh_fig_neutral_slice.py}). \\judgement{Object---the receptor response to the counted-road dose where every surface-layer input is fixed by observation. Diagnostic---the between-group difference beside the within-group slope. Status---og's response is a bearing, not a volume (\\stmtref{S7}, \\stmtref{S13} in the kernel's variables); wv's has the shape of a dose, but the cone test of \\tabref{tab:coincidetest} finds no upwind excess at wv, so the shape is not yet a road dose; \\stmtref{S4} unchanged.} \\tabback{sec:exact}{7.5\\ The neutral slice: dose, indicator or neither}}", 'dgoal_anchor': "\\dgoal{On the hours where every surface-layer input of the kernel is fixed by observation, decide whether each receptor's response to $X_{s,t}$", 'dgoal_new': '\\dgoal{Derive, line by line, the judgement Fig.~\\ref{fig:neutralslice} states: its Object (the response to $X_{s,t}$ of \\eqnref{eq:xindex} on the hours where every surface-layer input of the kernel is fixed by observation), its Diagnostic (panel~a, decile means on $\\log_{10}X$ with the unexposed tenth drawn apart; panel~b, $\\Delta$ beside $\\beta$), and its Status for each receptor: dose, indicator of road bearing, or neither.}', 'log_anchor': '\\dl{\\textsc{Staircase} ($\\log_{10}X$).', 'log_new': '\\dl{\\textsc{Staircase} ($\\log_{10}X$; Fig.~\\ref{fig:neutralslice}a).', 'note_anchor': '\\dl{\\textsc{Note.} og: $\\Delta=0.59', 'note_new': '\\dl{\\textsc{Note} (Fig.~\\ref{fig:neutralslice}b). og: $\\Delta=0.59', 'st_anchor': '\\dl{\\textsc{Status.} og is an indicator, wv dose-shaped, hh neither.', 'st_new': '\\dl{\\textsc{Status} (the judgement of Fig.~\\ref{fig:neutralslice}, amended at wv). og is an indicator, wv dose-shaped, hh neither.', 'f1o': '\\begin{table*}[t]\\centering\\scriptsize\\caption{Counted traffic against receptor excess', 'f1n': '\\begin{table*}[tp]\\centering\\scriptsize\\caption{Counted traffic against receptor excess', 'f2o': '\\begin{table*}[t]\\centering\\scriptsize\\caption{The dispersion test of the foundation panel', 'f2n': '\\begin{table*}[tp]\\centering\\scriptsize\\caption{The dispersion test of the foundation panel', 'f3o': '\\begin{table*}[tp]\\centering\\scriptsize\\renewcommand{\\arraystretch}{0.94}\\caption{Local computations of 2026-10-11, continued', 'f3n': '\\begin{table*}[p]\\centering\\scriptsize\\renewcommand{\\arraystretch}{0.94}\\caption{Local computations of 2026-10-11, continued', 'CL': "% v7.100bk (2026-10-16, chat v1.0.25): fig:neutralslice caption ends with its \\tabback (the one figure without it), drops version strings, and states the wv status amended by tab:coincidetest; the neutral-slice derivation now derives the figure's judgement (goal, panel a and b references, amended status); tab:coincide and tab:coincidetest [tp], tab:localstatus4 [p] for the float-only text page and the two overfull output vboxes."}
PAIRS = [("cap_anchor", "cap_new", "fig:neutralslice caption + tabback"), ("dgoal_anchor", "dgoal_new", "derivation goal cites the figure"),
         ("log_anchor", "log_new", "log10 staircase cites panel a"), ("note_anchor", "note_new", "note cites panel b"), ("st_anchor", None, "status amended"),
         ("f1o", "f1n", "tab:coincide [tp]"), ("f2o", "f2n", "tab:coincidetest [tp]"), ("f3o", "f3n", "tab:localstatus4 [p]")]
def apply(T):
    if "% v7.100bk" in T: return T, ["already applied -- nothing done"], []
    L = T.split("\n"); log, skip = [], []
    for a, n, tag in PAIRS:
        h = [i for i, x in enumerate(L) if x.startswith(R[a])]
        if len(h) != 1: skip.append("%s (%d hits)" % (tag, len(h))); continue
        i = h[0]
        if n is None: L[i] = R["st_new"] + L[i][len(R["st_anchor"]):]
        elif a in ("cap_anchor", "dgoal_anchor"): L[i] = R[n]
        else: L[i] = R[n] + L[i][len(R[a]):]
        log.append("%s at L%d" % (tag, i + 1))
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bj")]
    if h: L.insert(h[-1] + 1, R["CL"]); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8")
    T2, log, skip = apply(T); print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bj x", R["cap_anchor"] + " old}}", R["dgoal_anchor"] + " old}", R["log_anchor"] + " a}{b}", R["note_anchor"] + " a}{b}",
                    R["st_anchor"] + " The og indicator x}{10, 12}", R["f1o"] + " c}", R["f2o"] + " c}", R["f3o"] + " c}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T)
    assert not skip and T2 == T, skip
    assert "\\tabback{sec:exact}" in T and "Fig.~\\ref{fig:neutralslice}a)" in T and "amended at wv). og is an indicator, wv dose-shaped, hh neither. The og indicator x}{10, 12}" in T and "table*}[p]" in T
    print("selftest ok: %d edits, 0 skipped, idempotent" % len(log))
if __name__ == "__main__": selftest() if len(sys.argv) > 1 and sys.argv[1] == "selftest" else run()
