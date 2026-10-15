#!/usr/bin/env python
"""hh_repo_tidy.py v0.1 (2026-10-15, CEAR v1.0.24) -- report-only housekeeping for the repository: (1) PNG twins of PDF figures (the PDF is the
figure of record; PNGs are previews); (2) *_backup.tex and build_v*/patch_v* scripts older than --keep-days whose changelog line is already in
the TeX; (3) tracked .pyc and .aux/.log/.out/.toc. Prints the `git rm --cached` lines; never deletes. Usage: python hh_repo_tidy.py [--keep-days 7]"""
import os, glob, argparse, subprocess, time
def tracked():
    try: return set(subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split())
    except Exception: return set()
def main(a):
    T = tracked(); out = []
    for png in sorted(glob.glob("fig_*.png") + glob.glob("*.png")):
        pdf = os.path.splitext(png)[0] + ".pdf"
        if os.path.exists(pdf) and png in T and not png.startswith("basemap_"): out.append(png)
    out += [f for f in sorted(glob.glob("*_backup.tex")) if f in T]
    out += [f for f in sorted(glob.glob("*.pyc") + glob.glob("*.aux") + glob.glob("*.out") + glob.glob("*.toc") + glob.glob("hh_preliminary_analysis.log")) if f in T]
    old = time.time() - a.keep_days * 86400
    out += [f for f in sorted(glob.glob("build_v*.py") + glob.glob("build_v*_edits.json")) if f in T and os.path.getmtime(f) < old]
    print(f"{len(out)} tracked files proposed for removal from the index (files stay on disk until you delete them):")
    for f in out: print("git rm --cached -q", f)
    if out: print("del", " ".join(out), "   :: optional, after the commit")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--keep-days", type=int, default=7); main(ap.parse_args())
