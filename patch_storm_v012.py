"""patch_storm_v012.py -- hh_so2_storm_test.py v0.1.1 -> v0.1.2 (2026-10-15). TL's run: the mask's columns are hour_utc, event_type, cz_name --
a LIST of storm hours with a string event column, which v0.1.1 took for a flag and read as zero hours; v0.1.2 treats a non-numeric flag column
as `every row is a storm hour'. Second, the fog rows of v0.1.1 matched dry hours on month x hour x mill-sector only, so the dry pool held every
wind speed and stability while fog hours are by construction calm and stable: a lower SO2 rate in fog could then be an elevated plume staying
aloft rather than aqueous uptake, and a higher PM anomaly could be stable trapping. v0.1.2 matches on wind class (u < 3 / >= 3) and Turner
class as well, so the contrast is fog against dry air of the same wind, stability, hour and season. Content-anchored; refuses to run twice."""
import sys
F = "hh_so2_storm_test.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.2" in t: sys.exit("already v0.1.2 -- nothing done")
A1 = '    if fcol is None or (pd.to_numeric(m[fcol], errors="coerce") == 1).all(): return set(t.dropna().dt.floor("h"))\n'
A2 = '    keys = ["month", "hod", "mill"]; cond = h[h[flag]]; dry = h[~h.storm & ~h.fog]\n'
A3 = '    keys = ["month", "hod", "mill"]; dm = dry.groupby(keys)[col].mean()'
A4 = '    loc = h.index.tz_convert(TZ); h["month"] = loc.month; h["hod"] = loc.hour;'
A5 = 'hh_so2_storm_test.py v0.1.1 ('
for a in (A1, A2, A3, A4, A5): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, '    fnum = pd.to_numeric(m[fcol], errors="coerce") if fcol else None\n    if fcol is None or fnum.isna().all() or (fnum == 1).all(): return set(t.dropna().dt.floor("h"))   # a list of storm hours (string event column)\n')
t = t.replace(A2, '    keys = ["month", "hod", "mill", "ucls", "pg"]; cond = h[h[flag]]; dry = h[~h.storm & ~h.fog]\n')
t = t.replace(A3, '    keys = ["month", "hod", "mill", "ucls", "pg"]; dm = dry.groupby(keys)[col].mean()')
t = t.replace(A4, A4 + ' h["ucls"] = (h.ws_ms < 3.0).astype(int); h["pg"] = pd.to_numeric(h.get("pg_class", np.nan), errors="coerce").fillna(-1).astype(int);')
t = t.replace(A5, 'hh_so2_storm_test.py v0.1.2 (mask as hour list; matching adds wind class and Turner class) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_so2_storm_test.py -> v0.1.2")
