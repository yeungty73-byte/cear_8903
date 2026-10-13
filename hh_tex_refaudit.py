r"""hh_tex_refaudit.py v0.2 -- 2026-10-13 CEAR v1.0.19. Cross-reference style audit of hh_preliminary_analysis.tex (report only).
The document styles references through macros: badges for statements/checks/remedies/model checks/assumptions (found by what they link
to: hyperlink{stmt:..}, {chk:..}, {rem:..}, {mod:..}, {asm:..}), \secref{label}{phrase}, \tabref, \figref, \eqnref. Reports, over the body
(after \begin{document}, before the bibliography), skipping comments, \label/\hypertarget/\alabel lines and environment heads:
  bare_code            S1..S13, C1..C12, R1..R10, M1..M4, A1..A4 as plain text   -> the badge macro
  raw_ref              \ref{sec:..}, \ref{tab:..}, \ref{fig:..}, A\ref{a:..}      -> \secref{..}{phrase} / \tabref / \figref / badge
  secref_number        \secref{label}{\S n} in prose, number only                 -> \secref{label}{\S n Title} (title from the heading map)
  secref_number_table  the same inside a table row (has &)                       -> left to judgement: cells are narrow
  plain_section        "Section n", "\S n", "n.m.k" in prose with no link        -> \secref with the right label (manual)
Writes inventory/tex_refaudit_v1.csv (line, kind, found, proposed, context). Usage: python hh_tex_refaudit.py [file.tex]
"""
import re, sys, csv, os
from collections import Counter
P = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
pre, body = s.split("\\begin{document}", 1)
body = body.split("\\begin{thebibliography}", 1)[0]
DEF = r"\\(?:newcommand|renewcommand|providecommand|def|NewDocumentCommand|DeclareRobustCommand|newrobustcmd)\*?\s*\{?\\(\w+)\}?"
macros = set(re.findall(DEF + r"(?=\s*(?:\[\d\])?\s*\{)", pre))
badge = {}
for k in ("asm", "stmt", "chk", "rem", "mod"):
    mm = re.search(DEF + r"[^\n]*hyperlink\{" + k + ":", pre)
    if mm: badge[k] = mm.group(1)
has = {k: v for k, v in badge.items()}
heads = {}
for m in re.finditer(r"\\mapped(?:sub)*section\{([0-9.]+)\\?\s*\\?\s*([^}]*)\}\{[^}]*\}(?:\{[^}]*\})?\\label\{([^}]+)\}", s):
    heads[m.group(3)] = (m.group(1), re.sub(r"\\[A-Za-z]+|[{}$]", "", m.group(2)).strip())
for m in re.finditer(r"\\goalsubsub\{([0-9.]+)\\?\s*\\?\s*([^}]*)\}\{[^}]*\}\s*\\label\{([^}]+)\}", s):
    heads[m.group(3)] = (m.group(1), re.sub(r"\\[A-Za-z]+|[{}$]", "", m.group(2)).strip())
CODE = {"S": badge.get("stmt"), "C": badge.get("chk"), "R": badge.get("rem"), "M": badge.get("mod"), "A": badge.get("asm")}
LIM = {"S": 13, "C": 12, "R": 10, "M": 4, "A": 4}
rows = []
skip = re.compile(r"^\s*%|\\label\{|\\hypertarget\{|\\newcommand|\\renewcommand|\\alabel\{|\\begin\{(assump|chk|rem|mod|stmt)")
STYLED = r"\\(?:secref|tabref|figref|eqnref|cite[tp]?|label|ref|hyperlink|hypertarget|repofile" + "".join("|" + v for v in badge.values()) + r")\*?(\[[^\]]*\])?\{[^}]*\}(\{[^}]*\})?"
lines = body.split("\n"); base = s.count("\n", 0, len(pre) + len("\\begin{document}"))
for i, line in enumerate(lines):
    L = base + i + 1
    if skip.search(line): continue
    clean = re.sub(STYLED, " ", line)
    for m in re.finditer(r"(?<![A-Za-z\\{:\-])([SCRMA])(\d{1,2})(?![\d\w:}\-])", clean):
        k, n = m.group(1), int(m.group(2))
        if 1 <= n <= LIM[k] and CODE[k]:
            rows.append(dict(line=L, kind="bare_code", found=f"{k}{n}", proposed=f"\\{CODE[k]}{{{k}{n}}}", context=clean[max(0, m.start() - 30): m.end() + 30]))
    for m in re.finditer(r"A\\ref\{(a:[^}]+)\}", line):
        rows.append(dict(line=L, kind="raw_ref", found=m.group(0), proposed=f"\\{CODE['A'] or 'asmref'}{{A?}} (sector A1, trend A2, bg A3, inst A4)", context=line[max(0, m.start() - 30): m.end() + 30]))
    for m in re.finditer(r"(?<!\\sec)(?<!\\tab)(?<!\\fig)\\ref\{((sec|tab|fig):[^}]+)\}", line):
        lab = m.group(1); kind = lab.split(":")[0]
        if kind == "sec": h = heads.get(lab); prop = f"\\secref{{{lab}}}{{\\S{h[0]} {h[1]}}}" if h else "heading not found"
        else: prop = f"\\{kind}ref{{{lab}}}" if (kind + "ref") in macros else f"({kind}ref macro not defined; keep \\ref)"
        rows.append(dict(line=L, kind="raw_ref", found=m.group(0), proposed=prop, context=line[max(0, m.start() - 30): m.end() + 30]))
    for m in re.finditer(r"\\secref\{([^}]+)\}\{([^}]*)\}", line):
        txt = re.sub(r"\\S|~|\s", "", m.group(2))
        if re.fullmatch(r"[0-9.]+", txt):
            h = heads.get(m.group(1))
            rows.append(dict(line=L, kind=("secref_number_table" if "&" in line else "secref_number"), found=m.group(0), proposed=(f"\\secref{{{m.group(1)}}}{{\\S{h[0]} {h[1]}}}" if h else "heading not found"), context=line[max(0, m.start() - 30): m.end() + 30]))
    for m in re.finditer(r"(?<![\w{])(Section|Sections|\\S)\s*~?\s*(\d{1,2}(?:\.\d{1,2}){0,2})(?![\d.}])", clean):
        rows.append(dict(line=L, kind="plain_section", found=m.group(0), proposed="\\secref{<label>}{<phrase>}", context=clean[max(0, m.start() - 30): m.end() + 30]))
os.makedirs("inventory", exist_ok=True)
with open("inventory/tex_refaudit_v1.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["line", "kind", "found", "proposed", "context"]); w.writeheader(); w.writerows(rows)
print(f"ref macros defined: {sorted(m for m in macros if m.endswith('ref'))}; badge macros: {badge}; headings mapped: {len(heads)}")
print("findings:", dict(Counter(r["kind"] for r in rows)), "->", "inventory/tex_refaudit_v1.csv")
for r in [x for x in rows if x["kind"] in ("bare_code", "plain_section")][:40]: print(f"  L{r['line']:<5} {r['kind']:<14} {r['found']:<28} -> {r['proposed'][:70]}  | {r['context'][:60]}")
