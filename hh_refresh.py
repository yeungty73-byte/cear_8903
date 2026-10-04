"""
hh_refresh.py v3 -- one-command dataset refresh and re-analysis for cear_8903 (run on Tim's machine).

Credentials are read from the environment only; nothing here is written to the repo.
    set AIRNOW_KEY=...        (AirNow API)
    set AQS_EMAIL=... & set AQS_KEY=...     (EPA AQS)
    set GA511_KEY=...         (511GA)
    set EARTHDATA_TOKEN=...   (NASA Earthdata bearer token; sat_batch.py / Harmony)
Then:  python hh_refresh.py            -> pulls new AirNow days, rebuilds the panel, re-fits, draws, mirrors to E:
       python hh_refresh.py --no-sat   -> skip the TEMPO/TROPOMI step (slow)
       python hh_refresh.py --ga511    -> ALSO run one bounded 511GA poll (120 s cap); see note below

v3 change: ga511_poll.py is a continuous poller (one snapshot every ~5 min, forever). Calling it synchronously
inside this chain blocked the chain at step 2 indefinitely (observed 2026-10-03 22:49Z .. 2026-10-04 05:27Z, 80
snapshots, Chatham box 0 events throughout). The poller belongs in its own window or the scheduled task, so it is
now skipped unless --ga511 is passed, and then it is run with a 120-second timeout.  Diurnal note for the sign log:
the statewide "travel-time-like" sign count falls from ~119 to ~8 after about 01:20Z (21:20 EDT) because DMS stop
showing travel times overnight; that is expected, not a parser fault.  A single HTTPSConnectionPool failure at
00:09Z was transient and the next snapshot succeeded.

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

def main():
    today = dt.date.today().isoformat()
    if need("AIRNOW_KEY"):
        start = "2026-07-01"
        if os.path.exists(AIRNOW_CSV):
            last = pd.to_datetime(pd.read_csv(AIRNOW_CSV).iloc[:, 0], utc=True, errors="coerce").max()
            if pd.notna(last): start = (last - pd.Timedelta(days=1)).date().isoformat()
        if start >= today:
            print(f"  AirNow already current to {start}; skipping pull")
        else:
            run([sys.executable, "airq_pull_airnow_block.py", start, today])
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
