#!/usr/bin/env python
r"""patch_v7100cr.py -- TeX v7.100cr (2026-10-18, CEAR v1.0.29).
E1 preamble: colour bblink and the macros \lnk{k} (badge 'Lk', links to the guide for readers) and \gradebadge (badge 'rule', links to
   the grading panel), inserted before \begin{document}.
E2 every bare L1..L5 in running text becomes \lnk{1}..\lnk{5}; comment lines, inline math, \label, \ref and \repofile arguments untouched.
E3 'clock' wording: the dose-cone judgement, the coincidence-test takeaway, the neutral-slice judgement and two prose sites now speak of
   the daily influx of traffic; H_clock becomes H_influx. Any 'clock' left outside comments is listed for review, not changed.
Idempotent; CRLF kept. Usage: python patch_v7100cr.py [selftest]"""
import re, sys
TEX = "hh_preliminary_analysis.tex"
PRE = r"""% v7.100cr link badges: the five links of the argument (L1-L5) and the grading rule get one clickable badge style, filled like the
% judgement badge so they cannot be mistaken for the framed A, C, R, M and D labels. Fill 6E4A2E (APTN Envision News palette, a
% low-chroma earth brown): of the palette colours with white-text contrast >= 4.5 it has the largest CIELAB distance to every house
% text colour (Delta E76 = 37.6, nearest bbcrimson), and white on it reaches 7.8.
\definecolor{bblink}{HTML}{6E4A2E}
\newcommand{\lnkbadge}[1]{{\setlength{\fboxsep}{1pt}\colorbox{bblink}{\textcolor{white}{\textsf{\textbf{\scriptsize #1}}}}}}
\DeclareRobustCommand{\lnk}[1]{\hyperref[sec:purpose]{\lnkbadge{L#1}}}
\DeclareRobustCommand{\gradebadge}{\hyperref[dr:grade]{\lnkbadge{rule}}}
\AtBeginDocument{\pdfstringdefDisableCommands{\def\lnk#1{L#1}\def\gradebadge{rule}}}
"""
REPL = [('$H_{\\mathrm{clock}}$', '$H_{\\mathrm{influx}}$'), ("counted trucks keep the receptors' daily clock without a plume's upwind--downwind signature", "the receptors' excess rises and falls with the daily influx of trucks, without a plume's upwind--downwind signature"), ('is the shared daily clock, not a road dose', 'is the shared daily influx of traffic, not a road dose'), ('the coincidence is a shared clock, not a plume', 'the coincidence is a shared daily influx of traffic, not a plume'), ('shows to be a shared clock and not a plume', 'shows to be a shared daily influx of traffic and not a plume'), ('a shared clock or a second source', 'a shared daily influx or a second source')]
CL = "% v7.100cr (2026-10-18, chat v1.0.29): link badges (bblink 6E4A2E) for L1-L5 and the grading rule, clickable to the guide and the grading panel; 'daily clock' wording replaced by the daily influx of traffic."
TOK = re.compile(r"(?<![A-Za-z0-9\\{}:_\-])L([1-5])(?![0-9A-Za-z_}])")
PROTECT = re.compile(r"(\$[^$]*\$|\\(?:label|ref|eqref|tabref|secref|repofile|hyperref)\s*(?:\[[^\]]*\])?\{[^}]*\})")
def badge_line(line):
    if line.lstrip().startswith("%"): return line, 0
    parts = PROTECT.split(line); n = 0
    for i in range(0, len(parts), 2):
        parts[i], k = TOK.subn(r"\\lnk{\1}", parts[i]); n += k
    return "".join(parts), n
def apply(t):
    log = []
    if "\\DeclareRobustCommand{\\lnk}" in t: log.append("E1: already")
    else:
        b = t.find("\\begin{document}")
        if b < 0: log.append("SKIP E1: no \\begin{document}")
        else: t = t[:b] + PRE + t[b:]; log.append("E1 badge colour and macros defined")
    pre, sep, body = t.partition("\\begin{document}")
    L = body.split("\n"); n = 0
    for i, l in enumerate(L): L[i], k = badge_line(l); n += k
    t = pre + sep + "\n".join(L); log.append(f"E2 {n} bare link codes badged")
    m = 0
    for a, b in REPL:
        if a in t: t = t.replace(a, b); m += 1
    left = [i + 1 for i, l in enumerate(t.split("\n")) if "clock" in l and not l.lstrip().startswith("%")]
    log.append(f"E3 {m} 'clock' phrasings replaced; review lines still holding 'clock': {left[:12]}")
    if "% v7.100cr" not in t:
        Ls = t.split("\n"); h = [i for i, x in enumerate(Ls) if x.startswith("% v7.100")]
        if h: Ls.insert(h[-1] + 1, CL); t = "\n".join(Ls); log.append("changelog")
    return t, log
def selftest():
    fx = ("% v7.100cq x\n\\begin{document}\nL1 rests on $L1$ and \\label{L2x} \\ref{fig:L3}; see L4 and link L5 of the guide.\n"
          "% L1 in a comment\nthe coincidence is a shared clock, not a plume. $H_{\\mathrm{clock}}$ GPS clock drift.\nLw and L10 stay.\n")
    t, log = apply(fx)
    assert "\\lnk{1} rests on $L1$" in t and "\\label{L2x}" in t and "\\ref{fig:L3}" in t and "\\lnk{4}" in t and "link \\lnk{5}" in t, t
    assert "% L1 in a comment" in t and "L10 stay" in t and "shared daily influx of traffic" in t and "H_{\\mathrm{influx}}" in t and "GPS clock" in t
    assert t.index("\\DeclareRobustCommand{\\lnk}") < t.index("\\begin{document}")
    t2, log2 = apply(t); assert t2 == t, log2
    print("selftest ok: badges in prose only (math, labels, refs, comments, L10 untouched); clock phrasings replaced, others listed; idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(TEX, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(TEX, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
