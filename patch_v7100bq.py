#!/usr/bin/env python
"""patch_v7100bq.py v2 (2026-10-16, CEAR v1.0.27 -> v7.100bq). Writes the repaired aggregation audit (aggaudit_A_stdout_v2, aggaudit_B_stdout_v3,
met/hh_westside_year_flags_v1.csv) into the TeX. v2 fixes the ambiguous Staircase anchor (several panels have a Staircase line; the anchor now
includes the first words of the line correct_evidence_v1 wrote). Line-start anchors only; reports every count; refuses ambiguity; idempotent.
Usage: python patch_v7100bq.py [selftest]"""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
STAIR_PRE = r"\dl{\textsc{Staircase.} Month standardisation shifts a decile mean"
STAIR = r"\dl{\textsc{Staircase.} Repaired audit (v0.1.2, calendar-day blocks, fit on the supplied $\log_{10}X$). Composition: $\chi^2(\text{decile}\times\text{month})=409$ (og), $310$ (hh), $569$ (wv), all $p<10^{-6}$; month standardisation moves a decile mean by up to $0.42$ (og), $0.54$ (hh), $0.36$ (wv)~$\mu$g\,m$^{-3}$, beyond the $0.15$ tolerance at every receptor. Recomputed on the standardised deciles, $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.18$ and $\beta_{\mathrm{wv}}$ from $0.50$ to $0.23$. Blocks: at 3-day blocks $\Delta_{\mathrm{og}}=0.59\,[0.04,1.11]$, $\Delta_{\mathrm{wv}}=0.53\,[0.12,0.90]$, $\Delta_{\mathrm{hh}}=0.81\,[-0.09,1.55]$; $\beta_{\mathrm{wv}}=0.51\,[0.20,0.84]$, $\beta_{\mathrm{og}}=0.02\,[-0.25,0.33]$, $\beta_{\mathrm{hh}}=0.15\,[-0.64,0.87]$. Westside, on the full 1999--2026 daily pull (83 site-years at $\ge50$ days): of the 49 drawn series-years, six fail a hard rule (0091 in 1999, balanced mean $-0.52$, and 2019, two quarters; 1002 T640 in 2017, one quarter, 2023, a method splice 236$\to$636 over 199$+$149 days, and 2026, in progress; 1002 FRM 2026, in progress) and fifteen more fall under 75\,\% of an assumed schedule in at least one quarter.}{\repofile{aggaudit_A_stdout_v2.txt}; \repofile{aggaudit_B_stdout_v3.txt}; \repofile{met/hh_westside_year_flags_v1.csv}}"
STATUS_NS = r"\dl{\textsc{Status} (Fig.~\ref{fig:neutralslice}, redrawn v0.3). Under 3-day blocks the rule gives og \emph{indicator}, wv \emph{dose-shaped}, hh \emph{neither}, unchanged from the 1-day labels; but the standardised deciles shrink $\Delta_{\mathrm{og}}$ by $0.41$ and $\beta_{\mathrm{wv}}$ by $0.28$, so about two thirds of og's step and half of wv's slope were month composition. The labels therefore describe the raw contrast; the standardised contrast awaits its own calendar-block interval (\repofile{hh_aggregation_audit.py} \texttt{--standardised}, next run) before either label is final. Together with \tabref{tab:coincidetest}, wv's slope is a shared daily rhythm, not a road dose.}{\repofile{met/hh_aggaudit_neutral_v1.csv}; \repofile{met/hh_aggaudit_neutral_blocks_v1.csv}\dqed}"
STATUS_FOUND = r"\dl{\textsc{Status.} Refuted at the counted stations under the rule set in advance (METHOD\_NOTES CZ): both port-free cells returned \textsc{none} at 1-, 3- and 5-day blocks and on route lines; og is timing-only. An interval that covers zero does not establish equivalence, so the refutation is of the pre-registered test, not a proof of no transport; $X_{s,t}$ stays a timing covariate and the route proxies stay in the triangulation.}{\tabref{tab:coincidetest}; \repofile{met/hh_traffic_coincidence_verdict_v1.csv}; \repofile{transport_night_stdout_v1.txt}\dqed}"
CAPNOTE = r"\takeaway{SEASONAL AUDIT (v0.3): bold curves and bold whiskers are the month-standardised deciles and the 3-day-block intervals; the faded curve and thin whiskers are what v0.2 drew. Open diamonds are $\Delta$ and $\beta$ on the standardised deciles: og's step shrinks from 0.59 to 0.18, wv's slope from 0.50 to 0.23. Labels follow the 3-day intervals on the raw contrast and are provisional until the standardised intervals run.} "
ROW_NS_OLD = r"Fig.~\ref{fig:neutralslice} & decile means of hourly excess over ty; $\Delta$, $\beta$ & all neutral-slice hours, about two years & day & no & n/a & unchecked &"
ROW_NS_NEW = r"Fig.~\ref{fig:neutralslice} & decile means of hourly excess over ty; $\Delta$, $\beta$ & all neutral-slice hours, about two years & day & yes (3-day) & n/a & fails ($\chi^2$ 310--569) & redrawn v0.3 with standardised deciles; standardised intervals owed (\repofile{hh_aggregation_audit.py})\\"
ROW_WS_OLD = r"Fig.~\ref{fig:westside} & annual mean FRM PM$_{2.5}$ & calendar year, $\ge50$ days & day & n/a & n/a & unchecked &"
ROW_WS_NEW = r"Fig.~\ref{fig:westside} & annual mean FRM PM$_{2.5}$ & calendar year, $\ge50$ days & day & n/a & n/a & checked, 1999--2026 & six series-years fail a hard rule (two quarters or fewer, method splice, year in progress, balanced shift $>0.5$); fifteen fall under 75\,\% of schedule in a quarter (\repofile{met/hh_westside_year_flags_v1.csv})\\"
WS_NOTE = r"\takeaway{QUARTER AUDIT (full daily pull, 1999--2026): hard flags at 0091 1999 (balanced mean $-0.52$) and 2019 (two quarters), 1002 T640 2017 (one quarter), 2023 (method splice 236$\to$636; the plotted 9.51 is the day-weighted mean of 10.12 and 8.69) and 2026 (in progress), and 1002 FRM 2026 (in progress). Every other drawn year has all four quarters, with balanced means within 0.23 of the plain mean; fifteen of them fall under 75\,\% of an assumed 1-in-3 or daily schedule in one quarter.} "
CL = "% v7.100bq (2026-10-16, chat v1.0.27): repaired aggregation audit written in (Staircase restated on A v2 and B v3 outputs; fig:neutralslice redrawn v0.3 with month-standardised deciles and 3-day blocks, caption note; tab:aggaudit rows for neutralslice and westside; fig:westside caption quarter note on the full 1999-2026 daily pull); foundation Status restored to the pre-registered verdict with the equivalence caveat kept."
def _one(L, prefix):
    h = [i for i, x in enumerate(L) if x.startswith(prefix)]
    if len(h) > 1: raise ValueError("ambiguous anchor (%d hits): %s" % (len(h), prefix[:70]))
    return h[0] if h else None
