#!/usr/bin/env python
r"""hh_pushdoc.py v0.1 (2026-10-18, CEAR v1.0.29) -- the one-liner after every run: push the document set, then mirror it to Dropbox.
Document set (always): hh_preliminary_analysis.tex, cear_8903_prelim.pdf, prelim_log.txt, literature/READING_NOTES_v1.md,
literature/METHOD_NOTES_v1.md; plus every extra path given on the command line (run outputs, tex_staged saves). Files that do not exist
are skipped with a note, never invented. Step 1 calls hh_stage.py --push with that list (hh_stage keeps its own staging rules).
Step 2, only if the push succeeded and CEAR_DBX is set (setx CEAR_DBX "<Dropbox>\...\cear_8903"): copies the same files into
%CEAR_DBX%\repo_mirror\ with their repo-relative paths, so the Dropbox desktop client syncs them; nothing whose path contains 'creds' is copied.
Usage: python hh_pushdoc.py -m "2026-10-18 CEAR v1.0.29: ...; TL run" [extra paths ...]   |  python hh_pushdoc.py --selftest"""
import argparse, os, shutil, subprocess, sys
DOC = ["hh_preliminary_analysis.tex", "cear_8903_prelim.pdf", "prelim_log.txt", os.path.join("literature", "READING_NOTES_v1.md"), os.path.join("literature", "METHOD_NOTES_v1.md")]
def files(extra, root="."):
    out, miss = [], []
    for f in DOC + list(extra):
        if "creds" in f.lower(): miss.append(f + " (refused: creds)"); continue
        (out if os.path.exists(os.path.join(root, f)) else miss).append(f)
    return out, miss
def mirror(fs, dbx, root="."):
    n = 0
    for f in fs:
        dst = os.path.join(dbx, "repo_mirror", f); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(os.path.join(root, f), dst); n += 1
    return n
def run(msg, extra, root=".", stage=None):
    fs, miss = files(extra, root)
    for m in miss: print("skip (not found):", m)
    cmd = [sys.executable, stage or "hh_stage.py", "--push", "-m", msg] + fs; r = subprocess.run(cmd, cwd=root); print("hh_stage exit", r.returncode)
    if r.returncode != 0: print("push failed: Dropbox mirror not attempted"); return r.returncode
    dbx = os.environ.get("CEAR_DBX")
    if not dbx: print("CEAR_DBX not set: Dropbox mirror skipped (setx CEAR_DBX \"<Dropbox path>\\cear_8903\")"); return 0
    print(f"mirrored {mirror(fs, dbx, root)} files to {os.path.join(dbx, 'repo_mirror')}"); return 0
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "literature")); dbx = tempfile.mkdtemp()
    for f in ["hh_preliminary_analysis.tex", "prelim_log.txt", os.path.join("literature", "READING_NOTES_v1.md"), "met_out.csv", "dropbox_creds.txt"]: open(os.path.join(d, f), "w").write("x")
    open(os.path.join(d, "stub_stage.py"), "w").write("import sys; open('staged.txt','w').write(' '.join(sys.argv[1:]))")
    os.environ["CEAR_DBX"] = dbx; code = run("msg", ["met_out.csv", "dropbox_creds.txt"], root=d, stage="stub_stage.py")
    staged = open(os.path.join(d, "staged.txt")).read(); m = os.path.join(dbx, "repo_mirror")
    assert code == 0 and "met_out.csv" in staged and "creds" not in staged and "cear_8903_prelim.pdf" not in staged, staged
    assert os.path.exists(os.path.join(m, "met_out.csv")) and os.path.exists(os.path.join(m, "literature", "READING_NOTES_v1.md")) and not os.path.exists(os.path.join(m, "dropbox_creds.txt"))
    print("selftest ok: document set + extras staged, missing files skipped, creds refused, Dropbox mirror written with repo paths")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("-m", required=True); ap.add_argument("extra", nargs="*"); a = ap.parse_args(); sys.exit(run(a.m, a.extra))
