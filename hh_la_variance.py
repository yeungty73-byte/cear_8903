#!/usr/bin/env python3
"""hh_la_variance.py v1.1 -- public AQS L&A summer port-sector variance (C5 remedy).

v1.1 fixes the AQS endpoint: sample-level hourly observations are served by sampleData/bySite,
not hourlyData/bySite. The API permits one calendar year per request, so this script requests each
June--September block separately, caches it, then joins KSAV hourly wind.

For summer j in 2018,...,2025:
  Y_t = alpha_{hour(t),month(t)} + beta_j Port_LA(t) + e_t.
The across-year sample variance of beta_j measures historical summer port-sector variability at L&A.
It does not identify connector adoption.

Usage: python hh_la_variance.py [--refresh] [--years 2018,2019,...,2025]
Outputs: hh_la_summer_variance_v1.csv, hh_la_summer_hourly_v1.csv
"""
from pathlib import Path
import os, argparse, math
import numpy as np
import pandas as pd
import requests
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parent
AIRQ, MET = ROOT / "airq", ROOT / "met" / "ksav_hourly.csv"
STATE, COUNTY, SITE, PARAM = "13", "051", "1002", "88101"
PORT, HALF, CALM_KT, TZ = (32.1300, -81.1450), 30.0, 2.0, "America/New_York"


def env(name):
    v = os.environ.get(name)
    if v: return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, name)[0]
    except Exception:
        return None


def bearing(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1])); dl = lo2 - lo1
    x = math.sin(dl) * math.cos(la2)
    y = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(dl)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)


def pull_year(year, refresh=False):
    AIRQ.mkdir(exist_ok=True); cache = AIRQ / f"la_hourly_{year}.csv"
    if cache.exists() and not refresh: return pd.read_csv(cache)
    email, key = env("AQS_EMAIL"), env("AQS_KEY")
    if not email or not key: raise SystemExit("Set AQS_EMAIL and AQS_KEY before an uncached request.")
    par = dict(email=email, key=key, param=PARAM, bdate=f"{year}0601", edate=f"{year}0930", state=STATE, county=COUNTY, site=SITE)
    r = requests.get("https://aqs.epa.gov/data/api/sampleData/bySite", params=par, timeout=180)
    try: js = r.json()
    except Exception: raise SystemExit(f"AQS HTTP {r.status_code}: {r.text[:500]}")
    header = js.get("Header", [{}])[0]
    if r.status_code != 200 or header.get("status") != "Success":
        raise SystemExit(f"AQS {r.status_code}: {header.get('status')} — {header.get('request_time')} — {header}")
    d = pd.DataFrame(js.get("Data", []))
    if d.empty: raise SystemExit(f"AQS returned no L&A sample rows for {year}")
    d.to_csv(cache, index=False); return d


def clean_aqs(d):
    d = d.copy()
    dur = d.get("sample_duration", pd.Series("", index=d.index)).astype(str).str.upper()
    d = d[dur.str.contains(r"1 HOUR|60-MINUTE|1HR", regex=True, na=False)].copy()
    if d.empty:
        available = pd.Series(dur).value_counts().head(20).to_dict()
        raise ValueError(f"no one-hour sample rows; observed durations: {available}")
    d["value"] = pd.to_numeric(d["sample_measurement"], errors="coerce")
    d["dt_local"] = pd.to_datetime(d["date_local"] + " " + d["time_local"])
    d["lat"] = pd.to_numeric(d["latitude"], errors="coerce"); d["lon"] = pd.to_numeric(d["longitude"], errors="coerce")
    d["nobs"] = pd.to_numeric(d.get("observation_count", pd.Series(1, index=d.index)), errors="coerce").fillna(1)
    d = d[d.value.notna()].sort_values("nobs", ascending=False)
    return d.groupby("dt_local", as_index=False).agg(value=("value", "mean"), lat=("lat", "first"), lon=("lon", "first"), nobs=("nobs", "max"))


def load_met():
    if not MET.exists(): raise SystemExit(f"missing {MET}; run ksav_pull.py first")
    m = pd.read_csv(MET); hour_col = "hour" if "hour" in m.columns else "hour_utc"
    m["hour_utc"] = pd.to_datetime(m[hour_col], utc=True)
    return m[[c for c in ("hour_utc", "drct", "sknt", "ws_ms") if c in m.columns]].drop_duplicates("hour_utc")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--refresh", action="store_true"); ap.add_argument("--years", default="2018,2019,2020,2021,2022,2023,2024,2025")
    a = ap.parse_args(); years = [int(x) for x in a.years.split(",")]; met = load_met(); out, hourly = [], []
    for yr in years:
        print(f"AQS L&A {yr}: {'requesting' if a.refresh or not (AIRQ / f'la_hourly_{yr}.csv').exists() else 'using cache'}", flush=True)
        q = clean_aqs(pull_year(yr, a.refresh))
        q["hour_utc"] = q.dt_local.dt.tz_localize(TZ, ambiguous="NaT", nonexistent="shift_forward").dt.tz_convert("UTC")
        d = q.merge(met, on="hour_utc", how="left").dropna(subset=["drct", "sknt", "value"])
        if d.empty: raise ValueError(f"{yr}: no joined AQS x KSAV hours")
        b = bearing((float(d.lat.dropna().iloc[0]), float(d.lon.dropna().iloc[0])), PORT)
        d["port"] = (d.sknt >= CALM_KT) & (angdiff(d.drct, b) <= HALF)
        d["hod"] = d.dt_local.dt.hour.astype(str); d["month"] = d.dt_local.dt.month.astype(str)
        fit = smf.ols("value ~ port + C(hod):C(month)", data=d).fit(cov_type="HC1")
        beta, se = float(fit.params.get("port[T.True]", np.nan)), float(fit.bse.get("port[T.True]", np.nan))
        raw = d.groupby("port").value.mean()
        out.append(dict(year=yr, hours=len(d), port_hours=int(d.port.sum()), port_share=float(d.port.mean()), bearing_deg=b,
                        beta_adjusted=beta, se_HC1=se, raw_port=float(raw.get(True, np.nan)), raw_other=float(raw.get(False, np.nan)), raw_increment=float(raw.get(True, np.nan)-raw.get(False, np.nan))))
        d["year"] = yr; hourly.append(d[["year", "dt_local", "hour_utc", "value", "drct", "sknt", "port"]])
    res = pd.DataFrame(out); beta = res.beta_adjusted.dropna()
    res = pd.concat([res, pd.DataFrame([dict(year="across_years", hours=res.hours.sum(), port_hours=res.port_hours.sum(), port_share=np.average(res.port_share, weights=res.hours), bearing_deg=res.bearing_deg.mean(), beta_adjusted=beta.mean(), se_HC1=beta.std(ddof=1), raw_port=np.nan, raw_other=np.nan, raw_increment=np.nan, beta_sample_variance=beta.var(ddof=1), beta_min=beta.min(), beta_max=beta.max(), years=len(beta))])], ignore_index=True)
    res.to_csv(ROOT / "hh_la_summer_variance_v1.csv", index=False); pd.concat(hourly, ignore_index=True).to_csv(ROOT / "hh_la_summer_hourly_v1.csv", index=False)
    print("L&A summer port-sector increment, adjusted for hour-of-day x calendar-month")
    print(res.round(3).to_string(index=False)); print("wrote hh_la_summer_variance_v1.csv, hh_la_summer_hourly_v1.csv")

if __name__ == "__main__": main()
