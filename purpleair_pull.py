import os, sys, time, json, datetime as dt
import requests, pandas as pd

def env(name):
    v = os.environ.get(name)
    if v:
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            v = winreg.QueryValueEx(k, name)[0]
            if v:
                os.environ[name] = v
            return v
    except Exception:
        return None


# PurpleAir sensors in the Chatham box: list, then hourly history.
# Per PurpleAir docs: points-based (1M free); cost = endpoint base (<=5) + fields x rows; history limit per request
# for 1-hour averages = 180 days; >= 1 s between calls avoids rate limiting; query A/B channels separately (1 pt each)
# rather than averaged fields (2 pts). Fields chosen for the EPA US-wide correction (cf_1 A/B + RH).
# v0.2 (2026-10-11, chat v1.0.16): gap accounting. v0.1 broke out of the chunk loop on the first HTTP error and wrote
# whatever it had under the full-span filename, which a later run then reported as "on disk" -- a silent gap that looked
# like a complete pull. v0.2 (a) retries a failed chunk once after 10 s, then records it and continues to the next chunk;
# (b) writes the file as pa_<idx>_<start>_<end>_PARTIAL.csv when any chunk failed, so the join (which globs pa_[0-9]*) still
# reads it but the name says what it is; (c) writes purpleair/pull_coverage.csv with expected hours, returned rows, and the
# list of empty 180-day chunks per sensor, so a dark period (Victory 2022-08..2025-08) is distinguishable from a failed request.
D = r"C:\Users\TimothyLeung" + "\\"
OUT = D + "purpleair"
API = "https://api.purpleair.com/v1"
BOX = (-81.40, 31.85, -80.83, 32.25)  # W, S, E, N  (same box as the other pulls)
FIELDS = ["pm2.5_cf_1_a", "pm2.5_cf_1_b", "pm2.5_atm_a", "pm2.5_atm_b", "humidity_a", "temperature_a"]
AVG, CHUNK_DAYS, BASE_COST = 60, 180, 2


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def get(path, key, **p):
    r = requests.get(f"{API}/{path}", headers={"X-API-Key": key}, params=p, timeout=120)
    time.sleep(1.1)
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    return r.json()


def list_sensors(key):
    j = get("sensors", key, fields="name,latitude,longitude,location_type,date_created,last_seen,model,private",
            nwlng=BOX[0], nwlat=BOX[3], selng=BOX[2], selat=BOX[1])
    s = pd.DataFrame(j["data"], columns=j["fields"])
    for c in ("date_created", "last_seen"):
        s[c] = pd.to_datetime(s[c], unit="s", utc=True)
    s["outdoor"] = s.location_type == 0
    s.to_csv(os.path.join(OUT, "sensors_chatham.csv"), index=False)
    return s


def main():
    key = env("PURPLEAIR_READ_KEY")
    if not key:
        sys.exit("set PURPLEAIR_READ_KEY (setx) - use the READ key, never the WRITE key")
    os.makedirs(OUT, exist_ok=True)
    start = pd.Timestamp(arg("--start", "2025-06-01"), tz="UTC")
    end = pd.Timestamp(arg("--end", dt.date.today().isoformat()), tz="UTC")
    budget = int(arg("--budget", 300000))
    s = list_sensors(key)
    print(f"sensors in box: {len(s)} | outdoor {int(s.outdoor.sum())} | private {int(s.get('private', pd.Series(0)).fillna(0).astype(int).sum())}")
    live = s[s.outdoor & (s.date_created < end) & (s.last_seen > start)].copy()
    live["hours"] = ((live.last_seen.clip(upper=end) - live.date_created.clip(lower=start)).dt.total_seconds() / 3600).clip(lower=0)
    live["est_points"] = (live.hours * len(FIELDS) + BASE_COST * (live.hours / 24 / CHUNK_DAYS + 1)).round()
    cols = ["sensor_index", "name", "latitude", "longitude", "model", "date_created", "last_seen", "hours", "est_points"]
    print(live[[c for c in cols if c in live]].sort_values("est_points", ascending=False).to_string(index=False))
    print(f"\nestimated cost for {len(live)} outdoor sensors {start.date()}..{end.date()} at {AVG}-min: "
          f"{int(live.est_points.sum()):,} points (budget {budget:,})")
    if "--go" not in sys.argv:
        print("dry run - add --go to download (optionally --ids 123,456 to restrict)")
        return
    ids = [int(x) for x in arg("--ids", "").split(",") if x] or list(live.sensor_index)
    spent, coverage = 0, []
    for idx in ids:
        row = live[live.sensor_index == idx]
        est = float(row.est_points.iloc[0]) if len(row) else 0
        if spent + est > budget:
            print(f" {idx}: skipped - would exceed budget")
            continue
        f = os.path.join(OUT, f"pa_{idx}_{start.date()}_{end.date()}.csv")
        if os.path.exists(f):
            print(f" {idx}: on disk")
            continue
        parts, failed, empty, t0 = [], [], [], start
        while t0 < end:
            t1 = min(t0 + pd.Timedelta(days=CHUNK_DAYS), end)
            j = None
            for attempt in (1, 2):
                try:
                    j = get(f"sensors/{idx}/history", key, start_timestamp=int(t0.timestamp()),
                            end_timestamp=int(t1.timestamp()), average=AVG, fields=",".join(FIELDS))
                    break
                except RuntimeError as e:
                    print(f" {idx} {t0.date()}..{t1.date()} attempt {attempt}: {e}")
                    time.sleep(10)
            if j is None:
                failed.append(f"{t0.date()}..{t1.date()}")
            elif j.get("data"):
                parts.append(pd.DataFrame(j["data"], columns=j["fields"]))
            else:
                empty.append(f"{t0.date()}..{t1.date()}")
            t0 = t1
        if failed:
            f = f.replace(".csv", "_PARTIAL.csv")
        if parts:
            d = pd.concat(parts, ignore_index=True).drop_duplicates("time_stamp").sort_values("time_stamp")
            d["time_utc"] = pd.to_datetime(d.time_stamp, unit="s", utc=True)
            d["sensor_index"] = idx
            d.to_csv(f, index=False)
            spent += len(d) * len(FIELDS)
            print(f" {idx}: {len(d)} hourly rows | ~{len(d) * len(FIELDS):,} points"
                  + (f" | FAILED chunks {failed}" if failed else "") + (f" | empty chunks {empty}" if empty else ""))
        expected = float(row.hours.iloc[0]) if len(row) else float("nan")
        coverage.append({"sensor_index": idx, "start": start.date(), "end": end.date(), "expected_hours": round(expected),
                         "returned_rows": len(d) if parts else 0,
                         "share": round(len(d) / expected, 3) if parts and expected else 0.0,
                         "failed_chunks": ";".join(failed), "empty_chunks": ";".join(empty), "file": os.path.basename(f)})
    cov = pd.DataFrame(coverage)
    cf = os.path.join(OUT, "pull_coverage.csv")
    if os.path.exists(cf):
        cov = pd.concat([pd.read_csv(cf), cov], ignore_index=True)
    cov.to_csv(cf, index=False)
    print(cov.to_string(index=False))
    print(f"\napprox points spent: {spent:,}")


if __name__ == "__main__":
    main()
