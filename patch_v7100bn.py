#!/usr/bin/env python
"""patch_v7100bn.py (2026-10-16, CEAR v1.0.25 -> v7.100bn): tab:honestdid fits its column. Idempotent."""
import sys, hashlib
TEX = "hh_preliminary_analysis.tex"
R = {'OLD1': '\\stripes\\setlength\\tabcolsep{3pt}\\begin{tabular}{@{}lrrrrr@{}}\\toprule \\headrow design & $\\hat\\delta\\pm\\mathrm{se}$ & $\\bar M=0$ & $\\bar M=0.25$ & $\\bar M=0.5$ & $\\bar M^\\ast$\\\\\\midrule', 'OLD2': '$\\gamma^{\\mathrm{cm}}$, $\\xi=a_{\\mathsf{ty}}$ & $-0.66\\pm0.27$ & $[-1.19,\\,-0.13]$ & $[-1.32,\\,0.00]$ & $[-1.46,\\,0.14]$ & $0.24$\\\\', 'OLD3': '$\\gamma^{\\mathrm{ym}}$, $\\xi=a_{\\mathsf{ty}}$ & $-0.36\\pm0.27$ & $[-0.89,\\,0.17]$ & $[-1.02,\\,0.30]$ & $[-1.16,\\,0.44]$ & $0$\\\\\\bottomrule\\end{tabular}\\end{table}', 'NEW': '\\stripes\\setlength\\tabcolsep{4pt}\\begin{tabular}{@{}lcc@{}}\\toprule \\headrow & $\\gamma^{\\mathrm{cm}}$ & $\\gamma^{\\mathrm{ym}}$\\\\\\midrule\n$\\hat\\delta\\pm\\mathrm{se}$ & $-0.66\\pm0.27$ & $-0.36\\pm0.27$\\\\\n$\\bar M=0$ & $[-1.19,\\,-0.13]$ & $[-0.89,\\,0.17]$\\\\\n$\\bar M=0.25$ & $[-1.32,\\,0.00]$ & $[-1.02,\\,0.30]$\\\\\n$\\bar M=0.5$ & $[-1.46,\\,0.14]$ & $[-1.16,\\,0.44]$\\\\\n$\\bar M^\\ast$ & $0.24$ & $0$\\\\\\bottomrule\\end{tabular}\\end{table}', 'CAPO': 'interval $\\hat\\delta\\pm(\\bar M m+1.96\\,\\mathrm{se})$.', 'CAPN': 'interval $\\hat\\delta\\pm(\\bar M m+1.96\\,\\mathrm{se})$; both designs use $\\xi=a_{\\mathsf{ty}}$, one column each.', 'CL': '% v7.100bn (2026-10-16, chat v1.0.25): tab:honestdid transposed to three columns (designs as columns, bounds as rows), the six-column form ran past the column margin.'}
def apply(T):
    if "% v7.100bn" in T: return T, ["already applied -- nothing done"], []
    log, skip = [], []
    old = R["OLD1"] + "\n" + R["OLD2"] + "\n" + R["OLD3"]
    if T.count(old) == 1: T = T.replace(old, R["NEW"]); log.append("tab:honestdid transposed")
    else: skip.append("tab:honestdid body (%d)" % T.count(old))
    if T.count(R["CAPO"]) == 1: T = T.replace(R["CAPO"], R["CAPN"]); log.append("caption names the shared regional term")
    else: skip.append("caption (%d)" % T.count(R["CAPO"]))
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100bm")]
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
    fx = "\n".join(["% v7.100bm x", "cap " + R["CAPO"], R["OLD1"], R["OLD2"], R["OLD3"]])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and "{@{}lcc@{}}" in T; print("selftest ok: %d edits" % len(log))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