def apply(T):
    if "% v7.100bq" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    for name, pre, new in (("staircase", STAIR_PRE, STAIR), ("neutral-slice status", r"\dl{\textsc{Status} (Fig.~\ref{fig:neutralslice})", STATUS_NS),
                           ("foundation status", r"\dl{\textsc{Status.} A transport-specific association", STATUS_FOUND), ("tab:aggaudit neutralslice row", ROW_NS_OLD, ROW_NS_NEW), ("tab:aggaudit westside row", ROW_WS_OLD, ROW_WS_NEW)):
        i = _one(L, pre)
        if i is None: skip.append(name)
        else: L[i] = new; log.append("%s at L%d" % (name, i + 1))
    for name, lab, note, old in (("fig:neutralslice caption", r"\label{fig:neutralslice}", CAPNOTE, "SEASONAL AUDIT: the unadjusted"), ("fig:westside caption", r"\label{fig:westside}", WS_NOTE, None)):
        hits = [i for i, x in enumerate(L) if lab in x and r"\caption" in x]
        if len(hits) != 1: skip.append("%s (%d)" % (name, len(hits))); continue
        x = L[hits[0]]
        if old and old in x:
            a = x.find(r"\takeaway{SEASONAL AUDIT"); b = x.find("} ", a) + 2; x = x[:a] + note + x[b:]
        elif note.strip() in x: continue
        else:
            p = x.find(r"\tabback{")
            if p < 0: skip.append(name + " (no tabback)"); continue
            x = x[:p] + note + x[p:]
        L[hits[0]] = x; log.append(name)
    h = [i for i, x in enumerate(L) if x.startswith("% v7.100bp")]
    if h: L.insert(h[-1] + 1, CL); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bp x", r"\dl{\textsc{Staircase.} Seven of ten satisfy}{x}", STAIR_PRE + r" by as much}{x}", r"\dl{\textsc{Status} (Fig.~\ref{fig:neutralslice}). old}{x}", r"\dl{\textsc{Status.} A transport-specific association old}{x}",
                    ROW_NS_OLD + r" r\\", ROW_WS_OLD + r" r\\", r"\caption{Dose or indicator on the neutral slice. \takeaway{SEASONAL AUDIT: the unadjusted x.} \tabback{a}{b}}\label{fig:neutralslice}",
                    r"\caption{Westside. \tabback{a}{b}}\label{fig:westside}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T)
    assert not skip and T2 == T and "v0.3" in T and "QUARTER AUDIT" in T and "Seven of ten" in T and "SEASONAL AUDIT: the unadjusted" not in T and len(log) == 8, (skip, log)
    print("selftest ok: %d edits, 0 skipped, idempotent; a second Staircase line left alone" % len(log))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
