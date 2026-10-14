r"""patch_v7100h3.py -- 2026-10-13 CEAR v1.0.20: repair of v7.100h (rev 2) -> v7.100h rev 3.
The compile of rev 2 gave two errors at l.1470 ("Argument of \dlw has an extra }", "Paragraph ended before \dlw was complete").
Cause: the coupling \dlw{...} that begins on L1467 runs over several source lines (TL's findstr showed the line ending at
"... at $"), and rev 2 inserted the new \dlw line after L1467, i.e. inside that argument. This script removes the inserted
line and re-inserts it after the line on which the panel's existing "Multiprocess test." \dlw argument closes (brace depth
returns to zero), so the two multiprocess lines sit together. Refuses any file that is not v7.100h rev 2 (389,742 chars,
sha1 6ec25e57170b). Adds a one-line changelog note under the v7.100h line.
"""
import re, hashlib, sys
P = sys.argv[1] if len(sys.argv) > 1 else "hh_preliminary_analysis.tex"
t = open(P, encoding="utf-8").read().replace("\r\n", "\n")
h0 = hashlib.sha1(t.encode()).hexdigest()[:12]
assert (len(t), h0) == (389742, "6ec25e57170b"), f"input is not v7.100h rev 2: {len(t)} {h0}"
L = t.split("\n")
k = [i for i, l in enumerate(L) if l.startswith("\\dlw{Multiprocess form (Queen--Albers")]
assert len(k) == 1, f"inserted line found {len(k)} times"
body = L.pop(k[0]).replace("\\dlw{Multiprocess form (Queen--Albers \\S6):", "\\dlw{Multiprocess test, Louisville arc (Queen--Albers \\S6):")
def depth(s): return len(re.findall(r"(?<!\\)\{", s)) - len(re.findall(r"(?<!\\)\}", s))
m = [i for i, l in enumerate(L) if "Multiprocess test." in l and i > 1400]
assert m, "existing 'Multiprocess test.' dlw line not found"
s = m[0]
while s > 0 and not L[s].lstrip().startswith("\\dlw{"): s -= 1
assert L[s].lstrip().startswith("\\dlw{"), "could not find the \\dlw opening the Multiprocess test line"
d = 0; e = s
while True:
    d += depth(L[e])
    if d <= 0: break
    e += 1; assert e < len(L), "unbalanced braces scanning the Multiprocess test dlw"
L.insert(e + 1, body)
j = next(i for i, l in enumerate(L) if l.lstrip().startswith("% v7.100h:"))
L.insert(j + 1, "% v7.100h rev 3: the Louisville-arc dlw line moved out of the multi-line coupling argument (rev 2 split it: two errors at l.1470) to follow the existing Multiprocess test line.")
out = "\n".join(L); open(P, "w", encoding="utf-8", newline="\n").write(out)
print(f"v7.100h rev2 {h0} -> rev3 {hashlib.sha1(out.encode()).hexdigest()[:12]}, {len(out)} chars; dlw line moved from L{k[0]+1} to after L{e+1} (opened at L{s+1})")
