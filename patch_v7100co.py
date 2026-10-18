#!/usr/bin/env python
r"""patch_v7100co.py -- TeX v7.100co (2026-10-18, CEAR v1.0.29): Table 1 (tab:programme) leaves the document.
Why: its rows repeat the guide for readers in fragment form ('noun: noun, noun'), its styling differs row to row, and the only thing the
rest of the document cites it for is one grading rule. That rule is stated once, in sentences, in a derivation panel (label dr:grade)
placed after the abbreviations table; the per-link estimands already live in the sections that test them, and the table's rows go to
tex_staged/programme_table_old_v1.md (project notes, not the document).
E1 remove the float containing \label{tab:programme}; save it.  E2 insert the grading panel after the abbreviations table (located by a
caption containing 'bbreviation' or a label containing abbr, acronym, gloss or notation); if none is found, at Table 1's old position.
E3 reroute references: 'the decision rule of \tabref{tab:programme}' and other \tabref or \ref to it -> \hyperref[dr:grade]{the grading
rule}; 'L<k> of \tabref{tab:programme}' -> 'link L<k> of the \hyperref[sec:purpose]{guide for readers}'.  E4 bibitem kass1995; changelog.
Idempotent; CRLF kept; prints a count per edit and any SKIP. Usage: python patch_v7100co.py [selftest]"""
import os, re, sys
TEX = "hh_preliminary_analysis.tex"
SAVE = False
PANEL = r"""\phantomsection\label{dr:grade}
\begin{derivation}{How every verdict in this document is graded}
\dgoal{State once the rule that turns evidence into a verdict, so that a statistician, a planner, a carrier and a resident give the same word the same meaning.}
\dl{\textsc{Stage.} Each test sets a hypothesis $H_1$ against its complement $H_0$ and states its prior where it is run; the evidence is the posterior probability $p=\Pr(H_1\mid y)$, or, where two models are compared, the Bayes factor $B_{10}$, which under equal prior odds gives $p=\frac{B_{10}}{1+B_{10}}$.}{\cite{kass1995}}
\dl{\textsc{Rule.} $p\ge0.95\Rightarrow$ supported; $p\le0.05\Rightarrow$ contradicted; $0.05<p<0.95\Rightarrow$ unresolved. For a Bayes factor the same thresholds become $B_{10}\ge19$ and $B_{10}\le\frac{1}{19}$.}{\cite{kass1995}}
\dl{\textsc{Oath} (checks before verdicts). A verdict is drawn only from a model that passes its own checks, which are stated beside the test: its distributional and dependence assumptions, convergence where it is sampled ($\hat R\le1.01$, effective sample size $\ge400$), and calibration on held-out data; a model that fails them returns no verdict, whatever its posterior says.}{\S\S1--4 screens}
\dl{\textsc{Note} (descriptive results). A figure or table that carries no posterior is marked Descriptive; its judgement states a contrast and its size, never a verdict.}{}
\dl{\textsc{Status.} Where each question of the study stands, in plain terms and with the route to its evidence, is set out in the guide for readers; the hypothesis and prior of each test are stated in the section that runs it.}{\hyperref[sec:purpose]{Guide for readers}\dqed}
\end{derivation}
"""
BIB = r"""\bibitem{kass1995} R. E. Kass and A. E. Raftery, ``Bayes factors,'' \emph{J. Amer. Stat. Assoc.}, vol.~90, no.~430, pp.~773--795, 1995."""
CL = "% v7.100co (2026-10-18, chat v1.0.29): Table 1 (tab:programme) withdrawn to the project notes; its one rule used throughout becomes the grading panel dr:grade after the abbreviations table; every reference to tab:programme rerouted (grading rule or guide for readers); bibitem kass1995."
def float_span(t, k):
    b = max(t.rfind("\\begin{table}", 0, k), t.rfind("\\begin{table*}", 0, k)); 
    if b < 0: return None
    star = t.startswith("\\begin{table*}", b); end = "\\end{table*}" if star else "\\end{table}"; e = t.find(end, k)
    return (b, e + len(end)) if e > 0 else None
