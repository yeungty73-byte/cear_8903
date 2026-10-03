import os, glob, sys
import numpy as np, pandas as pd

# Hourly integration for the four HH/CFEJ areas: PurpleAir (EPA-QC + US-wide correction), KSAV wind, TEMPO NO2 at each
# sensor's grid cell, Tybee background; plus a local check of corrected PurpleAir against AQS L&A (POC-primary daily).
# Sources for the PurpleAir steps (see README): hourly QC per Barkjohn et al. 2022 (Sensors 22:9669) - valid if
# |A-B| <= 5 ug/m3 OR relative difference < 70%; correction per Barkjohn et al. 2021 (AMT 14:4617) Eq. 10:
# PM2.5 = 0.524*PA_cf1 - 0.0862*RH + 5.75 (A/B mean of cf_1; RH %). Values with PA_cf1 > 300 are flagged, not corrected
# (the 2022 extension for smoke is not needed for Savannah's range; revisit if flags appear).
# Descriptive only: same-season windows before/after the Brampton Road Connector (opened 2026-07-15).
D = r"C:\Users\TimothyLeung" + "\\"
TZ = "America/New_York"
OPEN = pd.Timestamp("2026-07-15", tz=TZ)
WIN = {"pre": ("2025-07-15", "2025-09-30"), "post": ("2026-07-15", "2026-09-30")}
SENSORS = {55353: "Ogeecheeton", 177899: "Hudson Hill", 176259: "Woodville", 203179: "Tybee (background)"}
BACKGROUND = 203179
SITE = {55353: (32.058014, -81.12940), 177899: (32.090885, -81.12134), 176259: (32.088720, -81.14223),
        203179: (31.994675, -80.84849)}
# APPROXIMATE reference points - verify on a map and edit: Garden City Terminal (container yard centre) and the
# Brampton Road Connector / Gate 3 area. Used only to define "wind from the port" sectors.
PORT = {"GCT": (32.1300, -81.1450), "Brampton_Gate3": (32.1150, -81.1300)}
SECTOR_DEG, CALM_KT = 30, 2
LA_SITE = "1002"  # AQS Savannah-L&A (~0.85 km from Hudson Hill Monitor #4)


def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2)
    y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360


def angdiff(a, b):
    return np.abs((a - b + 180) % 360 - 180)


