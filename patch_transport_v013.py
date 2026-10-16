#!/usr/bin/env python
"""patch_transport_v013.py -- hh_transport_coincidence.py -> v0.1.3: --hours A-B (local hours kept, e.g. 3-7 for pre-sunrise) and --umax U
(wind-speed ceiling, m/s) restrict the hours tested, --tag NAME separates the outputs. This is the D4 night-stable test: the range axiom
(foundation line 23) admits a 0.6-1 km road plume only before sunrise. Each edit reports; a missing anchor is skipped, not fatal."""
P = "hh_transport_coincidence.py"; s = open(P, encoding="utf-8").read()
K = 'h["keep"] = ~h.smoke.fillna(True).astype(bool) & ~h.calm.fillna(True).astype(bool)'
E = [(K, K + '\n    if a.hours: lo_, hi_ = map(int, a.hours.split("-")); h["keep"] &= (h.hod >= lo_) & (h.hod <= hi_)\n    if a.umax: h["keep"] &= h[a.wscol] < a.umax'),
     ('V.to_csv(f"met/hh_transport_coincidence_k{a.block_days}_v1.csv", index=False)', 'V.to_csv(f"met/hh_transport_coincidence_k{a.block_days}{a.tag}_v1.csv", index=False)'),
     ('LAST["g"].to_csv(f"met/hh_transport_hourly_{s}_{st}_v1.csv", index=False)', 'LAST["g"].to_csv(f"met/hh_transport_hourly_{s}_{st}{a.tag}_v1.csv", index=False)'),
     ('ap.add_argument("--roads");', 'ap.add_argument("--roads"); ap.add_argument("--hours"); ap.add_argument("--umax", type=float); ap.add_argument("--tag", default="");')]
if "--hours" in s: print("already v0.1.3")
else:
    n = 0
    for o, nw in E:
        c = s.count(o)
        if c == 1: s = s.replace(o, nw); n += 1; print("  ok   ", o[:70])
        else: print("  SKIP ", o[:70], "(%d)" % c)
    open(P, "w", encoding="utf-8").write(s); print("hh_transport_coincidence.py -> v0.1.3 (%d of %d edits)" % (n, len(E)))
