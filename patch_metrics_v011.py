#!/usr/bin/env python
"""patch_metrics_v011.py (2026-10-18, CEAR v1.0.30): hh_aggaudit_metrics v0.1 -> v0.1.1. Two rules fixed in METHOD_NOTES ES before this run:
M5b -- share_ge_mdl above 3 x the site median for >= 3 consecutive months flags BASELINE-SHIFT-M5b (the 1002 run of 2024-10 to 2025-02
that M5 missed); M7 -- the common-factor PCA uses only stations with >= 24 admissible months, so the TL run's 'months 1, TOO-THIN' (18
stations sharing one complete month) becomes a statement over the long-record stations. Idempotent. Usage: python patch_metrics_v011.py [selftest]"""
import sys
F = "hh_aggaudit_metrics.py"
OLD5 = '''            if run >= 3: out.append(dict(site=s, ym=g.ym.iloc[k], p50=g.p50.iloc[k], p99_over_p50=ratio.iloc[k], share_ge_mdl=g.share_ge_mdl.iloc[k], flag="BASELINE-SHIFT"))
    return pd.DataFrame(out)'''
NEW5 = '''            if run >= 3: out.append(dict(site=s, ym=g.ym.iloc[k], p50=g.p50.iloc[k], p99_over_p50=ratio.iloc[k], share_ge_mdl=g.share_ge_mdl.iloc[k], flag="BASELINE-SHIFT"))
        med = g.share_ge_mdl.median(); hit2 = (g.share_ge_mdl > 3 * med).values; run = 0
        for k, h in enumerate(hit2):
            run = run + 1 if h else 0
            if run >= 3: out.append(dict(site=s, ym=g.ym.iloc[k], p50=g.p50.iloc[k], p99_over_p50=ratio.iloc[k], share_ge_mdl=g.share_ge_mdl.iloc[k], flag="BASELINE-SHIFT-M5b"))
    return pd.DataFrame(out)'''
OLD7 = '    P = D[D.weekdays >= 15].pivot(index="ym", columns="site", values="heavy_per_weekday").dropna()'
NEW7 = '''    F = D[D.weekdays >= 15]; keep = F.groupby("site").size(); F = F[F.site.isin(keep[keep >= 24].index)]
    P = F.pivot(index="ym", columns="site", values="heavy_per_weekday").dropna()'''
def apply(s):
    if "v0.1.1" in s[:300]: return s, ["already applied"]
    log = []
    for o, n, t in ((OLD5, NEW5, "M5b"), (OLD7, NEW7, "M7 >= 24 months")):
        if o in s: s = s.replace(o, n, 1); log.append(t)
        else: log.append("SKIP " + t)
    return s.replace("hh_aggaudit_metrics.py v0.1 (2026-10-18", "hh_aggaudit_metrics.py v0.1.1 (M5b; M7 over stations with >= 24 months; 2026-10-18", 1), log
def selftest():
    fx = "r\"\"\"hh_aggaudit_metrics.py v0.1 (2026-10-18 x\"\"\"\n" + OLD5 + "\n" + OLD7 + "\n"
    s, log = apply(fx); assert log == ["M5b", "M7 >= 24 months"], log; s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]
    assert "BASELINE-SHIFT-M5b" in s and "keep >= 24" in s; print("selftest ok: both anchors replaced, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); print(log)
