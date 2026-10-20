#!/usr/bin/env python
r"""hh_pushdoc.py v0.3 (2026-10-20, CEAR v1.0.32; P1 glob expansion, P2 inventory lookup) -- v0.2 (2026-10-19, CEAR v1.0.31) -- push the document set, then mirror ONLY the share set to the CEAR Dropbox folder.
v0.1 copied every pushed file into %CEAR_DBX%\repo_mirror\ with repo paths; that duplicated literature\, notes and run outputs the folder
already holds in its own layout and added ~20 MB of copies, which defeats the folder's purpose: the lean set TL shares with CEAR's team
(OCR'd, VQA'd, compressed PDFs; the prelim PDF; figure PDFs; the TeX). v0.2 rule M1: the share set is cear_8903_prelim.pdf,
hh_preliminary_analysis.tex and any extra path matching fig_*.pdf, copied flat into %CEAR_DBX% itself; nothing else is mirrored.
Rule M2: --retire-mirror removes %CEAR_DBX%\repo_mirror after checking that every file in it exists in the repo working tree (so nothing
is lost), and prints what it removed. Step 1 (push through hh_stage.py --push) is unchanged from v0.1.
Usage: python hh_pushdoc.py -m "..." [extra paths ...] [--retire-mirror]   |   python hh_pushdoc.py --selftest"""
import argparse, os, shutil, subprocess, sys, fnmatch
DOC = ["hh_preliminary_analysis.tex", "cear_8903_prelim.pdf", "prelim_log.txt", os.path.join("literature", "READING_NOTES_v1.md"), os.path.join("literature", "METHOD_NOTES_v1.md")]
SHARE = ["cear_8903_prelim.pdf", "hh_preliminary_analysis.tex"]
def expand(extra, root="."):
    """P1 glob expansion; P2 inventory lookup for a bare name that does not exist."""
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
    for f in DOC + list(dict.fromkeys(expand(list(extra), root))):
        if "creds" in f.lower(): miss.append(f + " (refused: creds)"); continue
        (out if os.path.exists(os.path.join(root, f)) else miss).append(f)
    return out, miss
def share_set(fs):
    return [f for f in fs if f in SHARE or fnmatch.fnmatch(os.path.basename(f), "fig_*.pdf")]
def mirror(fs, dbx, root="."):
    n = 0
    for f in share_set(fs):
        shutil.copy2(os.path.join(root, f), os.path.join(dbx, os.path.basename(f))); n += 1
    return n
def retire(dbx, root="."):
    m = os.path.join(dbx, "repo_mirror")
    if not os.path.isdir(m): print("repo_mirror absent; nothing to retire"); return 0
    missing = [os.path.relpath(os.path.join(dp, f), m) for dp, _, fs in os.walk(m) for f in fs if not os.path.exists(os.path.join(root, os.path.relpath(os.path.join(dp, f), m)))]
    if missing: print("repo_mirror kept: these files are not in the repo tree:", missing); return 1
    k = sum(len(fs) for _, _, fs in os.walk(m)); shutil.rmtree(m); print(f"repo_mirror retired: {k} duplicate files removed from {m}"); return 0
def run(msg, extra, root=".", stage=None, retire_mirror=False):
    fs, miss = files(extra, root)
    for x in miss: print("skip (not found):", x)
    cmd = [sys.executable, stage or "hh_stage.py", "--push", "-m", msg] + fs; r = subprocess.run(cmd, cwd=root); print("hh_stage exit", r.returncode)
    if r.returncode != 0: print("push failed: Dropbox mirror not attempted"); return r.returncode
    dbx = os.environ.get("CEAR_DBX")
    if not dbx: print("CEAR_DBX not set: Dropbox mirror skipped"); return 0
    print(f"mirrored {mirror(fs, dbx, root)} share-set files into {dbx} (prelim PDF, TeX, fig_*.pdf only)")
    if retire_mirror: retire(dbx, root)
    return 0
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "literature")); dbx = tempfile.mkdtemp()
    for f in ["hh_preliminary_analysis.tex", "cear_8903_prelim.pdf", "prelim_log.txt", os.path.join("literature", "READING_NOTES_v1.md"), "met_out.csv", "fig_ladder.pdf", "dropbox_creds.txt"]: open(os.path.join(d, f), "w").write("x")
    os.makedirs(os.path.join(dbx, "repo_mirror", "literature")); open(os.path.join(dbx, "repo_mirror", "literature", "READING_NOTES_v1.md"), "w").write("x")
    open(os.path.join(d, "stub_stage.py"), "w").write("import sys; open('staged.txt','w').write(' '.join(sys.argv[1:]))")
    os.environ["CEAR_DBX"] = dbx; code = run("msg", ["met_out.csv", "fig_ladder.pdf", "dropbox_creds.txt"], root=d, stage="stub_stage.py", retire_mirror=True)
    staged = open(os.path.join(d, "staged.txt")).read()
    assert code == 0 and "met_out.csv" in staged and "creds" not in staged, staged
    got = sorted(os.listdir(dbx)); assert got == ["cear_8903_prelim.pdf", "fig_ladder.pdf", "hh_preliminary_analysis.tex"], got
    print("selftest ok: push list unchanged, share set only (PDF, TeX, fig_*.pdf) copied flat, notes and CSVs not mirrored, repo_mirror retired after the existence check")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("-m", required=True); ap.add_argument("extra", nargs="*"); ap.add_argument("--retire-mirror", action="store_true")
    a = ap.parse_args(); sys.exit(run(a.m, a.extra, retire_mirror=a.retire_mirror))
