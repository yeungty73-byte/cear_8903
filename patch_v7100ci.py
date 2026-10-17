#!/usr/bin/env python
r"""patch_v7100ci.py -- TeX v7.100ci (2026-10-17, CEAR v1.0.28).
(1) Private speech, every remaining instance, by pattern rather than by line: METHOD_NOTES / READING_NOTES (escaped or not, with
    any trailing notes letters and section marks), \repofile{literature/...NOTES...}, 'assumption register [vN]', CHECKPOINT
    files. Each is replaced by the within-document anchor that states the same rule:
      inside a derivation panel that carries a Rule, Invite or Oath line  -> 'the panel's \textsc{Rule} line'
      inside a float caption or anywhere else                              -> 'the decision rule of \tabref{tab:programme}'
      'assumption register'                                                -> '\tabref{tab:screen}'
    Every replacement is printed with its line; a second run finds none.
(2) \judgement{} added to the captions of fig:ladder, fig:map and fig:field (hypothesis, statistic, conclusion); every other
    figure without \judgement is listed with its caption in tex_staged/judgement_todo_v1.md for the next patch.
(3) Log faults of the last compile: the guide tabular (Overfull hbox 6.6 pt) gets column widths summing to 0.90 linewidth; empty
    link targets \secref{x}{} and \hyperref[x]{} receive their section number as text (hyperref 'Suppressing empty link');
    the tcolorbox environment holding old line 1296 (shifted by the inlined guide) is made breakable (no derivation box is
    unbreakable); the context of old lines 232, 925 and 1296 is written to tex_staged/warn_context_v1.md.
Idempotent; CRLF kept. Usage: python patch_v7100ci.py [selftest]"""
import os, re, sys
TEX = "hh_preliminary_analysis.tex"
PRIV = re.compile(r"\\repofile\{literature/[^}]*NOTES[^}]*\}(?:\s*\([A-Z]{2}\))?"
                  r"|(?:METHOD|READING)\\?_NOTES(?:\\?_v1(?:\\?_add\\?_[A-Z]{2})?(?:\.md)?)?(?:[~ ](?:add~)?[A-Z]{2}(?![a-z]))?(?:[~ ]*(?:\\S|s\.)~?\d+(?:\.\d+)?)?"
                  r"|assumption register(?: v\d+)?|CHECKPOINT(?:_v\d+)?(?:\.md)?")
RULE_LINE = re.compile(r"\\textsc\{(?:Rule|Invite|Oath)")
JUDGE = {
 "fig:ladder": r"\judgement{$H_1$: the port-sector change $\delta_s<0$ at a receptor. Statistic: the CR1 and Driscoll--Kraay 95\% intervals of $\hat\delta_s$ (left), their NO$_2$ analogue (centre). Conclusion: og's intervals lie below zero under both error models, wv's and hh's cross it; the statements that join residents to carriers (\stmtref{S4}, \stmtref{S6}) stay open until route-level traffic arrives, and the right panel draws that boundary.}",
 "fig:map": r"\judgement{$H_1$: the port sector and the PM$_{2.5}$ anomaly sector are distinct directions at every receptor. Statistic: the indigo port wedges against the rust anomaly arrows (\tabref{tab:rose}). Conclusion: the wedges and arrows do not overlap at any receptor, so the terminal and the I-16 and I-95 corridor are separable by wind direction; the hatched layers are the data that would make the corridor term estimable.}",
 "fig:field": r"\judgement{$H_1$: the terminal is a point source of TEMPO NO$_2$, i.e.\ near ($d\le6$~km) $>$ far ($15$--$25$~km). Statistic: near $-$ far, recovered at $0.96$ on a synthetic 6-km plume. Conclusion: at the terminal near $=0.70$, far $=0.69$, inside the placebo range $[-0.2,0.2]$ $\Rightarrow$ $H_1$ rejected; the excess belongs to the NNW corridor (\stmtref{S10}).}",
}
def match_brace(t, i):
    d = 0
    for j in range(i, len(t)):
        if t[j] == "{" and t[j - 1] != "\\": d += 1
        elif t[j] == "}" and t[j - 1] != "\\":
            d -= 1
            if d == 0: return j
    return -1
