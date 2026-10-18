#!/usr/bin/env python
"""hh_mirror_pdf.py v0.1 (2026-10-18, CEAR v1.0.30): after every build, copy the knitted document set into the Dropbox CEAR folder itself
(not a mirror subfolder), so the Dropbox client syncs it. Destination: the CEAR_DBX environment variable, or --dest. Files: cear_8903_prelim.pdf,
prelim_log.txt, hh_preliminary_analysis.tex. A missing source is skipped and reported; the destination is created if absent; a copy is
verified by size. Never touches git. Usage: python hh_mirror_pdf.py [--dest DIR] | --selftest"""
import os, shutil, sys, argparse
FILES = ("cear_8903_prelim.pdf", "prelim_log.txt", "hh_preliminary_analysis.tex")
def mirror(dest, files=FILES, src="."):
    if not dest: print("no destination: setx CEAR_DBX \"<Dropbox>\\...\\CS8903_CEAR\" or pass --dest"); return 2
    os.makedirs(dest, exist_ok=True); n = 0
    for f in files:
        p = os.path.join(src, f)
        if not os.path.isfile(p): print("skip (not found)", f); continue
        q = os.path.join(dest, f); shutil.copy2(p, q)
        ok = os.path.getsize(p) == os.path.getsize(q); n += ok; print(("mirrored " if ok else "SIZE MISMATCH ") + f, "->", dest)
    print("%d of %d files in %s" % (n, len(files), dest)); return 0 if n else 1
def selftest():
    import tempfile; s, d = tempfile.mkdtemp(), os.path.join(tempfile.mkdtemp(), "CS8903_CEAR")
    open(os.path.join(s, FILES[0]), "wb").write(b"%PDF" * 100); open(os.path.join(s, FILES[1]), "w").write("log")
    assert mirror(d, src=s) == 0 and os.path.getsize(os.path.join(d, FILES[0])) == 400 and not os.path.exists(os.path.join(d, FILES[2]))
    assert mirror("", src=s) == 2; print("selftest ok: two copied with sizes verified, one missing skipped, destination created, empty destination refused")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--dest", default=os.environ.get("CEAR_DBX", "")); a = ap.parse_args(); sys.exit(mirror(a.dest))
