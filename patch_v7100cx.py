#!/usr/bin/env python
"""patch_v7100cx.py (2026-10-18, CEAR v1.0.30 -> v7.100cx): caption pass 2 -- tab:modelchecks (story-audit score 1, Object/Rule/Status absent)
rebuilt as Object -> Rule -> Judgement -> Status -> back-link; the takeaway wrapper retired. Idempotent; CRLF kept."""
import sys, hashlib, re
TEX = "hh_preliminary_analysis.tex"
OLD_C = r"""\textbf{\modref{M1}--\modref{M3}.} Model checks on the fitted laws (\repofile{hh_model_checks_v1.csv}). Columns: excess kurtosis of the Gaussian innovations, Jarque--Bera $p$, Ljung--Box(7) $p$, best Kolmogorov--Smirnov $p$ over $t_{3,4,6}$, and the leave-one-site-out PIT of the hierarchy. \takeaway{The state form is white everywhere; normality of daily innovations fails in three cells and the $t$ layer covers them; the $t$ law over-corrects in two loo cells where both laws agree anyway; the hierarchy is calibrated but diffuse.} \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}"""
NEW_C = r"""\textsc{Object.} \modref{M1}--\modref{M3}, checks on the fitted laws (\repofile{hh_model_checks_v1.csv}): excess kurtosis of the Gaussian innovations, Jarque--Bera $p$, Ljung--Box(7) $p$, the best Kolmogorov--Smirnov $p$ over $t_{3,4,6}$, and the leave-one-site-out PIT of the hierarchy. \textsc{Rule.} A cell passes a check when its $p$ exceeds $0.05$; whiteness is required of every cell, normality may fail where the $t$ law passes, and a PIT inside $[0.1,\,0.9]$ marks a calibrated hierarchy. \textsc{Judgement.} Ljung--Box passes in all nine cells $\Rightarrow$ the state form is white; Jarque--Bera fails in three (wv none, wv loo, hh loo) and the $t$ law passes two of them $\Rightarrow$ the $t$ layer covers two of three; in the two loo cells the $t$ law fails Kolmogorov--Smirnov (og $0.05$, wv $0.007$) while both laws return the same sign of $\delta_s$ $\Rightarrow$ the choice of law does not move the verdict there; PIT $0.20$--$0.84$ $\Rightarrow$ calibrated but diffuse. \textsc{Status.} The Gaussian law is retained where it passes and the $t$ law where the Gaussian fails; wv loo passes neither on Kolmogorov--Smirnov and its row is reported, not interpreted (\tabref{tab:model}). \tabback{sec:model}{7\ Site Model, Regional Factor, Pooling}"""
E = [(OLD_C, NEW_C)]
CL = "% v7.100cx (2026-10-18, chat v1.0.30): caption pass 2 -- tab:modelchecks rebuilt in the Object/Rule/Judgement/Status form."
BAN = re.compile(r"\b(register|close|ledger|carr(y|ies|ied)|matter|matters|name|names|read|reads|now|explicitly|say|says|anyway)\b", re.I)
def apply(T):
    if "% v7.100cx" in T: return T, ["already applied"]
    log = []
    for o, n in E:
        c = T.count(o); T = T.replace(o, n); log.append(("E %d x: " % c if c else "SKIP (anchor absent): ") + o[:40])
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
    if h: L.insert(h[-1] + 1, CL); log.append("changelog")
    return "\n".join(L), log
def selftest():
    for _, n in E:
        body = re.sub(r"\\tabback\{[^}]*\}\{[^}]*\}", " ", n); body = re.sub(r"\\[a-zA-Z]+", " ", body)
        hits = sorted({m.group(0).lower() for m in BAN.finditer(body)}); assert not hits, hits
        assert n.count("{") == n.count("}"); assert all(k in n for k in ("Object", "Rule", "Judgement", "Status"))
    fx = "% v7.100cw x\n\\caption{" + OLD_C + "}\n"; T, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    T2, _ = apply(T); assert T2 == T; print("selftest ok: tab:modelchecks rebuilt, tags present, banned tokens absent, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log = apply(T)
    print("before", hashlib.sha256(T.encode()).hexdigest()[:12]); [print("  " + x) for x in log]; print("after", hashlib.sha256(T2.encode()).hexdigest()[:12])
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
