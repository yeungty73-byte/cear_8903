r"""patch_v7100c.py v2 -- 2026-10-13 CEAR v1.0.19: v7.100b -> v7.100c. The four `Suppressing empty link' warnings.
The assumption environment is unnumbered, so \label{a:trend} stores an empty counter and `A\ref{a:trend}' prints a bare `A' with an empty
link. The document anchors each assumption with \hypertarget{asm:An}; whichever preamble macro links to hyperlink{asm:...} is the badge,
and the body sites become that badge. v2: the macro is found by what it does, not by its name or definition form.
Usage: python patch_v7100c.py
"""
import hashlib, re
P = "hh_preliminary_analysis.tex"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100b:" in s and "% v7.100c:" not in s, f"not v7.100b ({h0})"
pre = s.split("\\begin{document}", 1)[0]
m = re.search(r"\\(?:newcommand|renewcommand|providecommand|def|NewDocumentCommand|DeclareRobustCommand|newrobustcmd)\*?\s*\{?\\(\w+)\}?[^\n]*hyperlink\{asm:", pre)
assert m, "no preamble macro links to hyperlink{asm:...}; paste the output of  findstr /N /C:\"asm:\" hh_preliminary_analysis.tex"
ASM = m.group(1); print("assumption badge macro:", "\\" + ASM)
MAP = {"a:sector": "A1", "a:trend": "A2", "a:bg": "A3", "a:inst": "A4"}
for lab in MAP: assert ("\\label{" + lab + "}") in s, f"label {lab} not found"
n = 0
def rep(mm):
    global n; n += 1; return "\\" + ASM + "{" + MAP[mm.group(1)] + "}"
s2 = re.sub(r"A\\ref\{(a:(?:sector|trend|bg|inst))\}", rep, s)
assert n >= 4, f"expected at least 4 sites, found {n}"
s2 = s2.replace("% v7.100b:", f"% v7.100c: A\\ref{{a:...}} -> \\{ASM}{{An}} at {n} sites (the four empty-link warnings; the assumption number now prints).\n% v7.100b:", 1)
open(P, "w", encoding="utf-8", newline="\n").write(s2)
print(f"v7.100b {h0} -> v7.100c {hashlib.sha1(s2.encode()).hexdigest()[:12]}, {len(s2)} chars; {n} sites")
