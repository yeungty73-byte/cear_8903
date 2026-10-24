#!/usr/bin/env python
"""patch_transport_v012.py -- hh_transport_coincidence.py v0.1.1 -> v0.1.2. The per-hour back-trajectory loop called the segment distance
once per hour per 5-minute step (about 11,700 hours x up to 36 steps x 50-56 segments): roughly 7-15 minutes per road-line cell on a
laptop, about an hour for the six line cells. v0.1.2 advances every hour's parcel together (same steps, same stopping rule; checked equal
to the loop on 2,000 synthetic hours, about 250 times faster) and flushes every print, so the stdout file fills as cells finish."""
P = "hh_transport_coincidence.py"; s = open(P, encoding="utf-8").read()
NEW = 'def arrival(theta, u, road_xy, rec_xy, r0=300.0, tmax=3, dt_min=5):\n    """theta, u: hourly arrays (wind FROM, deg; m/s), index 0 = earliest hour. Returns tau hours (nan if no arrival within tmax) per hour.\n    v0.1.2: all hours advance together (vectorised); same steps, same stopping rule as the per-hour loop of v0.1.1."""\n    n = len(theta); tau = np.full(n, np.nan); steps = int(60 / dt_min); xs, ys = road_xy\n    th = np.radians(np.asarray(theta, float)); uu = np.asarray(u, float)\n    if seg_dist(np.array([rec_xy[0]]), np.array([rec_xy[1]]), xs, ys)[0] <= r0: return np.zeros(n)\n    x = np.full(n, float(rec_xy[0])); y = np.full(n, float(rec_xy[1])); alive = np.ones(n, bool); idx = np.arange(n); el = 0.0\n    for j in range(tmax):\n        h = np.clip(idx - j, 0, n - 1); thj, uj = th[h], uu[h]\n        alive &= (idx - j >= 0) & np.isfinite(thj) & np.isfinite(uj)\n        dx = np.where(alive, np.sin(thj) * uj * dt_min * 60, 0.0); dy = np.where(alive, np.cos(thj) * uj * dt_min * 60, 0.0)\n        for _ in range(steps):\n            el += dt_min / 60; a = np.flatnonzero(alive)\n            if a.size == 0: return tau\n            x[a] += dx[a]; y[a] += dy[a]; hit = seg_dist(x[a], y[a], xs, ys) <= r0\n            tau[a[hit]] = el; alive[a[hit]] = False\n    return tau\n'
if "v0.1.2: all hours advance together" in s: raise SystemExit("already v0.1.2")
L = s.split("\n")
i = [k for k, x in enumerate(L) if x.startswith("def arrival(")]; j = [k for k, x in enumerate(L) if x.startswith("def slope(")]
if len(i) != 1 or len(j) != 1 or j[0] < i[0]: raise SystemExit("anchors not found (arrival %d, slope %d) -- nothing written" % (len(i), len(j)))
L[i[0]:j[0]] = NEW.rstrip("\n").split("\n")
k = [n for n, x in enumerate(L) if x.startswith("import os, sys, glob, json, argparse")]
if len(k) == 1: L.insert(k[0] + 1, "import functools; print = functools.partial(print, flush=True)")
s = "\n".join(L).replace("hh_transport_coincidence.py v0.1.1 (2026-10-16", "hh_transport_coincidence.py v0.1.2 (2026-10-16")
open(P, "w", encoding="utf-8").write(s); print("hh_transport_coincidence.py -> v0.1.2 (vectorised arrival; flushed prints)")
