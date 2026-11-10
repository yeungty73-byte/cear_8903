#!/usr/bin/env python
r"""hh_tex_hygiene.py v0.1 (2026-10-17, CEAR v1.0.28) -- private speech out, in-document justification in; warning contexts.
(1) Private speech := a pointer that leaves the manuscript: METHOD_NOTES / READING_NOTES (escaped or not, bare or inside
    \repofile{literature/...}), 'assumption register', CHECKPOINT, a notes letter or section cited with them ('DJ~\S2', 'CZ'),
    and script version tags in prose. Each hit is replaced by the place inside the TeX that states the same rule:
      hit inside a derivation panel that has a \textsc{Rule} or \textsc{Invite} line  -> '(\textsc{Rule} line of this panel)'
                                                     (or '(stated here, before the run)' when the hit sits on that line)
      hit inside a float caption that carries a Rule  -> '(rule stated in this caption)'
      any other hit                                   -> '(decision rule of \tabref{tab:programme})'
    Parenthetical pointers are replaced whole; inline 'rule of METHOD_NOTES X' becomes 'rule of the Rule line of this panel'.
(2) Kernel labels: inside the bridge panels (from the line holding '\textsc{Kernel.}' to the '\lead{Finding.}' paragraph and the
    kernel-audit table row), 'v0.1' -> 'kernel A', 'v0.2' -> 'kernel B' (two compared methods, named in-document);
    'weight v0.2 with meander' -> 'the line-source weight with meander'; '\repofile{...} vN.N' -> '\repofile{...}'.
(3) Guide tabular widths (between the guide markers): 0.30/0.27/0.32 -> 0.29/0.265/0.315 so four columns plus six column
    separations fit \linewidth (cause of 'Overfull \hbox 6.58pt in paragraph at lines 2--12').
(4) Every 'input line N' and 'lines a--b' in prelim_log.txt is resolved to its TeX lines, written to tex_staged/warn_context_v1.md;
    empty-text links (\href{..}{}, \hyperref[..]{}, \secref{..}{}) are listed (cause of 'Suppressing empty link').
Report: tex_staged/private_speech_fix_v1.md (before and after for every edit; residual hits listed, not changed).
Usage: python hh_tex_hygiene.py [--dry] | --selftest"""
import argparse, os, re, sys
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
TEX, LOG = "hh_preliminary_analysis.tex", "prelim_log.txt"
NOTES = r"(?:METHOD|READING)(?:\\_|_)NOTES"
LET = r"(?:\s+[A-Z]{2}(?:~?\\S\s*\d+|\s*s\.\s*\d+|\s+\d+)?)?"
INLINE = re.compile(r"(?:\\repofile\{literature/(?:METHOD|READING)_NOTES[^}]*\}(?:\s*\([A-Z]{2}\))?|" + NOTES + LET + r")")
REG = re.compile(r"assumption register(?:\s+v\d+)?|CHECKPOINT(?:_v\d+)?(?:\.md)?")
RULE_LINE = re.compile(r"\\textsc\{(?:Rule|Invite)")
def panel_bounds(lines, i):
    a = i
    while a > 0 and not re.search(r"\\begin\{(?:derivation|drv|tcolorbox)", lines[a]) and not lines[a].startswith("\\section"): a -= 1
    b = i
    while b < len(lines) - 1 and not re.search(r"\\end\{(?:derivation|drv|tcolorbox)", lines[b]) and not lines[b].startswith("\\section"): b += 1
    return a, b
def target(lines, i):
    l = lines[i]
    if "\\caption" in l: return "(rule stated in this caption)" if re.search(r"\\textsc\{Rule|:\\Longleftrightarrow|Rule of", l) else "(decision rule of \\tabref{tab:programme})"
    if l.lstrip().startswith(("\\dl{", "\\dlw{")) or "\\dl{" in l:
        if RULE_LINE.search(l): return "(stated here, before the run)"
        a, b = panel_bounds(lines, i)
        if any(RULE_LINE.search(x) for x in lines[a:b + 1]): return "(\\textsc{Rule} line of this panel)"
    return "(decision rule of \\tabref{tab:programme})"
