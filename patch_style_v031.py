"""patch_style_v031.py -- hh_style.py v0.3 -> v0.3.1 (2026-10-15). The prose-wall rule counted a row of sixteen tick labels and two panel titles
sharing a baseline as walls; v0.3.1 splits a baseline into segments at gaps over 2 em (or 16 pt), ignores numeric tokens, and flags a segment
over 12 words. Tested on fig_network_profile v0.3 (clean) and the fixtures. Content-anchored; refuses to run twice."""
import sys
F = "hh_style.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "hh_style.py v0.3.1" in t: sys.exit("already v0.3.1 -- nothing done")
A = '    lines = {}\n    for w in pg.extract_words(keep_blank_chars=False):\n        lines.setdefault(round(w["top"]), []).append(w["text"])\n    walls = [(" ".join(v)[:40], len(v)) for v in lines.values() if len(v) > wall_words]\n    return wide, tight, walls'
N = '    lines = {}\n    for w in pg.extract_words(keep_blank_chars=False):\n        lines.setdefault(round(w["top"]), []).append(w)\n    walls = []\n    for v in lines.values():\n        v = sorted(v, key=lambda w: w["x0"]); seg = [v[0]]\n        for a, b in zip(v, v[1:]):\n            if b["x0"] - a["x1"] > 2.0 * a.get("size", 8) or b["x0"] - a["x1"] > 16: segs = seg; seg = [b]; walls += [(" ".join(x["text"] for x in segs)[:40], n)] if (n := sum(1 for x in segs if not re.fullmatch(r"[\\d.,%\\u2212-]+", x["text"]))) > wall_words else []\n            else: seg.append(b)\n        n = sum(1 for x in seg if not re.fullmatch(r"[\\d.,%\\u2212-]+", x["text"]))\n        if n > wall_words: walls.append((" ".join(x["text"] for x in seg)[:40], n))\n    return wide, tight, walls'
assert t.count(A) == 1, ("wall-rule anchor", t.count(A))
t = t.replace(A, N).replace("hh_style.py v0.3 (glyph-level VQA", "hh_style.py v0.3.1 (wall rule by segment; v0.3 glyph-level VQA", 1)
assert "hh_style.py v0.3.1" in t
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_style.py -> v0.3.1")
