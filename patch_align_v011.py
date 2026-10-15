"""patch_align_v011.py -- hh_diurnal_align.py v0.1 -> v0.1.1 (2026-10-15). The v0.1 result (beta 0.15-0.21 at og/wv on every road, not larger
in light wind, lag-decaying) is consistent with a shared day-to-day driver rather than the road, and the port rows were absent because the
receptor port predicate was not found. v0.1.1: (1) H is anomalised exactly as a_{s,t} is -- hour-of-day x month mean removed -- before
standardising, so beta is the within-hour, within-month covariation; (2) a weekday-only pass (Mon-Fri) is added as its own window label
'weekday'; (3) the port predicate is searched over column names containing 'port' and the receptor key or its long name, and the names tried
are printed when none matches. Content-anchored; refuses to run twice."""
import sys
F = "hh_diurnal_align.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.1" in t: sys.exit("already v0.1.1 -- nothing done")
A1 = '        h["H"] = Hr.reindex(h.index).values\n'
A2 = '        for w in ["all", "ctrl25", "pre26", "post26"]:\n            g = h if w == "all" else h[h.win == w]\n'
A3 = 'hh_diurnal_align.py v0.1 (2026-10-15'
A4 = '                        for fac, colf in (("port", pcol or f"port_{s}"), ("uclass", "uclass")):\n'
for a in (A1, A2, A3, A4): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, A1 + '        h["month"] = h.index.tz_convert(TZ).month; h["H"] = h.H - h.groupby(["month", "hod"]).H.transform("mean")   # v0.1.1: Eq. 6 treatment on H too\n        h["wkday"] = h.day.dt.dayofweek < 5\n')
t = t.replace(A2, '        for w in ["all", "weekday", "ctrl25", "pre26", "post26"]:\n            g = h if w == "all" else (h[h.wkday] if w == "weekday" else h[h.win == w])\n')
t = t.replace(A3, 'hh_diurnal_align.py v0.1.1 (H anomalised by hour x month; weekday pass; port column search) (2026-10-15')
t = t.replace(A4, '                        if pcol is None: print("  no port predicate column found for", s, "-- columns with port:", [c for c in g.columns if "port" in c.lower()])\n' + A4)
A5 = 'assert len(Cu) and set(Cu.window) == {"all", "ctrl25", "post26"}'; assert t.count(A5) == 1, 'selftest anchor'; t = t.replace(A5, 'assert len(Cu) and set(Cu.window) == {"all", "weekday", "ctrl25", "post26"}')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_diurnal_align.py -> v0.1.1")
