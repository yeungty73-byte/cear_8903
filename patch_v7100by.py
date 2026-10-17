#!/usr/bin/env python
r"""patch_v7100by.py (2026-10-16, CEAR v1.0.27 -> v7.100by). The D-axioms become first-class references like A, C, R and M:
(1) preamble, right after \definecolor{dline}: \Dax{n} (the defining occurrence: hypertarget ax:Dn, dline colour, bold) and \Dref{n}
    (every later mention: hyperlink to ax:Dn, dline colour, sans). If the A/C/R/M macros use a different shape, pass --like "\\Cref" and
    the patch prints that macro's definition so the two can be aligned next turn; the D macros are kept in one place to make that a one-line edit.
(2) the four Oath lines of the foundation panel (L937-940) carry \Dax{1..4}; every other bare D1-D4 between the coincidence table and the
    end of the line-source panel becomes \Dref{n} (regex \bD[1-4]\b outside \repofile/\label/\cite/\texttt arguments and outside comments).
(3) the Oath 3 sentence "A violated hour is dropped, not imputed" is rewritten without the contrastive tic.
(4) prints the \newcommand lines that mention hyperlink/hypertarget/textcolor so the existing reference macros are visible. Idempotent.
Usage: python patch_v7100by.py [selftest]"""
import sys, re, hashlib
TEX = "hh_preliminary_analysis.tex"
COLOR = r"\definecolor{dline}{HTML}{7A5A8C}"
MACROS = (r"\newcommand{\Dax}[1]{\hypertarget{ax:D#1}{\textcolor{dline}{\textbf{D#1}}}}" "\n"
          r"\newcommand{\Dref}[1]{\hyperlink{ax:D#1}{\textcolor{dline}{\textsf{D#1}}}}")
OATH_RE = re.compile(r"^(\\dl\{\\textsc\{Oath\} )D([1-4])( \()", re.M)
SENT_OLD = "A violated hour is dropped, not imputed."; SENT_NEW = "Hours that fail a check leave the sample; no value is imputed."
START = r"\begin{table*}[tp]\centering\scriptsize\caption{The dispersion test of the foundation panel"
def protect(line):
    """mask arguments where D1 must stay literal: \repofile{}, \label{}, \cite{}, \texttt{}, \hypertarget/\hyperlink targets, and comments."""
    spans = [m.span() for m in re.finditer(r"\\(repofile|label|cite|texttt|hypertarget|hyperlink|ref|tabref|eqnref)(\[[^\]]*\])?\{[^}]*\}", line)]
    c = line.find("%");
    if c > 0 and line[c - 1] != "\\": spans.append((c, len(line)))
    return spans
def dref_line(line):
    sp = protect(line); out = []; last = 0
    for m in re.finditer(r"(?<![\w\\{:#])D([1-4])(?!\w)", line):
        if any(a <= m.start() < b for a, b in sp): continue
        out.append(line[last:m.start()]); out.append(r"\Dref{%s}" % m.group(1)); last = m.end()
    out.append(line[last:]); return "".join(out)
