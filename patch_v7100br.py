#!/usr/bin/env python
"""patch_v7100br.py (2026-10-16, CEAR v1.0.27 -> v7.100br). Writes the standardised-interval run (aggaudit_A_std_stdout_v1.txt) into the TeX under the
rule pre-registered in METHOD_NOTES DJ s.2, and corrects one sentence of v7.100bq that stated the wrong slope. Line-start anchors; idempotent.
Usage: python patch_v7100br.py [selftest]"""
import sys, hashlib, re
TEX = "hh_preliminary_analysis.tex"
STATUS_PRE = r"\dl{\textsc{Status} (Fig.~\ref{fig:neutralslice}, redrawn v0.3)"
STATUS = (r"\dl{\textsc{Status} (Fig.~\ref{fig:neutralslice}, v0.4; rule of METHOD\_NOTES DJ~\S2, fixed before the run). Let $\Delta^{\ast}$, $\beta^{\ast}$ be the month-standardised contrasts with 3-day calendar-block intervals. "
          r"og: $\Delta^{\ast}=0.14\,[-0.43,0.59]\ni 0$ (raw $0.59\,[0.04,1.11]$), $\beta^{\ast}=0.02\,[-0.24,0.33]\ni 0$ $\Rightarrow$ \emph{neither}; the indicator label of v0.2--v0.3 is withdrawn, and the counted-road layer at og rests on the port-bearing geometry alone. "
          r"wv: $\beta^{\ast}=0.51\,[0.20,0.82]\not\ni 0$ (raw $0.51\,[0.20,0.84]$), $\Delta^{\ast}=0.34\,[-0.30,0.78]\ni 0$ $\Rightarrow$ \emph{dose-shaped} on the standardised contrast as on the raw one; with \tabref{tab:coincidetest} (no upwind excess) the slope is a shared daily rhythm, not a road dose. "
          r"hh: both intervals cover zero $\Rightarrow$ \emph{neither} (984~h). Block length 1, 3, 5 days changes no verdict.}{\repofile{aggaudit_A_std_stdout_v1.txt}; \repofile{met/hh_aggaudit_neutral_std_blocks_v1.csv}\dqed}")
CAP_RE = re.compile(r"\\takeaway\{SEASONAL AUDIT \(v0\.3\):.*?\} ")
CAP = (r"\takeaway{SEASONAL AUDIT (v0.4): bold whiskers are the month-standardised contrasts with 3-day calendar-block intervals; the thin whiskers above them are the raw-contrast intervals of v0.3, "
       r"and the faded curve in (a) is the raw decile curve of v0.2. Standardisation removes og's step ($0.59\to0.14$, interval now covering zero) and leaves wv's slope where it was ($0.51$); "
       r"the labels are final under the rule fixed in advance: og neither, wv dose-shaped, hh neither.} ")
STAIR_OLD = r"Recomputed on the standardised deciles, $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.18$ and $\beta_{\mathrm{wv}}$ from $0.50$ to $0.23$."
STAIR_NEW = r"On the standardised hourly contrast with 3-day blocks, $\Delta_{\mathrm{og}}$ falls from $0.59$ to $0.14\,[-0.43,0.59]$ while $\beta_{\mathrm{wv}}$ stays at $0.51\,[0.20,0.82]$ (the $0.23$ quoted from a fit through nine standardised decile means in v7.100bq was the wrong estimand and is superseded)."
CL = "% v7.100br (2026-10-16, chat v1.0.27): standardised-interval run written in; og indicator withdrawn (neither), wv dose-shaped stands, hh neither; fig:neutralslice v0.4 caption; Staircase slope sentence corrected (0.23 was a decile-mean fit, not the hourly WLS)."
def apply(T):
    if "% v7.100br" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []
    h = [i for i, x in enumerate(L) if x.startswith(STATUS_PRE)]
    if len(h) == 1: L[h[0]] = STATUS; log.append("neutral-slice status at L%d" % (h[0] + 1))
    else: skip.append("status (%d)" % len(h))
    T2 = "\n".join(L); T3, k = CAP_RE.subn(lambda m: CAP, T2)
    if k == 1: log.append("caption note v0.4"); T2 = T3
    else: skip.append("caption (%d)" % k)
    if STAIR_OLD in T2: T2 = T2.replace(STAIR_OLD, STAIR_NEW, 1); log.append("staircase slope sentence")
    else: skip.append("staircase sentence")
    L = T2.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100bq")]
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
    fx = "\n".join(["% v7.100bq x", STATUS_PRE + " old}{x}", r"\caption{Dose. \takeaway{SEASONAL AUDIT (v0.3): old text.} \tabback{a}{b}}", r"\dl{\textsc{Staircase.} A. " + STAIR_OLD + " B.}{x}"])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and len(log) == 4 and "v0.4" in T and "superseded" in T, (skip, log)
    print("selftest ok: 4 edits, 0 skipped, idempotent")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
