"""
hh_refresh.py v4 -- one-command dataset refresh and re-analysis for cear_8903 (run on Tim's machine).

Credentials are read from the environment only; nothing here is written to the repo.
    set AIRNOW_KEY=...        (AirNow API)
    set AQS_EMAIL=... & set AQS_KEY=...     (EPA AQS)
    set GA511_KEY=...         (511GA)
    set EARTHDATA_TOKEN=...   (NASA Earthdata bearer token; sat_batch.py / Harmony)
Then:  python hh_refresh.py            -> pulls new AirNow days, rebuilds the panel, re-fits, draws, mirrors to E:
       python hh_refresh.py --no-sat   -> skip the TEMPO/TROPOMI step (slow)
       python hh_refresh.py --ga511    -> ALSO run one bounded 511GA poll (120 s cap)

v4 fix: the "last AirNow date" was read from the first CSV column, which is not the time column; pandas parsed it
as nanoseconds since the epoch and the chain began pulling from 1969-12-31 in 7-day chunks. The date is now read
from the first column whose name contains "utc" or "time"; if that yields a date before 2025-01-01 (or nothing), the
pull starts at 2026-07-01 and says so. The pull is also capped at 120 chunks as a second guard.
v3: ga511_poll.py is a continuous poller (one snapshot every ~5 min, forever); it is skipped unless --ga511, then
bounded to 120 s. Diurnal note: the statewide "travel-time-like" DMS count falls from ~119 to ~8 after ~01:20Z
(21:20 EDT) because signs stop showing travel times overnight; expected, not a parser fault.

Order:
  1 airq_pull_airnow_block.py <last AirNow date> <today>     reference PM2.5, Savannah L&A
  2 (optional, --ga511) ga511_poll.py, bounded                events / signs snapshot
  3 sat_batch.py --tempo --tropomi --finalize                 satellite (needs EARTHDATA_TOKEN)
  4 hh_hourly_join.py                                         hourly panel, calibration, DiD
  5 hh_model.py                                               site model, pooling, TEMPO field, placebo
  6 hh_sensitivity.py                                         DLM, covariance/HAC, NO2 analogue
  7 hh_figures.py ; hh_map.py                                 report figures (PDF + PNG)
  8 repo_prep.py --mirror                                     stage + secret scan + E: mirror
"""
import os, sys, subprocess, datetime as dt
import pandas as pd

REPO = os.path.dirname(os.path.abspath(__file__))
HOME = r"C:\Users\TimothyLeung" + "\\"
AIRNOW_CSV = HOME + r"airq\airnow_hourly_2026.csv"
FLOOR = "2026-07-01"

def need(var):
    v = os.environ.get(var)
    if not v:
        print(f"  [skip] {var} not set"); return None
    return v

def run(cmd, timeout=None):
    print("\n>>", " ".join(cmd))
    try:
        r = subprocess.run(cmd, cwd=REPO, timeout=timeout)
        if r.returncode: print(f"  [warn] exit {r.returncode}")
    except subprocess.TimeoutExpired:
        print(f"  [stopped] {cmd[1]} after {timeout} s (bounded run)")

def last_airnow_date():
    if not os.path.exists(AIRNOW_CSV): return None
    df = pd.read_csv(AIRNOW_CSV)
    cols = [c for c in df.columns if "utc" in c.lower() or "time" in c.lower() or "date" in c.lower()]
    if not cols:
        print(f"  [warn] no time column in {os.path.basename(AIRNOW_CSV)}; columns = {list(df.columns)}"); return None
    ts = pd.to_datetime(df[cols[0]], utc=True, errors="coerce").dropna()
    if ts.empty or ts.max().year < 2025:
        print(f"  [warn] AirNow time column '{cols[0]}' unusable (max={ts.max() if not ts.empty else None})"); return None
    return ts.max().date()

def main():
    today = dt.date.today()
    if need("AIRNOW_KEY"):
        last = last_airnow_date()
        start = (last - dt.timedelta(days=1)) if last else dt.date.fromisoformat(FLOOR)
        if start >= today:
            print(f"  AirNow already current to {last}; skipping pull")
        elif (today - start).days > 120 * 7:
            print(f"  [abort] AirNow start {start} is implausible; not pulling")
        else:
            print(f"  AirNow pull {start} .. {today} ({'from store' if last else 'from floor ' + FLOOR})")
            run([sys.executable, "airq_pull_airnow_block.py", start.isoformat(), today.isoformat()])
    if "--ga511" in sys.argv and need("GA511_KEY"):
        run([sys.executable, "ga511_poll.py"], timeout=120)
    else:
        print("  [skip] ga511_poll.py is a continuous poller; run it in its own window or pass --ga511 for one bounded snapshot")
    if "--no-sat" not in sys.argv and need("EARTHDATA_TOKEN"):
        run([sys.executable, "sat_batch.py", "--tempo", "--tropomi", "--finalize"])
    run([sys.executable, "hh_hourly_join.py"])
    run([sys.executable, "hh_model.py"])
    run([sys.executable, "hh_sensitivity.py"])
    run([sys.executable, "hh_figures.py"])
    run([sys.executable, "hh_map.py"])
    run([sys.executable, "repo_prep.py", "--mirror"])
    print("\nrefresh complete; review git status, then commit. Keys were read from the environment only.")

if __name__ == "__main__":
    main()
