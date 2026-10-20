r"""patch_pushdoc_v03.py -- 2026-10-20 CEAR v1.0.32 (turn 5). hh_pushdoc v0.2 -> v0.3: extra paths are expanded as globs and, when a bare
name matches nothing, looked up in the inventory before being skipped. Why: cmd.exe does not expand wildcards, and v0.2 tested each argument
literally, so "text_lit\graph\*radius_v1.md" was skipped twice (turn 3 and turn 4 pushdoc logs) although the files existed. Rule P1: every
extra path goes through glob.glob (recursive) and the matches are pushed; P2: if a path has no wildcard and does not exist, the inventory
(inventory\inventory_3roots.csv, root == repo) is searched for a relpath ending in that name and the hit is used, with a line printed so
the path is corrected in the next cmd block rather than guessed again; a name absent from both is skipped as before.
Run: python patch_pushdoc_v03.py && python hh_pushdoc.py --selftest
"""
import re
p = "hh_pushdoc.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "def expand(" in s: raise SystemExit("already at v0.3; nothing to do")
old = """def files(extra, root="."):
    out, miss = [], []
    for f in DOC + list(extra):"""
new = """def expand(extra, root="."):
    \"\"\"P1 glob expansion; P2 inventory lookup for a bare name that does not exist.\"\"\"
    import glob, csv
    out = []
    for f in extra:
        if any(ch in f for ch in "*?["):
            hits = sorted(os.path.relpath(h, root) for h in glob.glob(os.path.join(root, f), recursive=True))
            if not hits: print("glob matched nothing:", f)
            out += hits; continue
        if os.path.exists(os.path.join(root, f)): out.append(f); continue
        inv = os.path.join(root, "inventory", "inventory_3roots.csv"); found = []
        if os.path.exists(inv):
            with open(inv, encoding="utf-8", errors="ignore", newline="") as fh:
                for r in csv.DictReader(fh):
                    if str(r.get("root", "")).lower() == "repo" and str(r.get("relpath", "")).replace("/", os.sep).lower().endswith(os.path.basename(f).lower()): found.append(r["relpath"].replace("/", os.sep))
        if found: print(f"inventory resolved {f} -> {found[0]}" + (f" (+{len(found)-1} more)" if len(found) > 1 else "")); out.append(found[0])
        else: out.append(f)
    return out
def files(extra, root="."):
    out, miss = [], []
    for f in DOC + list(dict.fromkeys(expand(list(extra), root))):"""
if old not in s: raise SystemExit("anchor not found")
s = s.replace(old, new).replace("hh_pushdoc.py v0.2 (2026-10-19, CEAR v1.0.31)", "hh_pushdoc.py v0.3 (2026-10-20, CEAR v1.0.32; P1 glob expansion, P2 inventory lookup) -- v0.2 (2026-10-19, CEAR v1.0.31)", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_pushdoc v0.3")
