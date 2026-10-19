#!/usr/bin/env python
"""patch_openwin_v013.py (2026-10-19, CEAR v1.0.30): hh_opening_windows v0.1.2 -> v0.1.3: the decay grid gains 365 days, because the 1002 fits put
0.89-0.95 of their tau mass on the 180-day edge (METHOD_NOTES FG). Idempotent."""
import sys
F = "hh_opening_windows.py"; OLD = "TAUS = (14, 30, 60, 90, 180)"; NEW = "TAUS = (14, 30, 60, 90, 180, 365)"
def apply(s):
    if "v0.1.3" in s[:300]: return s, ["already applied"]
    assert OLD in s, "anchor absent"; s = s.replace(OLD, NEW, 1).replace("hh_opening_windows.py v0.1.2 (", "hh_opening_windows.py v0.1.3 (tau grid to 365; ", 1); return s, ["TAUS -> 365", "version"]
def selftest():
    s, log = apply("hh_opening_windows.py v0.1.2 (\n" + OLD); assert NEW in s; s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]; print("selftest ok")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); print(log)