def fix_private(t):
    lines = t.split("\n"); log = []
    for i, l in enumerate(lines):
        if not (re.search(NOTES, l) or "literature/METHOD_NOTES" in l or "literature/READING_NOTES" in l or REG.search(l)): continue
        if l.lstrip().startswith("%"): continue
        tg = target(lines, i); new = l
        inrule = tg.startswith("(\\textsc{Rule}") or tg.startswith("(stated here")
        new = re.sub(r"\(\s*(?:" + INLINE.pattern + r")\s*\)", lambda m: tg, new)
        new = re.sub(r"rule of (?:the )?(?:" + INLINE.pattern + r")",
                     lambda m: "rule of the \\textsc{Rule} line of this panel" if inrule else "rule of \\tabref{tab:programme}", new)
        new = INLINE.sub(lambda m: tg.strip("()"), new)
        new = REG.sub(lambda m: "\\tabref{tab:screen}", new)
        new = re.sub(r"\(\s*\(", "(", re.sub(r"\)\s*\)", ")", new)); new = re.sub(r"  +", " ", new)
        if new != l: log.append((i + 1, l, new)); lines[i] = new
    return "\n".join(lines), log
def fix_kernel(t):
    lines = t.split("\n"); log = []; on = False
    for i, l in enumerate(lines):
        # SECTION10 comment-preserving hygiene
        if l.lstrip().startswith("%"): continue
        if "\\textsc{Kernel.}" in l: on = True
        hit = on or "kernel audit" in l
        new = l
        if hit:
            new = re.sub(r"(?<![\w.])v0\.1(?![\w.])", "kernel A", new); new = re.sub(r"(?<![\w.])v0\.2(?![\w.])", "kernel B", new)
            new = new.replace("kernel B with meander", "the line-source weight with meander")
        new = new.replace("weight v0.2 with meander", "the line-source weight with meander")
        new = re.sub(r"(\\repofile\{[^}]+\})\s+v\d+(?:\.\d+){0,2}\b", r"\1", new)
        if on and ("\\lead{Finding.}" in l or "\\lead{Implication.}" in l): on = False
        if new != l: log.append((i + 1, l, new)); lines[i] = new
    return "\n".join(lines), log
def fix_guide(t):
    b0 = t.find("% >>> guide"); b1 = t.find("% <<< guide")
    if b0 < 0 or b1 < b0: return t, []
    g = t[b0:b1]; g2 = g.replace("p{0.30\\linewidth}p{0.27\\linewidth}p{0.32\\linewidth}", "p{0.29\\linewidth}p{0.265\\linewidth}p{0.315\\linewidth}")
    return t[:b0] + g2 + t[b1:], ([("guide", "widths 0.30/0.27/0.32", "0.29/0.265/0.315")] if g2 != g else [])
def residual(t):
    pat = re.compile(NOTES + r"|literature/(?:METHOD|READING)_NOTES|assumption register|CHECKPOINT|(?<![\w.\\])v\d+\.\d+(?:\.\d+)?(?![\w.])")
    out = []
    for i, l in enumerate(t.split("\n"), 1):
        c = re.sub(r"(?<!\\)%.*$", "", l); c = re.sub(r"AERMOD v\d+|\\repofile\{[^}]*\}", " ", c)
        for m in pat.finditer(c): out.append((i, m.group(), c[max(0, m.start() - 60): m.end() + 40]))
    return out
def warn_context(t, logfp=LOG):
    if not os.path.exists(logfp): return "no prelim_log.txt\n"
    L = t.split("\n"); s = open(logfp, encoding="utf-8", errors="replace").read(); out = []; seen = set()
    for m in re.finditer(r"(?:input line (\d+))|(?:lines (\d+)--(\d+))", s):
        a = int(m.group(1) or m.group(2)); b = int(m.group(1) or m.group(3))
        if (a, b) in seen: continue
        seen.add((a, b)); ctx = s[max(0, m.start() - 120): m.end()].replace("\n", " ")
        out.append(f"## TeX lines {a}-{b}\nlog: ...{ctx}\n\n```tex\n" + "\n".join(f"{k}: {L[k - 1][:300]}" for k in range(max(1, a - 2), min(len(L), b + 2) + 1)) + "\n```\n")
    E = [(i, l.strip()[:200]) for i, l in enumerate(L, 1) if re.search(r"\\href\{[^}]*\}\{\s*\}|\\hyperref\[[^\]]*\]\{\s*\}|\\secref\{[^}]*\}\{\s*\}", l)]
    out.append("## Empty-text links\n" + ("\n".join(f"- L{i}: `{l}`" for i, l in E) or "none found by pattern") + "\n")
    return "\n".join(out)
