# patch_radius_v013.py -- 2026-10-23 CEAR v1.0.34 (turn 6). hh_reading_radius.py v0.1.2 -> v0.1.3: rule R4b applies to a dense page with at least TWO line breaks
# (v0.1.2 asked for three, so a two-paragraph page stayed one paragraph: the Zhu 2002 excerpt gave 8 paragraphs for 17 under the relaxed rule). Anchor exact; idempotent.
import sys, shutil
P = "hh_reading_radius.py"; A = 'if len(blocks) == 1 and b.count("\\n") >= 3: blocks = split_dense(b)'; B = 'if len(blocks) == 1 and b.count("\\n") >= 2: blocks = split_dense(b)   # R4b, v0.1.3: two line breaks suffice'
def apply(s):
    if B in s: return None, "already at v0.1.3"
    if A not in s: return None, "anchor not found"
    return s.replace(A, B, 1).replace("hh_reading_radius.py v0.1.2 (", "hh_reading_radius.py v0.1.3 (R4b threshold two line breaks) -- v0.1.2 (", 1), "patched -> hh_reading_radius v0.1.3"
def fixture():
    s, m = apply("x\n    " + A + "\ny"); assert s and ">= 2" in s, m; s2, m2 = apply(s); assert s2 is None and "already" in m2; print("fixture passed: threshold 3 -> 2, idempotent")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    s0 = open(P, encoding="utf-8").read(); s, m = apply(s0)
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_v012"); open(P, "w", encoding="utf-8", newline="").write(s); print(m)
