#!/usr/bin/env python
r"""hh_smoke_days.py v0.1 (2026-10-19, CEAR v1.0.30) -- builds the W4 exclusion file for hh_opening_windows from NOAA HMS smoke polygons by
driving hms_smoke.py (which takes dates as positional arguments and writes <HOME>\events\hms_smoke_flags.csv, sites x dates, values
'none' | 'Light' | 'Medium' | 'Heavy' | 'file not found').
Rule, fixed before the run: a day is a smoke day when any of the four hms_smoke sites (Ogeecheeton, Hudson, Woodville, Tybee -- all within
8 km of AQS 1002 and 0091, and HMS polygons are tens of km across) carries Medium or Heavy; Light is kept in the series (HMS is analyst-drawn
from daytime imagery and smoke aloft may not reach the ground, as hms_smoke.py's header states); 'file not found' days are kept and counted.
Dates are run in monthly chunks so a failure costs one month. Output met/smoke_days_v1.csv with columns date, density, sites.
Usage: python hh_smoke_days.py --start 2022-01-01 --end 2024-03-31   (through hh_autopush.py; about 0.5 s plus one download per day)
       python hh_smoke_days.py --selftest"""
import argparse, os, subprocess, sys, pandas as pd
FLAGS = os.path.join(os.path.expanduser("~"), "events", "hms_smoke_flags.csv"); OUT = "met/smoke_days_v1.csv"
def classify(T):
    """T: dates x sites table of strings -> DataFrame(date, density, sites) for Medium/Heavy days; also returns the count of not-found days."""
    rows = []; nf = 0
    for d, r in T.iterrows():
        vals = {s: str(v) for s, v in r.items()}; nf += all("not found" in v for v in vals.values())
        hit = {s: v for s, v in vals.items() if "Medium" in v or "Heavy" in v}
        if hit: rows.append(dict(date=pd.Timestamp(d).date(), density="Heavy" if any("Heavy" in v for v in hit.values()) else "Medium", sites=";".join(sorted(hit))))
    return pd.DataFrame(rows, columns=["date", "density", "sites"]), nf
def run(start, end):
    days = pd.date_range(start, end, freq="D"); allT = []
    for p, g in days.to_series().groupby(days.to_period("M")):
        r = subprocess.run([sys.executable, "hms_smoke.py"] + [d.strftime("%Y-%m-%d") for d in g], capture_output=True, text=True); print(p, "exit", r.returncode, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:], flush=True)
        if os.path.exists(FLAGS): allT.append(pd.read_csv(FLAGS, index_col=0))
    if not allT: sys.exit("no flags written")
    T = pd.concat(allT); T = T[~T.index.duplicated(keep="last")]; S, nf = classify(T); os.makedirs("met", exist_ok=True); S.to_csv(OUT, index=False)
    print("smoke days (Medium or Heavy at any site): %d of %d; file-not-found days: %d; wrote %s" % (len(S), len(T), nf, OUT))
def selftest():
    T = pd.DataFrame({"hudson": ["none", "Light", "Medium", "file not found"], "tybee": ["none", "none", "Heavy", "file not found"], "woodville": ["none", "Light", "none", "file not found"], "ogeecheeton": ["none", "none", "none", "file not found"]}, index=["2023-06-05", "2023-06-06", "2023-06-07", "2023-06-08"])
    S, nf = classify(T); assert len(S) == 1 and S.density.iloc[0] == "Heavy" and S.sites.iloc[0] == "hudson;tybee" and nf == 1, (S, nf)
    print("selftest ok: Light kept, Medium/Heavy day flagged with its sites, one not-found day counted")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--start", default="2022-01-01"); ap.add_argument("--end", default="2024-03-31"); a = ap.parse_args(); run(a.start, a.end)