def float_span(t, k):
    b = max(t.rfind(r"\begin{figure", 0, k), t.rfind(r"\begin{table", 0, k))
    if b < 0: return None
    e = min([x for x in (t.find(r"\end{figure", b), t.find(r"\end{table", b)) if x > 0] or [-1])
    return (b, e) if e > k else None
def panel_has_rule(t, k):
    lo = max(t.rfind(r"\begin{derivation", 0, k), t.rfind(r"\begin{tcolorbox", 0, k), t.rfind(r"\begin{drv", 0, k))
    if lo < 0: return False
    hi = t.find(r"\end{", k)
    return bool(RULE_LINE.search(t[lo:hi if hi > 0 else len(t)]))
def private(t):
    log, out, last = [], [], 0
    for m in PRIV.finditer(t):
        s = m.group(0); line = t.count("\n", 0, m.start()) + 1
        if s.startswith("assumption register"): rep = r"\tabref{tab:screen}"
        elif float_span(t, m.start()): rep = r"the decision rule of \tabref{tab:programme}"
        elif panel_has_rule(t, m.start()): rep = r"the panel's \textsc{Rule} line"
        else: rep = r"the decision rule of \tabref{tab:programme}"
        out.append(t[last:m.start()]); out.append(rep); last = m.end(); log.append(f"L{line}: {s!r} -> {rep}")
    out.append(t[last:]); return "".join(out), log
def judgements(t):
    log = []
    for lab, j in JUDGE.items():
        k = t.find(r"\label{%s}" % lab); fs = float_span(t, k) if k >= 0 else None
        if not fs: log.append(f"SKIP {lab}: not found"); continue
        b, e = fs; env = t[b:e]
        if r"\judgement" in env: log.append(f"{lab}: already has a judgement"); continue
        c = env.find(r"\caption{")
        if c < 0: log.append(f"SKIP {lab}: no caption"); continue
        z = match_brace(env, c + 8); cap = env[c + 9:z]
        tb = cap.rfind(r"\tabback"); cap2 = (cap[:tb] + j + " " + cap[tb:]) if tb >= 0 else (cap + " " + j)
        env2 = env[:c + 9] + cap2 + env[z:]; t = t[:b] + env2 + t[e:]; log.append(f"{lab}: judgement added")
    todo = []
    for m in re.finditer(r"\\begin\{figure\*?\}", t):
        e = t.find(r"\end{figure", m.end()); env = t[m.start():e]
        if r"\judgement" in env: continue
        lab = re.search(r"\\label\{([^}]+)\}", env); c = env.find(r"\caption{")
        cap = env[c + 9:match_brace(env, c + 8)] if c >= 0 else ""
        todo.append(f"## {lab.group(1) if lab else '(no label)'} (L{t.count(chr(10), 0, m.start()) + 1})\n\n```tex\n{cap}\n```\n")
    os.makedirs("tex_staged", exist_ok=True)
    open("tex_staged/judgement_todo_v1.md", "w", encoding="utf-8").write(f"# Figures without \\judgement: {len(todo)}\n\n" + "\n".join(todo))
    log.append(f"figures still without a judgement: {len(todo)} (tex_staged/judgement_todo_v1.md)"); return t, log
