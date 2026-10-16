#!/usr/bin/env python
"""patch_transport_v011.py -- hh_transport_coincidence.py v0.1 -> v0.1.1. (1) The emission hour is t - floor(tau): air that crossed the road
15 minutes before the end of hour t was emitted in hour t, not t-1 (the v0.1 ceil paired a 15-minute travel with the previous hour's traffic).
(2) The selftest's traffic is AR(1), as counts are, so a shared clock shows as TIMING-ONLY rather than NONE. (3) --export-hourly writes each
cell's hourly table (y, He, H0, Hlead, tau, day, hour_utc) for hh_dbma_exposure.py. Each edit reports; none is applied twice."""
P = "hh_transport_coincidence.py"; s = open(P, encoding="utf-8").read()
E = [("hh_transport_coincidence.py v0.1 (2026-10-16", "hh_transport_coincidence.py v0.1.1 (2026-10-16"),
     ("emission hour e = t - ceil(tau)", "emission hour e = t - floor(tau)"),
     ("e = np.arange(len(df)) - np.ceil(np.nan_to_num(tau, nan=0)).astype(int)", "e = np.arange(len(df)) - np.floor(np.nan_to_num(tau, nan=0)).astype(int)"),
     ("e = np.arange(n) - np.ceil(np.nan_to_num(tau, nan=0)).astype(int)", "e = np.arange(n) - np.floor(np.nan_to_num(tau, nan=0)).astype(int)"),
     ("H = pd.Series(rng.normal(0, 1, n), index=t)", "z = rng.normal(0, 1, n); a_ = np.zeros(n)\n    for i in range(1, n): a_[i] = 0.8 * a_[i - 1] + z[i]\n    H = pd.Series(a_, index=t)"),
     ('TZ = "America/New_York";', 'LAST = {}\nTZ = "America/New_York";'),
     ("g = g[df.keep.values]; pt = stats_of(g); bt = boot(g, B, k, rng)", 'g = g[df.keep.values]; LAST["g"] = g.assign(hour_utc=df.index[df.keep.values]); pt = stats_of(g); bt = boot(g, B, k, rng)'),
     ("r.update(receptor=s, station=st, geometry=geom); rows.append(r); print(r)",
      'r.update(receptor=s, station=st, geometry=geom); rows.append(r); print(r)\n            if a.export_hourly: LAST["g"].to_csv(f"met/hh_transport_hourly_{s}_{st}_v1.csv", index=False)'),
     ('ap.add_argument("--roads")', 'ap.add_argument("--roads"); ap.add_argument("--export-hourly", action="store_true")')]
if "v0.1.1 (2026-10-16" in s: print("already v0.1.1")
else:
    n = 0
    for o, nw in E:
        c = s.count(o)
        if c == 1: s = s.replace(o, nw); n += 1; print("  ok   ", o[:70])
        else: print("  SKIP ", o[:70], "(%d)" % c)
    open(P, "w", encoding="utf-8").write(s); print("hh_transport_coincidence.py -> v0.1.1 (%d of %d edits)" % (n, len(E)))
