import os, sys, time, datetime as dt
import requests, pandas as pd


def env(name):
    """os.environ first; else the persisted user value setx wrote to HKCU\\Environment."""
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


D = r"C:\Users\TimothyLeung" + "\\"
OUT = D + "airq"
os.makedirs(OUT, exist_ok=True)
BOX = (-81.40, 31.85, -80.83, 32.25)  # minlon, minlat, maxlon, maxlat
AQS_EMAIL, AQS_KEY, AIRNOW_KEY = env("AQS_EMAIL"), env("AQS_KEY"), env("AIRNOW_KEY")
AQS = "https://aqs.epa.gov/data/api/"
# AQS: max 5 parameter codes per request, bdate/edate within one calendar year.
# group a = original pull (files aqs_daily_{yr}.csv already on disk); group b adds SO2 (AirNow reports an SO2 site),
# PM2.5 non-FRM/AQI mass and PM10 local conditions (AirNow reports PM10 after the 81102 site closed in 2012)
GROUPS = {"a": {"88101": "PM2.5 FRM/FEM", "42602": "NO2", "44201": "O3", "42101": "CO", "81102": "PM10 STP"},
          "b": {"42401": "SO2", "88502": "PM2.5 non-FRM/AQI", "85101": "PM10 LC", "42602": "NO2", "42101": "CO"}}
YEARS = list(range(2011, 2026))
PAUSE = 6


def aqs(endpoint, **p):
    p.update(email=AQS_EMAIL, key=AQS_KEY, minlat=BOX[1], maxlat=BOX[3], minlon=BOX[0], maxlon=BOX[2])
    r = requests.get(AQS + endpoint, params=p, timeout=180)
    r.raise_for_status()
    j = r.json()
    return (j.get("Header") or [{}])[0], j.get("Data") or []


def fname(g, y):
    return os.path.join(OUT, f"aqs_daily_{y}.csv" if g == "a" else f"aqs_daily_{g}_{y}.csv")


def pull_aqs(groups):
    if not (AQS_EMAIL and AQS_KEY):
        print("AQS: AQS_EMAIL / AQS_KEY not found")
        return
    for g in groups:
        codes = GROUPS[g]
        hdr, mon = aqs("monitors/byBox", param=",".join(codes), bdate="20110101", edate="20251231")
        print(f"\nAQS group {g} {codes}\n monitors/byBox: {hdr.get('status')} | {len(mon)} monitor-parameter rows")
        if mon:
            m = pd.DataFrame(mon)
            m.to_csv(os.path.join(OUT, f"aqs_monitors_chatham_{g}.csv"), index=False)
            cols = [c for c in ["site_number", "parameter_code", "poc", "local_site_name", "open_date", "close_date",
                                "latitude", "longitude", "monitoring_objective", "measurement_scale"] if c in m]
            print(m[cols].drop_duplicates().to_string(index=False))
        for y in YEARS:
            f = fname(g, y)
            if os.path.exists(f):
                d = pd.read_csv(f, dtype=str, low_memory=False)
                print(f" {y}: on disk | rows {len(d)}")
                continue
            time.sleep(PAUSE)
            try:
                hdr, rows = aqs("dailyData/byBox", param=",".join(codes), bdate=f"{y}0101", edate=f"{y}1231")
            except Exception as e:
                print(f" {y}: failed {str(e)[:150]}")
                continue
            d = pd.DataFrame(rows)
            if not d.empty:
                d.to_csv(f, index=False)
            print(f" {y}: {hdr.get('status')} | rows {len(d)} | by param "
                  f"{d.groupby('parameter_code').size().to_dict() if 'parameter_code' in d else {}}")


def audit():
    fs = sorted(f for f in os.listdir(OUT) if f.startswith("aqs_daily_") and f.endswith(".csv"))
    if not fs:
        return
    d = pd.concat([pd.read_csv(os.path.join(OUT, f), dtype=str, low_memory=False) for f in fs], ignore_index=True)
    d["yr"] = d.date_local.str[:4]
    key = ["site_number", "parameter_code", "poc", "date_local", "sample_duration", "pollutant_standard"]
    key = [k for k in key if k in d]
    print(f"\nAQS daily audit: {len(d)} rows, {d.duplicated(key).sum()} exact key duplicates")
    site_days = d.drop_duplicates(["site_number", "parameter_code", "poc", "date_local"])
    print(" site-param-POC-days by year (rows per day > 1 come from sample_duration x pollutant_standard):")
    print(site_days.pivot_table(index=["parameter_code", "site_number", "poc"], columns="yr", values="date_local",
                                aggfunc="count").fillna(0).astype(int).to_string())
    if "sample_duration" in d:
        print(" sample_duration x pollutant_standard combos:")
        print(d.groupby(["parameter_code", "sample_duration", "pollutant_standard"], dropna=False).size().to_string())


def pull_airnow(days=7):
    if not AIRNOW_KEY:
        print("AirNow: AIRNOW_KEY not found")
        return
    end = dt.datetime.now(dt.timezone.utc).replace(minute=0, second=0, microsecond=0)
    start = end - dt.timedelta(days=days)
    p = {"startDate": start.strftime("%Y-%m-%dT%H"), "endDate": end.strftime("%Y-%m-%dT%H"),
         "parameters": "OZONE,PM25,PM10,CO,NO2,SO2", "BBOX": ",".join(map(str, BOX)),
         "dataType": "B", "format": "application/json", "verbose": 1, "monitorType": 2,
         "includerawconcentrations": 1, "API_KEY": AIRNOW_KEY}
    r = requests.get("https://www.airnowapi.org/aq/data/", params=p, timeout=120)
    print(f"AirNow aq/data: HTTP {r.status_code}")
    r.raise_for_status()
    d = pd.DataFrame(r.json())
    d.to_csv(os.path.join(OUT, f"airnow_{start:%Y%m%d}_{end:%Y%m%d}.csv"), index=False)
    if d.empty:
        print(" no rows")
        return
    print(d.groupby(["SiteName", "FullAQSCode", "Parameter"]).size().to_string())


if __name__ == "__main__":
    for n in ("AQS_EMAIL", "AQS_KEY", "AIRNOW_KEY"):
        print(f" {n}: {'found' if env(n) else 'MISSING'}")
    if "--airnow" in sys.argv or "--all" in sys.argv:
        pull_airnow()
    if "--aqs" in sys.argv or "--all" in sys.argv:
        pull_aqs([g for g in GROUPS if f"--{g}" in sys.argv] or list(GROUPS))
    if "--audit" in sys.argv or "--all" in sys.argv:
        audit()
