#!/usr/bin/env python
"""patch_banlist_audit_v011.py -- hh_tex_banlist_audit.py v0.1 -> v0.1.1: refuse a non-.tex argument (v1.0.25 passed the stdout name as the
TeX path, so the audit ran on an empty file and crashed on an empty slash frame) and guard empty frames. Idempotent."""
P = "hh_tex_banlist_audit.py"; s = open(P, encoding="utf-8").read()
old = 'L = open(path, encoding="utf-8").read().split("\\n"); B = ban_rows(L); S = slash_rows(L);'
new = ('import sys as _s\n    if not path.lower().endswith(".tex"): _s.exit("usage: python hh_tex_banlist_audit.py [file.tex] > stdout.txt")\n'
       '    L = open(path, encoding="utf-8").read().split("\\n"); B = ban_rows(L); S = slash_rows(L)\n'
       '    B = B if len(B) else pd.DataFrame(columns=["token", "cls", "line", "sentence"]); S = S if len(S) else pd.DataFrame(columns=["cls", "line", "context"]);')
if "v0.1.1 guard" in s: print("already patched")
elif s.count(old) == 1: open(P, "w", encoding="utf-8").write(s.replace(old, new + "  # v0.1.1 guard")); print("patched hh_tex_banlist_audit.py -> v0.1.1")
else: print("SKIP: anchor found %d times" % s.count(old))
