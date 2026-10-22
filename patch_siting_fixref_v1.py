# patch_siting_fixref_v1.py -- 2026-10-21 CEAR v1.0.33 (turn 24). D20: the turn-23 compile reported "Hyper reference `dr:redline' on page 34 undefined" at input
# line 1327 (the Status line of the siting-on box). The redlining derivation's real label is read from the TeX, never guessed: the first \label{...} whose
# key contains 'redlin' or 'lane' (case-insensitive) and that stands inside a derivation environment or within 400 characters after one opens; if none is
# found the hyperref is replaced by a \secref to the admissible-statements section so no dangling link remains. Guard: refuses when the bad key is absent.
import re, sys, shutil
p = "hh_preliminary_analysis.tex"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
bad = r"\hyperref[dr:redline]{the redlining derivation}"
if bad not in s: sys.exit("dr:redline hyperref not present; nothing to do")
labels = [(m.group(1), m.start()) for m in re.finditer(r"\\label\{([^}]*)\}", s)]
cands = [(k, i) for k, i in labels if re.search(r"redlin|lane", k, re.I)]
pick = None
for k, i in cands:
    before = s[max(0, i - 400):i]
    if "\\begin{derivation}" in before or k.startswith("dr:"): pick = k; break
print("candidate labels:", [k for k, _ in cands], "->", pick or "none")
new = (f"\\hyperref[{pick}]{{the redlining derivation}}" if pick else r"the redlining statements of \secref{sec:admissible}{\S8 Admissible Statements}")
s = s.replace(bad, new, 1)
shutil.copy(p, p + ".bak_fixref"); open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("replaced:", bad, "->", new)
