# hh_inbox_unpack.py v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 16). Unpack a perplexity_inbox_*.md bundle into the repo working tree.
# Bundle format: blocks starting with a line "=== FILE: <relpath> ===" and ending at the next marker or EOF. Existing files are overwritten
# (carte blanche on exports); written paths are printed. Usage: python hh_inbox_unpack.py "<path to bundle .md>"
import sys, os, re
src = open(sys.argv[1], encoding="utf-8").read(); parts = re.split(r"^=== FILE: (.+?) ===\r?\n", src, flags=re.M)
for rel, body in zip(parts[1::2], parts[2::2]):
    rel = rel.strip().replace("/", os.sep); os.makedirs(os.path.dirname(rel) or ".", exist_ok=True)
    open(rel, "w", encoding="utf-8", newline="\n").write(body.rstrip("\n") + "\n"); print("wrote", rel, len(body), "chars")
