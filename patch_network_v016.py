#!/usr/bin/env python
"""patch_network_v016.py -- hh_network_shift.py v0.1.5 -> v0.1.6: log-grid Jacobian in the tau conditional (SBC finding, METHOD_NOTES CQ).
The tau step samples a 400-point log-spaced grid with weights proportional to the conditional density; a log-spaced grid is denser where
tau is small, so density-proportional weights tilt the draw by tau^-1 and pull tau down (hh_sbc_pool.py v0.1: rank mean 0.58-0.59, chi2 p<0.001
on all three se designs; with lp += log(grid) the ranks are uniform, p = 0.20-0.41).  Content-anchored on the lp line; refuses a second run."""
import re, sys, hashlib
P = "hh_network_shift.py"; t = open(P, encoding="utf-8").read()
if "v0.1.6" in t: print("already v0.1.6 -- nothing done"); sys.exit(0)
old = "ss = np.sum((th - mu) ** 2); lp = -n * np.log(grid) - ss / (2 * grid ** 2) + np.log(1 / (1 + (grid / scale) ** 2))"
new = old + " + np.log(grid)  # v0.1.6: log-grid Jacobian (hh_sbc_pool.py)"
assert t.count(old) == 1, ("anchor", t.count(old))
t = t.replace(old, new).replace('"""hh_network_shift.py v0.1.5', '"""hh_network_shift.py v0.1.6 (log-grid Jacobian in the tau conditional, SBC-calibrated)', 1)
open(P, "w", encoding="utf-8").write(t); print("hh_network_shift.py -> v0.1.6", hashlib.md5(t.encode()).hexdigest()[:12])
