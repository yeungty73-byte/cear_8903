"""patch_bridge_neutral_v011.py -- hh_bridge_neutral.py v0.1 -> v0.1.1 (2026-10-15): the Drakewell files live under open_data/ on main
(not tada_raw/drakewell/), so the station-file lookup searches open_data/ first. Content-anchored; refuses to run twice."""
import sys
F = "hh_bridge_neutral.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.1" in t: sys.exit("already v0.1.1 -- nothing done")
A1 = 'glob.glob("tada_raw/drakewell/000000510129*.csv")'; A2 = 'glob.glob("tada_raw/drakewell/000000510649*.csv")'; A3 = 'hh_bridge_neutral.py v0.1 (2026-10-15'
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a, t.count(a))
t = t.replace(A1, 'glob.glob("open_data/000000510129*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510129*.csv")').replace(A2, 'glob.glob("open_data/000000510649*.csv")) + sorted(glob.glob("tada_raw/drakewell/000000510649*.csv")').replace(A3, 'hh_bridge_neutral.py v0.1.1 (open_data/ lookup) (2026-10-15')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_bridge_neutral.py -> v0.1.1")
