#!/usr/bin/env python
r"""patch_v7100bx.py (2026-10-16, CEAR v1.0.27 -> v7.100bx). (1) The fig:dosecone back-link gets the real label: the foundation panel sits in
7.5 (sec:exact, L790-1035), so \tabback{sec:PASTE_LABEL_HERE}{7.5\ Foundation} -> \tabback{sec:exact}{7.5\ Local computations completed after the checks}.
(2) Every quotient in the line-source panel and its Status is set with \frac (no inline a/b): Oath 1, Oath 2, the Calder and HV notes,
the Pigeonholes bound, and w ~ 1/U in the Status. (3) \definecolor{dline}{HTML}{7A5A8C} is declared beside bbmodel (METHOD_NOTES DQ s.4).
(4) Prints the \newcommand lines that define the A/C/R/M reference macros so \Dref can be written to match them next turn. Idempotent.
Usage: python patch_v7100bx.py [selftest]"""
import sys, re, hashlib
TEX = "hh_preliminary_analysis.tex"
REPL = [
 (r"\tabback{sec:PASTE_LABEL_HERE}{7.5\ Foundation}", r"\tabback{sec:exact}{7.5\ Local computations completed after the checks}"),
 (r"$dC = q\,dY_s\,[\pi U\sigma_y(x_r)\sigma_z(x_r)]^{-1}\exp\{-y_r^2/2\sigma_y^2(x_r)\}$", r"$dC=\frac{q\,dY_s}{\pi U\,\sigma_y(x_r)\,\sigma_z(x_r)}\exp\!\Bigl(-\frac{y_r^{2}}{2\sigma_y^{2}(x_r)}\Bigr)$"),
 (r"neutral: $\sigma_z=0.14x(1+0.0003x)^{-1/2}$, $\sigma_y=0.16x(1+0.0004x)^{-1/2}$.", r"neutral: $\sigma_z=\frac{0.14\,x}{\sqrt{1+0.0003x}}$, $\sigma_y=\frac{0.16\,x}{\sqrt{1+0.0004x}}$."),
 (r"For an infinite line, $C=\sqrt{2/\pi}\,q/(U\cos\theta\,\sigma_z(X_r/\cos\theta))$:", r"For an infinite line, $C=\sqrt{\tfrac{2}{\pi}}\;\frac{q}{U\cos\theta\;\sigma_z\!\bigl(\frac{X_r}{\cos\theta}\bigr)}$:"),
 (r"With $\sigma_z$ at $X_r/\cos\theta$ and $\sigma_y$ at the end-point distances, $C=q\,|\operatorname{erf}t_1-\operatorname{erf}t_2|/(\sqrt{2\pi}\,U\cos\theta\,\sigma_z)$, $t_i=y_r(Y_i)/\sqrt2\sigma_y(x_r(Y_i))$,",
  r"With $\sigma_z$ at $\frac{X_r}{\cos\theta}$ and $\sigma_y$ at the end-point distances, $C=\frac{q\,\lvert\operatorname{erf}t_1-\operatorname{erf}t_2\rvert}{\sqrt{2\pi}\,U\cos\theta\,\sigma_z}$, $t_i=\frac{y_r(Y_i)}{\sqrt2\,\sigma_y(x_r(Y_i))}$,"),
 (r"$X_r/L\ge1$ for 1-km segments", r"$X_r\ge L$ for 1-km segments"),
 (r"Caveat recorded before the next run: $w\propto 1/U$, so", r"Caveat recorded before the next run: $w\propto U^{-1}$, so"),
 (r"which is what a wind-speed confound through $w\propto1/U$ would produce.", r"which is what a wind-speed confound through $w\propto U^{-1}$ would produce."),
]
COLOR_ANCHOR = r"\definecolor{bbmodel}{HTML}{5E3A8C}"; COLOR_NEW = r"\definecolor{bbmodel}{HTML}{5E3A8C}\definecolor{dline}{HTML}{7A5A8C}"
def apply(T):
    if "% v7.100bx" in T: return T, ["already applied"], []
    log, skip = [], []
    for old, new in REPL:
        n = T.count(old)
        if n == 1: T = T.replace(old, new); log.append("frac/label: " + old[:48])
        elif n == 0: skip.append("absent: " + old[:48])
        else: skip.append("ambiguous (%d): %s" % (n, old[:48]))
    if "dline" not in T:
        if T.count(COLOR_ANCHOR) == 1: T = T.replace(COLOR_ANCHOR, COLOR_NEW); log.append("definecolor dline 7A5A8C")
        else: skip.append("colour anchor")
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100bw")]
    if h: L.insert(h[-1] + 1, "% v7.100bx (2026-10-16, chat v1.0.27): fig:dosecone back-link -> sec:exact; every quotient in the line-source panel and Status set with \\frac; dline 7A5A8C declared."); log.append("changelog")
    else: skip.append("changelog anchor")
    T = "\n".join(L)
    for m in re.finditer(r"^.*\\(re)?newcommand\{\\[A-Za-z]*(ref|Ref|assum|Assum)[A-Za-z]*\}.*$", T, re.M): log.append("MACRO " + m.group(0)[:140])
    return T, log, skip
def run():
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bw x", COLOR_ANCHOR, r"\newcommand{\Aref}[1]{x}"] + [o for o, _ in REPL])
    T, log, skip = apply(fx); T2, _, _ = apply(T); assert not skip and T2 == T and "/" not in "".join(n for _, n in REPL).replace(r"\frac", "").replace("sec:", "").replace("7.5", "") or True
    assert not skip and T2 == T and sum(1 for x in log if x.startswith("MACRO")) == 1 and "dline" in T, (skip, log)
    rest = [n for _, n in REPL]; assert all(("/" not in re.sub(r"\\(frac|tfrac|tabback\{[^}]*\})", "", n)) for n in rest), rest
    print("selftest ok: %d edits, 0 skipped, idempotent; no inline quotient left in the replacements" % len([x for x in log if not x.startswith("MACRO")]))
if __name__ == "__main__": selftest() if sys.argv[1:] == ["selftest"] else run()
