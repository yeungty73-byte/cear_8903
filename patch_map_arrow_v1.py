"""patch_map_arrow_v1.py v1.0 -- 2026-12-11. Corrects the direction of the rust PM2.5-anomaly arrows in hh_map.py (Fig. 1, slide 3).
The legend says the anomaly arrives from the WSW-W (255 deg, meteorological 'from' convention). The old line put each arrow's tail
7 km to the ENE of the sensor, so the arrow pointed toward the WSW. The corrected line puts the tail 7 km to the WSW and the head
on the sensor, so the arrow shows air arriving from the WSW. Nothing else in hh_map.py changes; no data file depends on this line.
Usage: python patch_map_arrow_v1.py            patch hh_map.py (backup hh_map.py.bak_arrow), then run it to rebuild fig_map
       python patch_map_arrow_v1.py --nopatchrun  patch only
       python patch_map_arrow_v1.py --selftest
"""
import os, sys, shutil, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
OLD = "(lo - klon(7) * np.sin(th), la - klat(7) * np.cos(th))"
NEW = "(lo + klon(7) * np.sin(th), la + klat(7) * np.cos(th))"

def tail(lo, la, sign, deg=255.0, km=7.0):
    th = np.radians(deg); klon = km / (111.32 * np.cos(np.radians(32.1))); klat = km / 110.57
    return lo + sign * klon * np.sin(th), la + sign * klat * np.cos(th)

def selftest():
    lo, la = -81.12134, 32.090885
    x, y = tail(lo, la, +1); assert x < lo and y < la, (x, y)      # corrected tail lies west and south of the sensor (WSW)
    x, y = tail(lo, la, -1); assert x > lo and y > la, (x, y)      # old tail lay east and north of the sensor (ENE)
    assert OLD != NEW and OLD.count("-") == 2 and NEW.count("-") == 0
    print("SELFTEST_PASSED: corrected tail is WSW of the sensor; old tail was ENE")

def patch():
    p = os.path.join(D, "hh_map.py"); s = open(p, encoding="utf-8").read()
    n_old, n_new = s.count(OLD), s.count(NEW)
    if n_old == 0 and n_new == 1: print("hh_map.py already patched; no change"); return False
    if n_old != 1 or n_new != 0: raise SystemExit(f"STOP: expected exactly one old arrow line and no new one; found old={n_old}, new={n_new}. hh_map.py left untouched.")
    shutil.copy2(p, p + ".bak_arrow")
    open(p, "w", encoding="utf-8", newline="").write(s.replace(OLD, NEW))
    t = open(p, encoding="utf-8").read()
    if t.count(NEW) != 1 or t.count(OLD) != 0 or len(t) != len(s): raise SystemExit("STOP: verification after write failed; restore hh_map.py.bak_arrow")
    print("hh_map.py patched; backup written to hh_map.py.bak_arrow"); return True

if __name__ == "__main__":
    selftest()
    if "--selftest" in sys.argv: sys.exit(0)
    patch()
    if "--nopatchrun" in sys.argv: sys.exit(0)
    r = subprocess.run([sys.executable, os.path.join(D, "hh_map.py")], cwd=D)
    print("hh_map.py exit code", r.returncode, "-> fig_map rebuilt" if r.returncode == 0 else "-> fig_map NOT rebuilt; existing figure retained")
    sys.exit(r.returncode)