def warnings(t):
    log = []
    W0 = r"p{0.05\linewidth}p{0.30\linewidth}p{0.27\linewidth}p{0.32\linewidth}"; W1 = r"p{0.05\linewidth}p{0.29\linewidth}p{0.26\linewidth}p{0.30\linewidth}"
    if W0 in t: t = t.replace(W0, W1); log.append("guide tabular widths -> 0.90 linewidth")
    n0 = len(re.findall(r"\\secref\{([^}]+)\}\{\s*\}", t)) + len(re.findall(r"\\hyperref\[([^\]]+)\]\{\s*\}", t))
    t = re.sub(r"\\secref\{([^}]+)\}\{\s*\}", lambda m: r"\secref{%s}{\S\ref*{%s}}" % (m.group(1), m.group(1)), t)
    t = re.sub(r"\\hyperref\[([^\]]+)\]\{\s*\}", lambda m: r"\hyperref[%s]{\S\ref*{%s}}" % (m.group(1), m.group(1)), t)
    log.append(f"empty link targets filled: {n0}")
    L = t.split("\n"); off = 0
    i0 = next((i for i, l in enumerate(L) if l.startswith("% >>> guide")), None); i1 = next((i for i, l in enumerate(L) if l.startswith("% <<< guide")), None)
    if i0 is not None and i1 is not None: off = (i1 - i0 + 1) - 1
    ctx = []
    for old in (232, 925, 1296):
        n = old + (off if i0 is not None and old > i0 else 0)
        ctx.append(f"## old L{old} -> now L{n}\n```tex\n" + "\n".join(f"{k + 1}: {L[k]}" for k in range(max(0, n - 4), min(len(L), n + 3))) + "\n```\n")
        if old == 1296 and n - 1 < len(L):
            k = len("\n".join(L[:n - 1])); b = t.rfind(r"\begin{", 0, k); env = re.match(r"\\begin\{([A-Za-z*]+)\}", t[b:])
            name = env.group(1) if env else None
            if name:
                d = re.search(r"\\(?:newtcolorbox|NewTColorBox|DeclareTColorBox|renewtcolorbox)\{%s\}(\[[^\]]*\]){0,2}\{" % re.escape(name), t)
                if d and "breakable" not in t[d.end():match_brace(t, d.end() - 1)]:
                    t = t[:d.end()] + "breakable," + t[d.end():]; log.append(f"tcolorbox '{name}' made breakable")
                    if not re.search(r"\\tcbuselibrary\{[^}]*(breakable|most|all)", t):
                        t = t.replace(r"\begin{document}", "\\tcbuselibrary{breakable}\n\\begin{document}", 1); log.append("tcbuselibrary{breakable} added")
                else: log.append(f"box '{name}' at old L1296: definition not found or already breakable")
    open("tex_staged/warn_context_v1.md", "w", encoding="utf-8").write("\n".join(ctx)); log.append("contexts -> tex_staged/warn_context_v1.md")
    return t, log
def apply(t):
    t, a = private(t); t, b = judgements(t); t, c = warnings(t); return t, a + b + c
def selftest():
    fx = ("\\begin{document}\n\\newtcolorbox{derivation}[1]{title=#1}\n\\begin{derivation}{X}\n\\dl{\\textsc{Rule}. a}\n\\dl{Status (rule of METHOD\\_NOTES DJ~\\S2).}{\\repofile{literature/METHOD_NOTES_v1.md} (CS)}\n\\end{derivation}\n"
          "\\begin{table}\\caption{fixed before the run (METHOD\\_NOTES CZ); assumption register v4}\\label{tab:x}\\end{table}\n"
          "\\begin{figure}\\includegraphics{a}\\caption{Left: x. \\tabback{sec:a}{A}}\\label{fig:ladder}\\end{figure}\n"
          "\\begin{figure}\\includegraphics{b}\\caption{other}\\label{fig:q}\\end{figure}\n\\secref{sec:a}{}\n")
    t, log = apply(fx)
    assert "NOTES" not in t and "assumption register" not in t, t
    assert "the panel's \\textsc{Rule} line" in t and "\\tabref{tab:programme}" in t and "\\tabref{tab:screen}" in t
    assert t.count("\\judgement{") == 1 and t.index("\\judgement{") < t.index("\\tabback{sec:a}") and "\\secref{sec:a}{\\S\\ref*{sec:a}}" in t
    t2, log2 = apply(t); assert t2 == t, "not idempotent"
    print(f"selftest ok: {sum(1 for m in log if m.startswith('L'))} private-speech tokens replaced by in-document anchors; judgement before back-link; empty link filled; idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
