# patch_notes_dedupe_v1.py -- 2026-10-22 CEAR v1.0.34 (turn 2). The turn-1 cmd block ran twice (d57c49b, 6fe382c), so note GY sits twice in both
# literature/READING_NOTES_v1.md and literature/METHOD_NOTES_v1.md. Keeps the first "## GY --" block of each file, drops later identical-letter blocks. Idempotent.
import re, sys
def dedupe(s, letter="GY"):
    parts = re.split(r"(?m)^(?=## [A-Z]{2} -- )", s); seen = False; out = []
    for p in parts:
        if p.startswith(f"## {letter} -- "):
            if seen: continue
            seen = True
        out.append(p)
    return "".join(out)
def fixture():
    s = "## GX -- a\nx\n## GY -- b\ny1\ny2\n## GY -- b\ny1\ny2\n"; t = dedupe(s); assert t == "## GX -- a\nx\n## GY -- b\ny1\ny2\n" and dedupe(t) == t, t; print("fixture passed: second GY block removed, idempotent")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    for p in ("literature/READING_NOTES_v1.md", "literature/METHOD_NOTES_v1.md"):
        raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n"); t = dedupe(s)
        n0, n1 = s.count("## GY -- "), t.count("## GY -- ")
        if t != s: open(p, "wb").write(t.replace("\n", eol).encode("utf-8"))
        print(f"{p}: GY blocks {n0} -> {n1}")
