import os, sys, time, io
import requests, pandas as pd

# KSAV (Savannah/Hilton Head Intl) hourly METAR/ASOS from the Iowa Environmental Mesonet asos.py service.
# Per IEM docs: 1-second per-IP throttle; max 1,000 station-years per request; tz defaults to UTC; IEM ids are
# 3-character (SAV) within network GA_ASOS. One request per year, 2 s apart.
D = r"C:\Users\TimothyLeung" + "\\"
OUT = D + "met"
URL = "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
STATION, NETWORK = "SAV", "GA_ASOS"
FIELDS = ["tmpf", "dwpf", "relh", "drct", "sknt", "gust", "p01i", "alti", "mslp", "vsby", "skyc1", "skyl1", "wxcodes"]


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    y0, y1 = int(arg("--start", 2008)), int(arg("--end", 2026))
    os.makedirs(OUT, exist_ok=True)
    frames = []
    for y in range(y0, y1 + 1):
        f = os.path.join(OUT, f"ksav_{y}.csv")
        if os.path.exists(f) and "--force" not in sys.argv:
            d = pd.read_csv(f)
            print(f" {y}: on disk ({len(d)} rows)")
            frames.append(d)
            continue
        p = {"station": STATION, "network": NETWORK, "data": ",".join(FIELDS), "tz": "UTC", "format": "onlycomma",
             "latlon": "yes", "elev": "yes", "missing": "empty", "trace": "0.0001", "report_type": "3,4",
             "sts": f"{y}-01-01T00:00:00Z", "ets": f"{y + 1}-01-01T00:00:00Z"}
        for attempt in range(4):
            r = requests.get(URL, params=p, timeout=300)
            if r.status_code == 503:
                time.sleep(30 * (attempt + 1))
                continue
            break
        if r.status_code != 200:
            print(f" {y}: HTTP {r.status_code} {r.text[:200]}")
            continue
        d = pd.read_csv(io.StringIO(r.text), low_memory=False)
        d.to_csv(f, index=False)
        frames.append(d)
        print(f" {y}: {len(d)} rows | {d.valid.min() if len(d) else '-'} .. {d.valid.max() if len(d) else '-'}")
        time.sleep(2)
    if not frames:
        return
    a = pd.concat(frames, ignore_index=True)
    a["valid"] = pd.to_datetime(a["valid"], utc=True)
    for c in FIELDS:
        if c in a and c not in ("skyc1", "wxcodes"):
            a[c] = pd.to_numeric(a[c], errors="coerce").astype(float)
    a = a.drop_duplicates(["station", "valid"]).sort_values("valid")
    # hourly series: prefer the routine report nearest the top of the hour (METARs at ~:53)
    a["hour"] = a["valid"].dt.round("h")
    h = a.groupby("hour").agg({c: "last" for c in FIELDS if c in a}).reset_index()
    h["ws_ms"] = h["sknt"] * 0.514444
    h.to_csv(os.path.join(OUT, "ksav_hourly.csv"), index=False)
    cov = h.groupby(h.hour.dt.year).agg(hours=("tmpf", "size"), wind_ok=("drct", lambda s: s.notna().mean()),
                                        temp_ok=("tmpf", lambda s: s.notna().mean()))
    print("\nhourly coverage by year:\n", cov.round(3).to_string())
    print(f"\nwrote {OUT}\\ksav_YYYY.csv and ksav_hourly.csv")


if __name__ == "__main__":
    main()