def apply(T, like=None):
    if "% v7.100by" in T: return T, ["already applied"], []
    log, skip = [], []
    if r"\newcommand{\Dax}" not in T:
        if T.count(COLOR) == 1: T = T.replace(COLOR, COLOR + "\n" + MACROS); log.append("macros Dax/Dref after dline")
        else: skip.append("dline colour anchor (%d)" % T.count(COLOR))
    L = T.split("\n"); i0 = next((i for i, x in enumerate(L) if x.startswith(START)), None)
    if i0 is None: skip.append("coincidence table anchor")
    else:
        i1 = next((i for i in range(i0, len(L)) if L[i].startswith(r"\begin{derivation}{Finite-line dilution weight")), None)
        i1 = next((i for i in range(i1, len(L)) if L[i].startswith(r"\end{derivation}")), i0 + 60) if i1 is not None else i0 + 60
        nax = nref = 0
        for i in range(i0, i1 + 1):
            if OATH_RE.match(L[i]): L[i] = OATH_RE.sub(lambda m: m.group(1) + r"\Dax{" + m.group(2) + "}" + m.group(3), L[i]); nax += 1
            else:
                new = dref_line(L[i]); nref += new.count(r"\Dref{") - L[i].count(r"\Dref{"); L[i] = new
        log.append("Dax on %d Oath lines; %d bare D-mentions -> Dref between L%d and L%d" % (nax, nref, i0 + 1, i1 + 1))
    T = "\n".join(L)
    if T.count(SENT_OLD) == 1: T = T.replace(SENT_OLD, SENT_NEW); log.append("Oath 3 sentence rewritten")
    else: skip.append("Oath 3 sentence (%d)" % T.count(SENT_OLD))
    L = T.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100bx")]
    if h: L.insert(h[-1] + 1, "% v7.100by (2026-10-16, chat v1.0.27): D-axioms wired like A/C/R/M: \\Dax at the four Oath lines (hypertarget ax:D1..4, dline), \\Dref at every other mention from tab:coincidetest to the end of the line-source panel; Oath 3 sentence rewritten."); log.append("changelog")
    else: skip.append("changelog anchor")
    T = "\n".join(L)
    for m in re.finditer(r"^.*\\(re)?newcommand\{[^}]*\}.*(hyperlink|hypertarget|textcolor).*$", T, re.M): log.append("MACRO " + m.group(0)[:160])
    if like:
        for m in re.finditer(r"^.*\\(re)?newcommand\{" + re.escape(like) + r"\}.*$", T, re.M): log.append("LIKE " + m.group(0)[:200])
    return T, log, skip
def run(like):
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; T = raw.replace(b"\r\n", b"\n").decode("utf-8"); T2, log, skip = apply(T, like)
    print("before %d lines %s" % (T.count("\n") + 1, hashlib.sha256(T.encode()).hexdigest()[:12]))
    for x in log: print("  " + x)
    for x in skip: print("  SKIP " + x)
    print("after %d lines %s; %d skipped" % (T2.count("\n") + 1, hashlib.sha256(T2.encode()).hexdigest()[:12], len(skip)))
    if T2 != T: open(TEX, "wb").write((T2.replace("\n", "\r\n") if crlf else T2).encode("utf-8"))
def selftest():
    fx = "\n".join(["% v7.100bx x", COLOR, START + " ... D2 is $x$; D3 is $y$ (\\repofile{met/D1.csv}). Verdict: D1 $\\wedge$ D2}\\label{tab:coincidetest}",
                    r"\headrow receptor & D2: Up $-$ Down & D3 & D4 & verdict\\", r"\dl{\textsc{Oath} D1 (timing). $\beta>0$.}{x}", r"\dl{\textsc{Oath} D2 (direction). x}{y}", r"\dl{\textsc{Oath} D3 (order). x}{y}", r"\dl{\textsc{Oath} D4 (range). x}{y}",
                    r"\dl{$\therefore$ og: D1 $\wedge\neg$D2; the D2 test; 3D2 is not a tag; \texttt{D1} stays}{x}", r"\begin{derivation}{Finite-line dilution weight $w$ of the counted roads}", r"\dl{\textsc{Oath} 3 (assumptions and their checks). A violated hour is dropped, not imputed.}{x}", r"\dl{Rule: refit D2 with x}{y}", r"\end{derivation}", "later D2 mention outside the range"])
    T, log, skip = apply(fx); T2, _, _ = apply(T)
    assert not skip and T2 == T, (skip, log)
    assert T.count(r"\Dax{") == 4 and r"\Dref{2}" in T and r"\repofile{met/D1.csv}" in T and r"\texttt{D1}" in T and "3D2" in T and T.endswith("later D2 mention outside the range") and SENT_NEW in T and r"\neg$\Dref{2}" in T, T
    print("selftest ok:", [x for x in log if not x.startswith("MACRO")])
if __name__ == "__main__":
    like = sys.argv[sys.argv.index("--like") + 1] if "--like" in sys.argv else None
    selftest() if "selftest" in sys.argv[1:] else run(like)