def load_pa():
    rows = []
    for f in glob.glob(D + "purpleair\\pa_*.csv"):
        d = pd.read_csv(f)
        idx = int(d.sensor_index.iloc[0])
        if idx not in SENSORS:
            continue
        for c in ("pm2.5_cf_1_a", "pm2.5_cf_1_b", "humidity_a", "temperature_a"):
            d[c] = pd.to_numeric(d[c], errors="coerce").astype(float)
        a, b = d["pm2.5_cf_1_a"], d["pm2.5_cf_1_b"]
        rel = (a - b).abs() / ((a + b) / 2).replace(0, np.nan) * 100
        d["ab_ok"] = a.notna() & b.notna() & (((a - b).abs() <= 5) | (rel < 70))
        d["pa_cf1"] = (a + b) / 2
        d["rh_ok"] = d.humidity_a.between(0, 100)
        d["high"] = d.pa_cf1 > 300
        d["pm25"] = np.where(d.ab_ok & d.rh_ok & ~d.high, 0.524 * d.pa_cf1 - 0.0862 * d.humidity_a + 5.75, np.nan)
        d["hour"] = pd.to_datetime(d.time_utc, utc=True).dt.floor("h")
        rows.append(d[["sensor_index", "hour", "pa_cf1", "humidity_a", "temperature_a", "ab_ok", "rh_ok", "high", "pm25"]])
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def main():
    pa = load_pa()
    if pa.empty:
        sys.exit("no PurpleAir files in purpleair\\")
    pa["name"] = pa.sensor_index.map(SENSORS)
    pa["local"] = pa.hour.dt.tz_convert(TZ)
    print("PurpleAir QC (hours): received | A/B fail | RH bad | >300 | valid")
    for k, g in pa.groupby("name"):
        print(f" {k:20s} {len(g):6d} | {int((~g.ab_ok).sum()):5d} | {int((~g.rh_ok).sum()):4d} | {int(g.high.sum()):3d} | {int(g.pm25.notna().sum()):6d}")

    print("\nvalid hours by month (timeline; opening = 2026-07):")
    tl = pa[pa.pm25.notna()].groupby([pa.local.dt.strftime("%Y-%m"), "name"]).size().unstack(fill_value=0)
    print(tl.to_string())

    w = pa.pivot_table(index="hour", columns="sensor_index", values="pm25")
    w.columns = [f"pm25_{SENSORS[c].split()[0].lower()}" for c in w.columns]
    bgcol = "pm25_tybee"
    for c in [c for c in w.columns if c != bgcol]:
        w[c.replace("pm25_", "excess_")] = w[c] - w.get(bgcol)

    met = pd.read_csv(D + "met\\ksav_hourly.csv")
    met["hour"] = pd.to_datetime(met.hour, utc=True)
    met = met.set_index("hour")[["drct", "sknt", "ws_ms", "tmpf", "relh"]]
    H = w.join(met, how="left")
    calm = H.sknt.fillna(0) < CALM_KT
    for idx, nm in SENSORS.items():
        if idx == BACKGROUND:
            continue
        key = nm.split()[0].lower()
        for pn, pt in PORT.items():
            b = bearing(SITE[idx], pt)
            H[f"from_{pn}_{key}"] = (~calm) & (angdiff(H.drct, b) <= SECTOR_DEG)
            print(f" bearing {nm} -> {pn}: {b:5.1f} deg (wind from {b:.0f} +/- {SECTOR_DEG} = from the port)")
    H["calm"] = calm

    tf = D + "sat_tempo\\pixels.csv.gz"
    if os.path.exists(tf):
        te = pd.read_csv(tf, compression="gzip", usecols=["time_utc", "lat", "lon", "no2_trop", "good"])
        te = te[te.good]
        te["hour"] = pd.to_datetime(te.time_utc, utc=True).dt.floor("h")
        lats, lons = np.sort(te.lat.unique()), np.sort(te.lon.unique())
        for idx, nm in SENSORS.items():
            la, lo = lats[np.abs(lats - SITE[idx][0]).argmin()], lons[np.abs(lons - SITE[idx][1]).argmin()]
            s = te[(te.lat == la) & (te.lon == lo)].groupby("hour").no2_trop.mean()
            H[f"no2_{nm.split()[0].lower()}"] = s
        print(f"\nTEMPO pixels joined: {te.hour.min()} .. {te.hour.max()} ({te.hour.nunique()} scan-hours)")
    H.index.name = "hour_utc"
    H.to_csv(D + "hh_hourly.csv")
    pa.to_csv(D + "purpleair\\pa_qc_hourly.csv", index=False)

    loc = H.index.tz_convert(TZ)
    out = []
    for wn, (a, b) in WIN.items():
        m = (loc >= pd.Timestamp(a, tz=TZ)) & (loc < pd.Timestamp(b, tz=TZ) + pd.Timedelta(days=1))
        for idx, nm in SENSORS.items():
            if idx == BACKGROUND:
                continue
            key = nm.split()[0].lower()
            pm, ex = H[f"pm25_{key}"], H.get(f"excess_{key}")
            fr = H[f"from_GCT_{key}"]
            no2 = H.get(f"no2_{key}")
            for sec, sel in (("all", m), ("from port", m & fr), ("not from port", m & ~fr & ~H.calm)):
                out.append({"window": wn, "area": nm, "wind": sec, "pm25_hours": int(pm[sel].notna().sum()),
                            "pm25_mean": pm[sel].mean(), "excess_vs_tybee": ex[sel].mean() if ex is not None else np.nan,
                            "no2_scans": int(no2[sel].notna().sum()) if no2 is not None else 0,
                            "no2_mean_1e15": no2[sel].mean() / 1e15 if no2 is not None else np.nan})
    S = pd.DataFrame(out)
    print("\nsame-season comparison (15 Jul - 30 Sep), DESCRIPTIVE ONLY:")
    print(S.round(2).to_string(index=False))
    S.to_csv(D + "hh_prepost_summary.csv", index=False)

    aqs = D + "airq\\aqs_daily_clean.csv"
    if os.path.exists(aqs):
        q = pd.read_csv(aqs, dtype=str)
        q = q[(q.site_number == LA_SITE) & (q.parameter_code == "88101") & (q.primary == "True")]
        q["value"] = pd.to_numeric(q.value, errors="coerce").astype(float)
        la = q.set_index("date_local").value
        print("\ncorrected PurpleAir daily mean vs AQS L&A (local check of the US-wide correction):")
        for idx, nm in SENSORS.items():
            g = pa[(pa.sensor_index == idx) & pa.pm25.notna()]
            dd = g.groupby(g.local.dt.strftime("%Y-%m-%d")).agg(pm25=("pm25", "mean"), n=("pm25", "size"))
            dd = dd[dd.n >= 18].join(la.rename("aqs"), how="inner").dropna()
            if len(dd) > 10:
                print(f" {nm:20s} days {len(dd):4d} | r {dd[['pm25', 'aqs']].corr().iloc[0, 1]:.3f} | "
                      f"mean PA-AQS {(dd.pm25 - dd.aqs).mean():+.2f} ug/m3 | ratio {dd.pm25.mean() / dd.aqs.mean():.3f}")
    print("\nwrote hh_hourly.csv, hh_prepost_summary.csv, purpleair\\pa_qc_hourly.csv")


if __name__ == "__main__":
    main()
