r"""build_v7100.py -- 2026-10-13 CEAR v1.0.19: hh_preliminary_analysis.tex v7.99 -> v7.100.
One anchored insertion: a new goal sub-subsection 8.6.1 (remedy classes and the decision rule, written from literature/READING_NOTES_v1.md
pages: Corburn, Gross et al., Bullard, UCC 2007, Viscelli) with a new float tab:remedy, placed after the 8.6 derivation panel and before
tab:measures. Nothing existing is altered. Refuses any input but v7.99 (374,279 chars, sha1 6e2b4972e77f). Checks that every cite key used
has a \bibitem in the file and that the body word audit stays at zero, and prints the result. Usage: python build_v7100.py
"""
import hashlib, re, sys
P = "hh_preliminary_analysis.tex"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert (len(s), h0) == (374279, "6e2b4972e77f"), f"input is not v7.99 ({len(s)}, {h0})"
BODY = open("literature/sec861_body_v1.tex", encoding="utf-8").read().replace("\r\n", "\n")
A = "\\end{derivation}\n\n\\begin{table*}[t]\\centering\\footnotesize\\caption{Measures that shape routing and dwell"
assert s.count(A) == 1, "8.6 anchor not found once"
keys = sorted(set(re.findall(r"\\cite[tp]?\[[^\]]*\]\{([^}]+)\}", BODY)) | set(re.findall(r"\\cite[tp]?\{([^}]+)\}", BODY)))
missing = [k for k in keys if not re.search(r"\\bibitem(\[[^\]]*\])?\{" + re.escape(k) + r"\}", s)]
assert not missing, f"cite keys without \\bibitem in the TeX: {missing}"
labels = sorted(set(re.findall(r"\\(?:tabref|secref)\{([^}]+)\}", BODY)))
nolabel = [l for l in labels if ("\\label{" + l + "}") not in s and l != "tab:remedy"]
assert not nolabel, f"referenced labels not defined: {nolabel}"
s2 = s.replace(A, "\\end{derivation}\n" + BODY + "\n\\begin{table*}[t]\\centering\\footnotesize\\caption{Measures that shape routing and dwell")
H = "\\mappedsubsection{8.6\\ \\ Environmental-justice decision}"
assert s2.count(H) == 1
s2 = s2.replace(H, "% v7.100 (2026-10-13, chat v1.0.19): 8.6.1 added after the 8.6 derivation panel -- remedy classes and the decision rule from READING_NOTES pages (Corburn, Gross, Bullard, UCC 2007, Viscelli); new tab:remedy. No other change.\n" + H)
body_only = s2.split("\\begin{document}", 1)[-1]
audit = {w: len(re.findall(r"\b" + w + r"\b", body_only, re.I)) for w in ("carry", "carries", "carried", "ledger", "owed")}
open(P, "w", encoding="utf-8", newline="\n").write(s2)
print(f"v7.99 {h0} -> v7.100 {hashlib.sha1(s2.encode()).hexdigest()[:12]}, {len(s2)} chars; keys {keys} all defined; labels ok; word audit {audit}")
