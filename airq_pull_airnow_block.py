import os, sys, time, datetime as dt
import requests, pandas as pd

# airq_pull_airnow_block.py - standalone AirNow hourly PM2.5 pull for the post-opening reference days.
# Usage (from cear_8903_repo):  python airq_pull_airnow_block.py 2026-07-01 2026-10-01
# Writes C:\Users\TimothyLeung\airq\airnow_hourly_2026.csv, which hh_hourly_join.py already reads. AirNow values are
# preliminary; AQS remains the reference of record and is used wherever it exists. Key from AIRNOW_KEY (setx), never
# written to disk. To be folded into airq_pull.py once that file is attached; until then this is its only copy.
HOME = r"C:\Users\TimothyLeung"
BBOX = "-81.40,31.85,-80.83,32.25"  # W,S,E,N: the sat_batch.py box

def env(name):
    v = os.environ.get(name)
    if v:
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, name)[0]
    except Exception:
        return None

def main():
    if len(sys.argv) < 3:
        sys.exit("usage: python airq_pull_airnow_block.py START END   (YYYY-MM-DD)")
    start, end = dt.date.fromisoformat(sys.argv[1]), dt.date.fromisoformat(sys.argv[2])
    key = env("AIRNOW_KEY")
    if not key:
        sys.exit("AIRNOW_KEY is not set")
    out = os.path.join(HOME, "airq", "airnow_hourly_2026.csv")
    rows, d0 = [], start
    while d0 < end:
        d1 = min(d0 + dt.timedelta(days=7), end)
        params = {"startDate": f"{d0}T00", "endDate": f"{d1}T00", "parameters": "PM25", "BBOX": BBOX,
                  "dataType": "B", "format": "application/json", "verbose": "1", "monitorType": "0",
                  "includerawconcentrations": "1", "API_KEY": key}
        try:
            r = requests.get("https://www.airnowapi.org/aq/data/", params=params, timeout=60)
            r.raise_for_status()
            j = r.json()
            n = len(j) if isinstance(j, list) else 0
            rows.extend(j if isinstance(j, list) else [])
            print(f"  AirNow {d0}..{d1}: {n} rows")
        except Exception as ex:
            print(f"  AirNow {d0}..{d1}: FAILED {str(ex)[:200]}")
        d0 = d1
        time.sleep(1.0)
    if not rows:
        sys.exit("AirNow returned no rows; check AIRNOW_KEY and the date range")
    df = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    df.to_csv(out, index=False)
    sites = sorted(df["SiteName"].astype(str).unique()) if "SiteName" in df else []
    print(f"wrote {out} | {len(df)} rows | sites: {sites}")

if __name__ == "__main__":
    main()
