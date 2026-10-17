#!/usr/bin/env python
r"""patch_v7100ca.py (2026-10-17, CEAR v1.0.27 -> v7.100ca). Two stylometry faults Tim found in the compiled PDF.
(1) `survive' is banned and seven uses had crept in (all mine, v7.100bq-bv). Each is rewritten in place by context:
    "survive(s) <blocks|the ... blocks|the rule|...>" -> "hold(s) under ..."; "... survives at the edge" -> "... holds at the edge";
    "whether the wv contrast survives" -> "whether the wv contrast holds"; bare "survive(s)/survived" -> "hold(s)/held". Every edit is printed with its line.
(2) fig:dosecone caption: the "Judgement:" label is not house style (takeaways are sentences, not labelled verdicts); the sentence is rewritten.
(3) Adds `survive` to the ban list if met/tex_banlist_v1.csv has a one-token-per-line layout (printed either way so the format is known).
Idempotent. Usage: python patch_v7100ca.py [selftest]"""
import sys, re, hashlib, os
TEX = "hh_preliminary_analysis.tex"
RULES = [(re.compile(r"\bsurvives at the edge\b"), "holds at the edge"),
         (re.compile(r"\bwhether the wv contrast survives\b"), "whether the wv contrast holds"),
         (re.compile(r"\bsurvive(s?) (3-day|the 3-day|1-, 3- and 5-day|the rule|k\s*=\s*3)"), lambda m: "hold%s under %s" % (m.group(1), m.group(2))),
         (re.compile(r"\bsurvived\b"), "held"), (re.compile(r"\bsurvives\b"), "holds"), (re.compile(r"\bsurvive\b"), "hold"), (re.compile(r"\bsurvival\b"), "persistence")]
JUDGE_OLD = "Judgement: refutation stands; the adjusted rerun decides whether the wv contrast holds."
JUDGE_NEW = "The refutation stands; the adjusted rerun tests the wv contrast at like wind speed."
def apply(T):
    if "% v7.100ca" in T: return T, ["already applied"], []
    L = T.split("\n"); log, skip = [], []; n = 0
    for i, line in enumerate(L):
        if line.lstrip().startswith("%"): continue
        new = line
        for rx, rep in RULES: new = rx.sub(rep, new)
        if new != line: n += len(re.findall(r"surviv", line, re.I)); L[i] = new; log.append("L%d: %s" % (i + 1, re.sub(r"\s+", " ", line.strip())[:90]))
    T = "\n".join(L); log.insert(0, "survive-family rewrites: %d" % n)
    if T.count(JUDGE_OLD) == 1: T = T.replace(JUDGE_OLD, JUDGE_NEW); log.append("fig:dosecone caption: Judgement label removed")
    elif JUDGE_NEW not in T: skip.append("Judgement sentence (%d)" % T.count(JUDGE_OLD))
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100bz")]
    if h: L.insert(h[-1] + 1, "% v7.100ca (2026-10-17, chat v1.0.27): banned token `survive' removed (7 uses, all v7.100bq-bv, rewritten by context); fig:dosecone caption verdict sentence restyled."); log.append("changelog")
    else: skip.append("changelog anchor")
    return "\n".join(L), log, skip
def banlist():
    p = "met/tex_banlist_v1.csv"
    if not os.path.exists(p): print("banlist file not found:", p); return
    t = open(p, encoding="utf-8").read(); print("banlist head:", repr(t[:120]))
    if "survive" in t: print("banlist already has survive"); return
    lines = [x for x in t.splitlines() if x.strip()]
    if all("," not in x for x in lines[1:]) and len(lines) > 1: open(p, "a", encoding="utf-8").write("\nsurvive\n"); print("banlist: survive appended")
    else: print("banlist: layout not one token per line; add `survive' by hand in the same shape as the other rows")
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    print("remaining `surviv' outside comments:", sum(1 for x in T2.split("\n") if "surviv" in x.lower() and not x.lstrip().startswith("%")))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
    banlist()
def selftest():
    fx = "\n".join(["% v7.100bz x", "the og indicator and wv slope verdicts survive 3-day blocks; wv--I-516 keeps timing-only, survives at the edge", "\\takeaway{... " + JUDGE_OLD.replace("holds", "survives") + "}", "% a comment that survives", "nothing survived here; survival of"])
    T, log, skip = apply(fx); T2, _, _ = apply(T)
    body = "\n".join(x for x in T.split("\n") if not x.lstrip().startswith("%")); assert not skip and T2 == T and "surviv" not in body and JUDGE_NEW in T and "hold under 3-day blocks" in T and "holds at the edge" in T and "held here; persistence of" in T, (T, log)
    print("selftest ok:", log[0], "| caption restyled | comments untouched")
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
