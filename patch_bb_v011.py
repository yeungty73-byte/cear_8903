#!/usr/bin/env python
r"""patch_bb_v011.py -- hh_l1_bb.py v0.1 -> v0.1.1 (2026-10-18, CEAR v1.0.29).
Fault: after the laptop restart %DW% was unset, so --drakewell "" matched no station file and pandas raised 'No objects to concatenate'.
Fix: before loading, if --drakewell is empty or holds no 0000*.csv, fall back to open_data/ (the repo copy of the Drakewell station files)
and print which folder was used, so the provenance of every count is in the log. Idempotent. Usage: python patch_bb_v011.py [selftest]"""
import sys
F = "hh_l1_bb.py"
OLD = '    import importlib; j1 = importlib.import_module("hh_l1_joint"); cl = importlib.import_module("hh_l1_classes"); D, xy, Hc, Lc = cl.build(j1, a)'
NEW = ('    import glob\n    if not a.drakewell or not glob.glob(os.path.join(a.drakewell, "0000*.csv")):\n'
       '        print(f"drakewell folder {a.drakewell!r} has no 0000*.csv station files; using open_data/ (repo copy)"); a.drakewell = "open_data"\n'
       '    print("drakewell station files from", os.path.abspath(a.drakewell), ":", len(glob.glob(os.path.join(a.drakewell, "0000*.csv"))), flush=True)\n' + OLD)
def apply(t):
    if NEW in t: return t, "already"
    if t.count(OLD) != 1: return t, "SKIP: anchor found %d times" % t.count(OLD)
    return t.replace(OLD, NEW).replace("hh_l1_bb.py v0.1 (", "hh_l1_bb.py v0.1.1 (", 1), "edited: drakewell fallback to open_data/"
def selftest():
    fx = "hh_l1_bb.py v0.1 (x)\n" + OLD + "\n"; t, m = apply(fx); assert m.startswith("edited") and "v0.1.1" in t; t2, m2 = apply(t); assert t2 == t and m2 == "already"
    print("selftest ok: fallback inserted before loading, version tag raised, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(F, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n"); t2, m = apply(t); print(m)
    if t2 != t: open(F, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
