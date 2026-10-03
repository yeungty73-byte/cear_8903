"""
hh_refresh.py -- one-command dataset refresh and re-analysis for cear_8903 (run on Tim's machine).

Credentials are read from the environment only; nothing here is written to the repo.
    set AIRNOW_KEY=...        (AirNow API)
    set AQS_EMAIL=... & set AQS_KEY=...     (EPA AQS)
    set GA511_KEY=...         (511GA)
    set EARTHDATA_TOKEN=...   (NASA Earthdata bearer token; sat_batch.py / Harmony)
Then:  python hh_refresh.py            -> pulls new days, rebuilds the panel, re-fits, mirrors to E:
       python hh_refresh.py --no-sat   -> skip the TEMPO/TROPOMI step (slow)

Order (each step is an existing repo script; this file only sequences them):
  1 airq_pull_airnow_block.py <last AirNow date> <today>     reference PM2.5, Savannah L&A
  2 ga511_poll.py                                            events / incidents snapshot
  3 sat_batch.py --tempo --tropomi --finalize                 satellite (needs EARTHDATA_TOKEN)
  4 hh_hourly_join.py                                         hourly panel, calibration, DiD
  5 hh_model.py                                               site model, pooling, TEMPO field, placebo
  6 hh_sensitivity.py                                         DLM, covariance/HAC, NO2 analogue
  7 hh_figures.py                                             report figures (PDF + PNG)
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

def run(cmd):
    print("\n>>", " ".join(cmd)); r = subprocess.run(cmd, cwd=REPO)
    if r.returncode: print(f"  [warn] exit {r.returncode}")

def main():
    today = dt.date.today().isoformat()
    if need("AIRNOW_KEY"):
        start = "2026-07-01"
        if os.path.exists(AIRNOW_CSV):
            last = pd.to_datetime(pd.read_csv(AIRNOW_CSV).iloc[:, 0], utc=True, errors="coerce").max()
            if pd.notna(last): start = (last - pd.Timedelta(days=1)).date().isoformat()
        run([sys.executable, "airq_pull_airnow_block.py", start, today])
    if need("GA511_KEY"):
        run([sys.executable, "ga511_poll.py"])
    if "--no-sat" not in sys.argv and need("EARTHDATA_TOKEN"):
        run([sys.executable, "sat_batch.py", "--tempo", "--tropomi", "--finalize"])
    run([sys.executable, "hh_hourly_join.py"])
    run([sys.executable, "hh_model.py"])
    run([sys.executable, "hh_sensitivity.py"])
    run([sys.executable, "hh_figures.py"])
    run([sys.executable, "repo_prep.py", "--mirror"])
    print("\nrefresh complete; review git status, then commit. Keys were read from the environment only.")

if __name__ == "__main__":
    main()
