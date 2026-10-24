r"""patch_v7100a.py -- 2026-10-13 CEAR v1.0.19: v7.100 -> v7.100a. The document loads the `cite' package, not natbib, so the 24
`\citep[...]{key}' calls in the new 8.6.1 were undefined control sequences (the 24 errors of the first Overleaf run). Each becomes
`\cite[...]{key}', which the cite package typesets as [n, p.~x]. No other change. Refuses any file that is not v7.100 with exactly 24 \citep.
Usage: python patch_v7100a.py
"""
import hashlib, re
P = "hh_preliminary_analysis.tex"; s = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(s.encode()).hexdigest()[:12]
assert "% v7.100 (2026-10-13" in s, f"not v7.100 ({h0})"
n = s.count("\\citep["); assert n == 24 and s.count("\\citet") == 0, f"expected 24 \\citep and no \\citet, found {n} / {s.count(chr(92)+'citet')}"
s2 = s.replace("\\citep[", "\\cite[").replace("% v7.100 (2026-10-13", "% v7.100a: \\citep -> \\cite (24 sites; the document uses the cite package, not natbib).\n% v7.100 (2026-10-13", 1)
open(P, "w", encoding="utf-8", newline="\n").write(s2)
print(f"v7.100 {h0} -> v7.100a {hashlib.sha1(s2.encode()).hexdigest()[:12]}, {len(s2)} chars; \\citep left: {s2.count(chr(92)+'citep')}")
