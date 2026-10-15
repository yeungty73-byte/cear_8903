"""patch_storm_v011.py -- hh_so2_storm_test.py v0.1 -> v0.1.1 (2026-10-15). TL's run: hh_hourly_v2.csv has no column named RH, and the storm
mask parsed to 0 hours. v0.1.1 finds the humidity column by name (rh / relh / humid; fog rows are skipped with a printed reason if none),
reads the mask by any datetime column and treats a file whose rows are all flagged -- or has no flag column -- as a list of storm hours,
prints both files' columns, and runs the SO2 rows even when PM columns are missing. Content-anchored; refuses to run twice."""
import sys
F = "hh_so2_storm_test.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.1" in t: sys.exit("already v0.1.1 -- nothing done")
A1 = '    h["fog"] = (h.RH >= rh_cut) & ~h.storm & (h.ws_ms < 3.0)\n'
A2 = '    t = pd.to_datetime(m[tcol], utc=True, errors="coerce")\n    return set(t[(pd.to_numeric(m[fcol], errors="coerce") == 1) if fcol else slice(None)].dropna())\n'
A3 = 'hh_so2_storm_test.py v0.1 (2026-10-15'
A4 = '    h = pd.read_csv("hh_hourly_v2.csv"); so2 = so2_hourly(); st = storm_hours()\n'
for a in (A1, A2, A3, A4): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, '    rhc = next((c for c in h.columns if c.lower() in ("rh", "relh", "rh_pct", "humidity") or "humid" in c.lower() or c.lower().startswith("rh")), None)\n    h["fog"] = ((h[rhc] >= rh_cut) & ~h.storm & (h.ws_ms < 3.0)) if rhc else False\n    if not rhc: print("no humidity column in hh_hourly_v2.csv -- fog rows skipped; columns:", list(h.columns)[:40])\n')
t = t.replace(A2, '    t = pd.to_datetime(m[tcol], utc=True, errors="coerce"); print("storm mask columns:", list(m.columns), "| time column:", tcol, "| flag column:", fcol)\n    if fcol is None or (pd.to_numeric(m[fcol], errors="coerce") == 1).all(): return set(t.dropna().dt.floor("h"))\n    return set(t[pd.to_numeric(m[fcol], errors="coerce") == 1].dropna().dt.floor("h"))\n')
t = t.replace(A3, 'hh_so2_storm_test.py v0.1.1 (tolerant humidity / mask columns) (2026-10-15')
t = t.replace(A4, A4 + '    print("hh_hourly_v2 columns:", list(h.columns))\n')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_so2_storm_test.py -> v0.1.1")
