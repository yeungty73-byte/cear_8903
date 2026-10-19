#!/usr/bin/env python
"""patch_smokedays_v011.py (2026-10-19, CEAR v1.0.30): hh_smoke_days v0.1 -> v0.1.1. NOAA OSPO changed the HMS smoke Density attribute on
19 July 2022 from the numeric codes 5, 16, 27 (GASP PM2.5 equivalents: light 0-10, medium 10-21, heavy 21-32 ug m^-3) to the words light,
medium, heavy, and regenerated the historical files; mirrors and older downloads may still carry the numbers. classify() now maps 5 -> Light,
16 -> Medium, 27 (and 21) -> Heavy before testing, so pre-2022 windows are not silently scored none. Idempotent."""
import sys
F = "hh_smoke_days.py"
OLD2 = 'FLAGS = os.path.join('
NEW2 = """NUM = {"5": "Light", "16": "Medium", "21": "Heavy", "27": "Heavy"}
def norm_density(v):
    s = str(v).strip(); core = s.replace(".", "", 1)
    return NUM.get(str(int(float(s))), s) if core.isdigit() else s
FLAGS = os.path.join("""
OLD = '        vals = {s: str(v) for s, v in r.items()}; nf += all("not found" in v for v in vals.values())'
NEW = '        vals = {s: norm_density(v) for s, v in r.items()}; nf += all("not found" in v for v in vals.values())'
OLDT = '    T = pd.DataFrame({"hudson": ["none", "Light", "Medium", "file not found"], "tybee": ["none", "none", "Heavy", "file not found"],'
NEWT = '    T = pd.DataFrame({"hudson": ["none", "Light", "16.0", "file not found"], "tybee": ["none", "5", "27", "file not found"],'
def apply(s):
    if "v0.1.1" in s[:300]: return s, ["already applied"]
    log = []
    for o, n in ((OLD2, NEW2), (OLD, NEW), (OLDT, NEWT), ("hh_smoke_days.py v0.1 (", "hh_smoke_days.py v0.1.1 (numeric HMS densities mapped; ")):
        if o in s: s = s.replace(o, n, 1); log.append("ok " + o[:26])
        else: log.append("SKIP " + o[:26])
    return s, log
def selftest():
    fx = "hh_smoke_days.py v0.1 (\n" + OLD2 + "x\n" + OLD + "\n" + OLDT; s, log = apply(fx); assert not any(x.startswith("SKIP") for x in log), log
    s2, log2 = apply(s); assert s2 == s and log2 == ["already applied"]; print("selftest ok: 4 anchors, idempotent")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    s, log = apply(open(F, encoding="utf-8").read()); open(F, "w", encoding="utf-8").write(s); [print(x) for x in log]