def run(t):
    t1, a = fix_private(t); t2, b = fix_kernel(t1); t3, c = fix_guide(t2); R = residual(t3)
    return t3, a, b, c, R
def report(a, b, c, R, fp="tex_staged/private_speech_fix_v1.md"):
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(f"# Private speech and labels: {len(a)} pointer edits, {len(b)} kernel or version edits, {len(c)} guide edits; {len(R)} residual hits\n\n")
        for title, X in (("Pointers", a), ("Kernel and version labels", b)):
            f.write(f"## {title}\n\n")
            for i, o, n in X: f.write(f"- L{i}\n  - before: `{o[:500]}`\n  - after: `{n[:500]}`\n")
        f.write("\n## Residual (not changed; review)\n\n" + "".join(f"- L{i}: `{g}` in `{ctx}`\n" for i, g, ctx in R))
def selftest():
    fx = "\n".join([
        r"\begin{derivation}{Neutral slice}",
        r"\dl{\textsc{Invite} (rule fixed before the run). Indicator $:\Leftrightarrow$ x.}{\repofile{literature/METHOD_NOTES_v1.md} (CS)}",
        r"\dl{\textsc{Status} (Fig.~\ref{fig:a}; rule of METHOD\_NOTES DJ~\S2, fixed before the run). og neither.}",
        r"\dl{\textsc{Oath} 3. no value is imputed.}{assumption register v4}",
        r"\end{derivation}",
        r"\begin{table}\caption{The test, fixed before the run (\repofile{literature/METHOD_NOTES_v1_add_CZ.md}). Rule of x.}\end{table}",
        r"\dlw{\textsc{Kernel.} v0.1: unstable factor; v0.2: sign corrected; AERMOD v23132 refit.}",
        r"\lead{Finding.} the collapse of $e$ that was v0.1, inflating.",
        r"\dl{\textsc{Status} (weight v0.2 with meander, \repofile{hh_aqs_pull.py} v0.3).}",
        r"% >>> guide",
        r"\begin{tabular}{@{}p{0.05\linewidth}p{0.30\linewidth}p{0.27\linewidth}p{0.32\linewidth}@{}}",
        r"% <<< guide", r"Plain text cites READING\_NOTES DO as well."])
    t, a, b, c, R = run(fx)
    assert "NOTES" not in t and "assumption register" not in t, t
    assert "rule of the \\textsc{Rule} line of this panel, fixed" in t and "Fig.~\\ref{fig:a}" in t, t
    assert "{(stated here, before the run)}" in t or "stated here" in t, t
    assert "(rule stated in this caption)" in t and "kernel A: unstable" in t and "kernel B: sign" in t and "AERMOD v23132" in t
    assert "that was kernel A" in t and "the line-source weight with meander" in t and "hh_aqs_pull.py} v0.3" not in t
    assert "p{0.29\\linewidth}" in t and "decision rule of \\tabref{tab:programme}" in t and not R, (R, t)
    t2 = run(t)[0]; assert t2 == t, "not idempotent"
    print(f"selftest ok: {len(a)} pointer edits, {len(b)} label edits, guide widths fixed, no residual, idempotent")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dry", action="store_true"); ap.add_argument("--selftest", action="store_true"); x = ap.parse_args()
    if x.selftest: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, a, b, c, R = run(t); report(a, b, c, R)
    open("tex_staged/warn_context_v1.md", "w", encoding="utf-8").write(warn_context(t2))
    print(f"{len(a)} pointer edits, {len(b)} label edits, {len(c)} guide edits, {len(R)} residual hits -> tex_staged/private_speech_fix_v1.md; warning contexts -> tex_staged/warn_context_v1.md")
    if not x.dry and t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