def apply(t):
    log = []; pos = None
    k = t.find("\\label{tab:programme}")
    if k >= 0:
        sp = float_span(t, k)
        if sp: 
            if SAVE: os.makedirs("tex_staged", exist_ok=True); open("tex_staged/programme_table_old_v1.md", "w", encoding="utf-8").write("# Table 1 (tab:programme) as withdrawn by v7.100co\n\n```tex\n" + t[sp[0]:sp[1]] + "\n```\n")
            t = t[:sp[0]] + t[sp[1]:]; pos = sp[0]; log.append("E1 Table 1 removed (saved to tex_staged/programme_table_old_v1.md)")
        else: log.append("SKIP E1: float around tab:programme not found")
    else: log.append("E1: already (no tab:programme)")
    if "\\label{dr:grade}" in t: log.append("E2: already")
    else:
        m = None
        for mm in re.finditer(r"\\caption\{[^}]*[Aa]bbreviation|\\label\{(?:tab|t):[^}]*(?:abbr|acronym|gloss|notation)[^}]*\}", t): m = mm; break
        sp = float_span(t, m.start()) if m else None
        if sp: t = t[:sp[1]] + "\n" + PANEL + t[sp[1]:]; log.append("E2 grading panel inserted after the abbreviations table")
        elif pos is not None: t = t[:pos] + PANEL + t[pos:]; log.append("E2 abbreviations table not found: grading panel placed at Table 1's old position")
        else: log.append("SKIP E2: no anchor")
    n1 = len(re.findall(r"L(\d) of \\tabref\{tab:programme\}", t)); t = re.sub(r"L(\d) of \\tabref\{tab:programme\}", r"link L\1 of the \\hyperref[sec:purpose]{guide for readers}", t)
    n2 = len(re.findall(r"the decision rule of \\tabref\{tab:programme\}", t)); t = t.replace("the decision rule of \\tabref{tab:programme}", "\\hyperref[dr:grade]{the grading rule}")
    n3 = len(re.findall(r"(?:\\tabref|Table~\\ref|\\ref)\{tab:programme\}", t)); t = re.sub(r"(?:\\tabref|Table~\\ref|\\ref)\{tab:programme\}", r"\\hyperref[dr:grade]{the grading rule}", t)
    log.append(f"E3 references rerouted: {n1} link-to-guide, {n2} decision-rule, {n3} other; left: {t.count('tab:programme')}")
    if "\\bibitem{kass1995}" in t: log.append("E4 bibitem kass1995: already")
    else:
        b = t.find("\\bibitem{rubin1981}"); b = t.find("\n", b) + 1 if b >= 0 else t.find("\\end{thebibliography}")
        if b > 0: t = t[:b] + BIB + "\n" + t[b:]; log.append("E4 bibitem kass1995 added")
        else: log.append("SKIP E4: no bib anchor")
    if "% v7.100co" not in t:
        L = t.split("\n"); h = [i for i, x in enumerate(L) if x.startswith("% v7.100")]
        if h: L.insert(h[-1] + 1, CL); t = "\n".join(L); log.append("changelog")
    return t, log
def selftest():
    fx = ("% v7.100cn x\n\\begin{table}\\caption{Abbreviations used.}\\label{tab:abbr}\\end{table}\nPURPOSE\n"
          "\\begin{table*}\\caption{Programme.}\\label{tab:programme}\\begin{tabular}{ll}L1 & x\\end{tabular}\\end{table*}\nAFTER\n"
          "see the decision rule of \\tabref{tab:programme}; L1 of \\tabref{tab:programme}; and \\tabref{tab:programme} again.\n\\bibitem{rubin1981} D.\n\\bibitem{z} Z.\n")
    t, log = apply(fx); assert not any(l.startswith("SKIP") for l in log), log
    assert "tab:programme" not in t.split("% v7.100co")[0] + t.split("% v7.100co")[1].split("\n", 1)[1], t
    assert t.index("\\label{tab:abbr}") < t.index("\\label{dr:grade}") < t.index("PURPOSE") and "Programme." not in t and "link L1 of the \\hyperref[sec:purpose]" in t and t.count("\\hyperref[dr:grade]{the grading rule}") == 2
    t2, _ = apply(t); assert t2 == t
    prose = re.sub(r"\\(?:cite|hyperref|repofile)(?:\[[^]]*\])?\{[^}]*\}", " ", re.sub(r"\$.*?\$", " ", PANEL, flags=re.S)).lower()
    for w in ("register", "ledger", "carry", " say ", "matter", " name ", " read ", "survive", " close "): assert w not in prose, w
    assert PANEL.count("{") == PANEL.count("}") and not re.search(r"[A-Za-z]/[A-Za-z]", prose)
    fx2 = fx.replace("\\caption{Abbreviations used.}\\label{tab:abbr}", "\\caption{Sites.}\\label{tab:geo}"); t3, log3 = apply(fx2)
    assert any("old position" in l for l in log3) and t3.index("\\label{dr:grade}") < t3.index("AFTER")
    print("selftest ok: Table 1 withdrawn; grading panel after the abbreviations table (fallback: old position); 3 references rerouted, none left; bibitem; idempotent; banned tokens absent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    SAVE = True; raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
