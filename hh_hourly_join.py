import os, glob, sys
import numpy as np, pandas as pd

# hh_hourly_join v4 (2026-10-11, chat v1.0.16): CALIB_SITE -> ogeecheeton; PORT comment corrected; pm25a_/pm25b_ single-channel
#   series; hh_missing_by_sector_v1.csv. v3 (2026-10-11): KSAV -1 h shift. Details in patch_join_v4.py.
# hh_hourly_join v3 - DATA ASSEMBLY + DIAGNOSTICS + PRELIMINARY CONTRASTS for the four HH/CFEJ areas.
# Lives in cear_8903_repo; reads/writes data under C:\Users\TimothyLeung.
# 1 PurpleAir: EPA hourly QC (|A-B|<=5 ug/m3 or <70% rel. diff; Barkjohn et al. 2022) + US-wide correction
#   (0.524*cf1 - 0.0862*RH + 5.75; Barkjohn et al. 2021). Missing sensor RH filled from KSAV (flagged rh_imputed).
#   Local correction vs AQS L&A reported as a sensitivity.
# 2 Meteorology: KSAV wind components, calm flag, Pasquill-Gifford stability class by Turner's method.
# 3 Diagnostics: ACF/PACF of deseasonalised anomalies, effective n, block length, cross-site correlation, VIF,
#   robust outliers, drift vs L&A by month, coverage by month.
# 4 Windows: post26 = [OPEN, END); pre26 = the same length immediately before OPEN; ctrl25 = post26 shifted back
#   one year (seasonal control). HMS smoke days (events\hms_smoke_flags.csv) are excluded from PM2.5 contrasts.
# 5 Estimand: within-sector difference-in-differences
#      DiD = [E(y | port, post26) - E(y | other, post26)] - [E(y | port, base) - E(y | other, base)],
#   base in {ctrl25, pre26}, y in {pm25_s, pm25_s - pm25_tybee, TEMPO NO2 at the site cell}.
#   Uncertainty by day-block bootstrap (calendar days resampled with replacement). Descriptive, not inferential:
#   one intervention, three correlated sites, sensor gaps, and a wind-regime shift between windows.
# 6 Sensitivity: the DiD is re-estimated at sector half-widths 20/30/45 deg (Assumption 1 of the preliminary analysis
#   should be insensitive to the width). The reference comparison is extended into 2026 from epa_pm25_2026.csv (AQS) and
#   airq\airnow_hourly_2026.csv (AirNow, via airq_pull.py --airnow-range) to separate a sensor change from an atmospheric
#   one (Assumption 4 / coefficient phi); AirNow supplies only the days the AQS Data Mart has not yet posted.
D = r"C:\Users\TimothyLeung" + "\\"
TZ = "America/New_York"
OPEN, END = "2026-07-15", "2026-10-02"  # Brampton Road Connector opening; END is exclusive and tracks data accrual
SENSORS = {55353: "ogeecheeton", 177899: "hudson", 176259: "woodville", 203179: "tybee"}
BACKGROUND = "tybee"
SITE = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
        "tybee": (31.994675, -80.84849)}
PORT = {"GCT": (32.1300, -81.1450)}  # P of Def. 1.3 (TeX); same point as met/tada_station_coords_v1 and hh_source_split.py; SECTOR_SENS carries the half-width sensitivity
KSAV = (32.1276, -81.2021)
SECTOR_DEG, CALM_KT, N_BOOT = 30, 2, 600
SECTOR_SENS = (20, 30, 45)
LA_SITE, CALIB_SITE = "1002", "ogeecheeton"  # v4: hudson B/A 0.47-0.64 (met/west_sensor_health_monthly_v1)
rng = np.random.default_rng(8903)
HH = [s for s in SENSORS.values() if s != BACKGROUND]

def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2)
    y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360

def angdiff(a, b):
    return np.abs((a - b + 180) % 360 - 180)

def solar_elev(t_utc, lat, lon):
    doy = t_utc.dt.dayofyear.values
    hr = t_utc.dt.hour.values + t_utc.dt.minute.values / 60
    g = 2 * np.pi / 365 * (doy - 1 + (hr - 12) / 24)
    decl = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g) - 0.006758 * np.cos(2 * g)
            + 0.000907 * np.sin(2 * g) - 0.002697 * np.cos(3 * g) + 0.00148 * np.sin(3 * g))
    eqt = 229.18 * (0.000075 + 0.001868 * np.cos(g) - 0.032077 * np.sin(g) - 0.014615 * np.cos(2 * g)
                    - 0.040849 * np.sin(2 * g))
    tst = hr * 60 + eqt + 4 * lon
    ha = np.radians(tst / 4 - 180)
    la = np.radians(lat)
    return np.degrees(np.arcsin(np.sin(la) * np.sin(decl) + np.cos(la) * np.cos(decl) * np.cos(ha)))

def turner_pg(ws_ms, elev, sky, ceil_ft):
    """Turner (1964) stability class 1(A)..7(G). Cloud cover from METAR sky code (oktas proxy).

v3 (2026-10-11, chat v1.0.14): KSAV hourly index shifted by -1 h before every join. met/ksav_hourly.csv labels the END of the hour,
PurpleAir/AQS/1-min label the START; v2 therefore paired PM hour t with the wind of hour t+1 (sector label, calm flag, met_cell, RH fill).
Established in hh_wind_audit.py (met/wind_audit_lag_v1.csv), not assumed. Column met_label_shift_h records the shift in the output.
Expected effect: modest (hourly autocorrelation) but systematic; diff every met/ table against its v2 after re-running the chain.
"""
    okt = sky.map({"CLR": 0, "SKC": 0, "FEW": 2, "SCT": 4, "BKN": 6, "OVC": 8, "VV ": 8}).astype(float).fillna(4)
    knots = ws_ms / 0.514444
    night = elev <= 0
    ins = np.select([elev > 60, elev > 35, elev > 15], [4, 3, 2], 1)
    ins = np.where((okt >= 8) & (ceil_ft < 7000), ins - 2, np.where((okt >= 8) & (ceil_ft < 16000), ins - 1, ins))
    ins = np.where(okt >= 8, np.minimum(ins, 1), np.clip(ins, 1, 4))
    nri = np.where(night, np.where(okt <= 4, -2, -1), ins)
    nri = np.where(okt >= 8, 0, nri)
    sp = np.digitize(knots, [2, 4, 6, 7, 8, 10, 11, 12])
    table = np.array([[1, 1, 2, 3, 4, 6, 7], [1, 2, 2, 3, 4, 6, 7], [1, 2, 3, 4, 4, 5, 6], [2, 2, 3, 4, 4, 5, 6],
                      [2, 2, 3, 4, 4, 4, 5], [2, 3, 3, 4, 4, 4, 5], [3, 3, 4, 4, 4, 4, 5], [3, 3, 4, 4, 4, 4, 4],
                      [3, 4, 4, 4, 4, 4, 4]])
    col = {4: 0, 3: 1, 2: 2, 1: 3, 0: 4, -1: 5, -2: 6}
    return np.array([table[s, col[int(n)]] for s, n in zip(sp, nri)])

def acf(x, lags):
    x = x - np.nanmean(x)
    v = np.nanmean(x * x)
    out = []
    for k in lags:
        a, b = (x[:-k], x[k:]) if k else (x, x)
        m = ~np.isnan(a) & ~np.isnan(b)
        out.append(np.mean(a[m] * b[m]) / v if m.sum() > 30 else np.nan)
    return np.array(out)

def pacf(r, n):
    phi = np.zeros((n + 1, n + 1))
    out = [1.0, r[1]]
    phi[1, 1] = r[1]
    for k in range(2, n + 1):
        num = r[k] - sum(phi[k - 1, j] * r[k - j] for j in range(1, k))
        den = 1 - sum(phi[k - 1, j] * r[j] for j in range(1, k))
        phi[k, k] = num / den
        for j in range(1, k):
            phi[k, j] = phi[k - 1, j] - phi[k, k] * phi[k - 1, k - j]
        out.append(phi[k, k])
    return np.array(out)

def correct(cf1, rh):
    return 0.524 * cf1 - 0.0862 * rh + 5.75

def windows(loc):
    o, e = pd.Timestamp(OPEN, tz=TZ), pd.Timestamp(END, tz=TZ)
    L = e - o
    w = pd.Series("other", index=loc)
    w[(loc >= o) & (loc < e)] = "post26"
    w[(loc >= o - L) & (loc < o)] = "pre26"
    w[(loc >= o - pd.DateOffset(years=1)) & (loc < e - pd.DateOffset(years=1))] = "ctrl25"
    return w.values

def smoke_days():
    """Dates with any HMS smoke polygon over any site, from hms_smoke.py output; empty set if absent."""
    f = D + "events\\hms_smoke_flags.csv"
    if not os.path.exists(f):
        print("  (no events\\hms_smoke_flags.csv; smoke exclusion skipped)")
        return set()
    s = pd.read_csv(f, dtype=str)
    datecol = s.columns[0]
    body = s.drop(columns=[datecol]).fillna("none")
    flag = body.apply(lambda r: any(v.strip().lower() not in ("none", "", "nan") for v in r), axis=1)
    days = set(pd.to_datetime(s.loc[flag, datecol]).dt.date)
    print(f"  HMS smoke days excluded from PM2.5 contrasts: {len(days)}")
    return days

def did(d, s, var, base, B, fp=None):
    """Day-block bootstrap DiD. d has columns date, win, fromport_<s>, var; fp overrides the sector flag.
    Returns (est, lo, hi, n_days) or None when either window has fewer than 48 valid hours."""
    flag = d[f"fromport_{s}"] if fp is None else fp.loc[d.index]
    d = d.assign(fp=flag.values)[d.win.isin([base, "post26"])][["date", "win", "fp", var]].dropna()
    if d.groupby("win").size().reindex([base, "post26"]).fillna(0).min() < 48:
        return None
    g = d.groupby(["date", "win", "fp"])[var].agg(["sum", "count"]).reset_index()
    days = g.date.unique()
    D, idx, wi = len(days), {k: i for i, k in enumerate(days)}, {base: 0, "post26": 1}
    S, C = np.zeros((D, 2, 2)), np.zeros((D, 2, 2))
    for r in g.itertuples(index=False):
        S[idx[r.date], wi[r.win], int(r.fp)] += r.sum
        C[idx[r.date], wi[r.win], int(r.fp)] += r.count
    def est(sel):
        ss, cc = S[sel].sum(0), C[sel].sum(0)
        if (cc == 0).any():
            return np.nan
        m = ss / cc
        return (m[1, 1] - m[1, 0]) - (m[0, 1] - m[0, 0])
    bs = np.array([est(rng.integers(0, D, D)) for _ in range(B)])
    bs = bs[~np.isnan(bs)]
    return est(np.arange(D)), *np.percentile(bs, [2.5, 97.5]), D

def main():
    # --- meteorology
    met = pd.read_csv(D + "met\\ksav_hourly.csv")
    met["hour"] = pd.to_datetime(met.hour, utc=True)
    met = met.drop_duplicates("hour").set_index("hour").sort_index()
    for c in ("drct", "sknt", "ws_ms", "tmpf", "relh", "skyl1"):
        met[c] = pd.to_numeric(met[c], errors="coerce").astype(float)
    met["calm"] = met.sknt.fillna(0) < CALM_KT
    rad = np.radians(met.drct)
    met["u_ms"], met["v_ms"] = -met.ws_ms * np.sin(rad), -met.ws_ms * np.cos(rad)
    elev = solar_elev(met.index.to_series(), *KSAV)
    met["solar_elev"] = elev
    met["pg_class"] = turner_pg(met.ws_ms.fillna(0).values, elev, met.skyc1.astype(str).str[:3],
                                met.skyl1.fillna(99999).values)
    # v3 (2026-10-11, hh_wind_audit.py / met/wind_audit_lag_v1.csv): met/ksav_hourly.csv labels the END of the averaging hour
    # (the HH:53 observation rounded up): ISD hour t matches AQS hour t-1 and the IEM one-minute hour mean at t-1. PurpleAir below
    # is floored to the START of the hour. Solar elevation and the Turner class were computed above at the observation time; the
    # index is shifted here so that every downstream join (PurpleAir, AQS, the 1-min file) pairs PM hour t with the wind of hour t.
    MET_LABEL_SHIFT_H = -1
    met.index = met.index + pd.Timedelta(hours=MET_LABEL_SHIFT_H)
    met["met_label_shift_h"] = MET_LABEL_SHIFT_H
    print(f"KSAV hourly index shifted by {MET_LABEL_SHIFT_H} h (end-of-hour label -> start-of-hour, matching PurpleAir/AQS)")

    # --- PurpleAir QC, RH fill, EPA correction
    rows = []
    need = ("sensor_index", "time_utc", "pm2.5_cf_1_a", "pm2.5_cf_1_b", "humidity_a", "temperature_a")
    for f in glob.glob(D + "purpleair\\pa_[0-9]*.csv"):  # raw pulls only; derived pa_qc_* tables share the prefix
        d = pd.read_csv(f)
        if any(c not in d.columns for c in need):
            print(f"  skipped {os.path.basename(f)}: not a raw PurpleAir pull")
            continue
        idx = int(d.sensor_index.iloc[0])
        if idx not in SENSORS:
            continue
        for c in ("pm2.5_cf_1_a", "pm2.5_cf_1_b", "humidity_a", "temperature_a"):
            d[c] = pd.to_numeric(d[c], errors="coerce").astype(float)
        a, b = d["pm2.5_cf_1_a"], d["pm2.5_cf_1_b"]
        rel = (a - b).abs() / ((a + b) / 2).replace(0, np.nan) * 100
        d["ab_ok"] = a.notna() & b.notna() & (((a - b).abs() <= 5) | (rel < 70))
        d["cf1"] = (a + b) / 2
        d["hour"] = pd.to_datetime(d.time_utc, utc=True).dt.floor("h")
        d["site"] = SENSORS[idx]
        d["cf1_a"], d["cf1_b"] = a, b
        rows.append(d[["site", "hour", "cf1", "cf1_a", "cf1_b", "humidity_a", "temperature_a", "ab_ok"]])
    pa = pd.concat(rows, ignore_index=True).drop_duplicates(["site", "hour"])
    pa = pa.join(met[["relh", "tmpf"]], on="hour")
    pa["rh_imputed"] = False
    print("sensor RH fill from KSAV (fit on hours with both):")
    for s, g in pa.groupby("site"):
        ok = g.humidity_a.between(1, 100) & g.relh.notna() & g.tmpf.notna()
        miss = ~g.humidity_a.between(1, 100) & g.relh.notna() & g.tmpf.notna()
        if ok.sum() > 500 and miss.any():
            X = np.c_[np.ones(ok.sum()), g.relh[ok], g.tmpf[ok]]
            beta, *_ = np.linalg.lstsq(X, g.humidity_a[ok].values, rcond=None)
            pred = X @ beta
            r2 = 1 - ((g.humidity_a[ok] - pred) ** 2).sum() / ((g.humidity_a[ok] - g.humidity_a[ok].mean()) ** 2).sum()
            Xm = np.c_[np.ones(miss.sum()), g.relh[miss], g.tmpf[miss]]
            pa.loc[g.index[miss], "humidity_a"] = np.clip(Xm @ beta, 0, 100)
            pa.loc[g.index[miss], "rh_imputed"] = True
            print(f"  {s:12s} filled {int(miss.sum()):5d} h | fit n={int(ok.sum())} R2={r2:.2f} "
                  f"coef [1, KSAV RH, KSAV T] = {np.round(beta, 3).tolist()}")
    pa["valid"] = pa.ab_ok & pa.humidity_a.between(0, 100) & (pa.cf1 <= 300)
    pa["pm25"] = np.where(pa.valid, correct(pa.cf1, pa.humidity_a), np.nan)
    okab = pa.humidity_a.between(0, 100)
    pa["pm25_a"] = np.where(okab & pa.cf1_a.notna() & (pa.cf1_a <= 300), correct(pa.cf1_a, pa.humidity_a), np.nan)
    pa["pm25_b"] = np.where(okab & pa.cf1_b.notna() & (pa.cf1_b <= 300), correct(pa.cf1_b, pa.humidity_a), np.nan)

    # --- local check / sensitivity correction vs AQS L&A (daily)
    la = None
    aqs = D + "airq\\aqs_daily_clean.csv"
    pa["local"] = pa.hour.dt.tz_convert(TZ)
    pa["date"] = pa.local.dt.strftime("%Y-%m-%d")
    if os.path.exists(aqs):
        q = pd.read_csv(aqs, dtype=str)
        q = q[(q.site_number == LA_SITE) & (q.parameter_code == "88101") & (q.primary == "True")]
        la = pd.to_numeric(q.set_index("date_local").value, errors="coerce").astype(float).rename("la")
    pa["pm25_local"] = np.nan
    if la is not None:
        dd = pa[pa.valid].groupby(["site", "date"]).agg(cf1=("cf1", "mean"), rh=("humidity_a", "mean"),
                                                        pm25=("pm25", "mean"), n=("cf1", "size")).reset_index()
        dd = dd[dd.n >= 18].join(la, on="date").dropna(subset=["la"])
        print(f"\nEPA-corrected PurpleAir vs AQS L&A (daily, >=18 valid h; AQS series ends {la.index.max()}):")
        for s, g in dd.groupby("site"):
            print(f"  {s:12s} days {len(g):4d} | r {g[['pm25', 'la']].corr().iloc[0, 1]:.3f} | "
                  f"mean diff {(g.pm25 - g.la).mean():+.2f} | ratio {g.pm25.mean() / g.la.mean():.3f}")
        cal = dd[dd.site == CALIB_SITE]
        src = CALIB_SITE
        if len(cal) < 60:
            cal, src = dd[dd.site != BACKGROUND], "pooled HH sensors (site differences absorbed - weaker)"
        X = np.c_[cal.cf1, cal.rh, np.ones(len(cal))]
        beta, *_ = np.linalg.lstsq(X, cal.la.values, rcond=None)
        res = cal.la.values - X @ beta
        print(f"  local correction fit on {src}: la = {beta[0]:.3f}*cf1 {beta[1]:+.4f}*RH {beta[2]:+.2f} | "
              f"n={len(cal)} RMSE {np.sqrt(np.mean(res ** 2)):.2f} (EPA: 0.524, -0.0862, +5.75)")
        pa["pm25_local"] = np.where(pa.valid, beta[0] * pa.cf1 + beta[1] * pa.humidity_a + beta[2], np.nan)
        dd["ym"] = dd.date.str[:7]
        drift = dd.assign(diff=dd.pm25 - dd.la).pivot_table(index="ym", columns="site", values="diff", aggfunc="mean")
        print("\nmonthly mean (EPA-corrected PA - L&A), drift check:")
        print(drift.round(2).to_string())

        # --- 2026 reference, two sources. (a) epa_pm25_2026.csv from the AQS Data Mart (official, lags by months);
        #     (b) airq\\airnow_hourly_2026.csv from AirNow (preliminary, near-real-time), used only for days AQS lacks.
        #     Column names differ between exports, so the first matching date / value / site column is used and printed.
        ref26 = None
        for cand in (D + "epa_pm25_2026.csv", D + "airq\\epa_pm25_2026.csv", D + "cear_8903_repo\\epa_pm25_2026.csv"):
            if not os.path.exists(cand):
                continue
            q6 = pd.read_csv(cand, dtype=str)
            cols = {c.lower(): c for c in q6.columns}
            dcol = next((cols[k] for k in ("date_local", "date_gmt", "dateobserved", "date", "utc", "datetime") if k in cols), None)
            vcol = next((cols[k] for k in ("arithmetic_mean", "sample_measurement", "value", "concentration", "first_max_value") if k in cols), None)
            scol = next((cols[k] for k in ("site_number", "sitename", "local_site_name", "site_name", "intl_aqs_code") if k in cols), None)
            print(f"\n2026 reference file {os.path.basename(cand)}: date={dcol} value={vcol} site={scol}")
            if dcol and vcol:
                sel = q6
                if scol:
                    m = q6[scol].astype(str).str.contains(LA_SITE, na=False) | q6[scol].astype(str).str.contains("L&A|Mercer", na=False, regex=True)
                    print(f"  rows matching L&A ({LA_SITE} / 'L&A' / 'Mercer'): {int(m.sum())} of {len(q6)}")
                    sel = q6[m] if m.any() else q6
                day6 = pd.to_datetime(sel[dcol], errors="coerce", utc=True).dt.tz_convert(TZ).dt.strftime("%Y-%m-%d")
                ref26 = pd.to_numeric(sel[vcol], errors="coerce").groupby(day6).mean().rename("la")
            break
        an = D + "airq\\airnow_hourly_2026.csv"
        if os.path.exists(an):
            a6 = pd.read_csv(an, dtype=str)
            cols = {c.lower(): c for c in a6.columns}
            tcol = next((cols[k] for k in ("utc", "datetime", "date_utc", "time_utc") if k in cols), None)
            vcol = next((cols[k] for k in ("value", "rawconcentration", "concentration") if k in cols), None)
            scol = next((cols[k] for k in ("sitename", "site_name", "intl_aqs_code", "site") if k in cols), None)
            pcol = next((cols[k] for k in ("parameter", "param") if k in cols), None)
            print(f"\nAirNow hourly file: time={tcol} value={vcol} site={scol} parameter={pcol}")
            if tcol and vcol:
                if pcol:
                    a6 = a6[a6[pcol].astype(str).str.upper().str.contains("PM2.5|PM25", regex=True)]
                if scol:
                    m = a6[scol].astype(str).str.contains("L&A|L & A|Mercer|" + LA_SITE, na=False, regex=True)
                    print(f"  rows matching L&A: {int(m.sum())} of {len(a6)}; sites present: {sorted(a6[scol].astype(str).unique())[:8]}")
                    a6 = a6[m] if m.any() else a6
                tt = pd.to_datetime(a6[tcol], errors="coerce", utc=True).dt.tz_convert(TZ)
                v = pd.to_numeric(a6[vcol], errors="coerce")
                v = v.where(v >= 0)
                g6 = pd.DataFrame({"d": tt.dt.strftime("%Y-%m-%d"), "v": v}).dropna().groupby("d").v.agg(["mean", "count"])
                an_daily = g6[g6["count"] >= 18]["mean"].rename("la")
                print(f"  AirNow daily means with >= 18 h: {len(an_daily)}"
                      + (f" ({an_daily.index.min()} .. {an_daily.index.max()})" if len(an_daily) else ""))
                ref26 = an_daily if ref26 is None else pd.concat([ref26, an_daily[~an_daily.index.isin(ref26.index)]]).sort_index()
        if ref26 is not None:
            la_all = pd.concat([la, ref26[~ref26.index.isin(la.index)]]).sort_index()
            dd6 = pa[pa.valid].groupby(["site", "date"]).agg(pm25=("pm25", "mean"), n=("cf1", "size")).reset_index()
            dd6 = dd6[dd6.n >= 18].join(la_all, on="date").dropna(subset=["la"])
            dd6["win"] = windows(pd.DatetimeIndex(pd.to_datetime(dd6.date)).tz_localize(TZ))
            bias = dd6.assign(diff=dd6.pm25 - dd6.la).pivot_table(index="win", columns="site", values="diff", aggfunc=["mean", "count"])
            bias.to_csv(D + "hh_refbias_v2.csv")
            print("\nEPA-corrected PA - reference, by window (a Tybee bias that moves while the HH biases hold is a sensor change;")
            print("  the reverse is atmosphere; a shift common to all four is a level shift that cancels in the DiD):")
            print(bias.round(2).to_string())
        else:
            print("\n(no 2026 reference found; run airq_pull.py --airnow-range 2026-07-01 2026-10-01 to create airq\\airnow_hourly_2026.csv)")

    print("\nQC (hours): received | A/B fail | RH missing->filled | valid")
    for s, g in pa.groupby("site"):
        print(f"  {s:12s} {len(g):6d} | {int((~g.ab_ok).sum()):5d} | {int(g.rh_imputed.sum()):5d} | {int(g.valid.sum()):6d}")

    # --- wide hourly table
    W = pa.pivot_table(index="hour", columns="site", values="pm25")
    W.columns = [f"pm25_{c}" for c in W.columns]
    WL = pa.pivot_table(index="hour", columns="site", values="pm25_local")
    WL.columns = [f"pm25loc_{c}" for c in WL.columns]
    WA = pa.pivot_table(index="hour", columns="site", values="pm25_a"); WA.columns = [f"pm25a_{c}" for c in WA.columns]
    WB = pa.pivot_table(index="hour", columns="site", values="pm25_b"); WB.columns = [f"pm25b_{c}" for c in WB.columns]
    H = W.join(WL).join(WA).join(WB).join(met[["drct", "sknt", "ws_ms", "u_ms", "v_ms", "tmpf", "relh", "calm", "solar_elev", "pg_class"]])
    full = pd.date_range(H.index.min(), H.index.max(), freq="h", tz="UTC")
    H = H.reindex(full)
    H.index.name = "hour_utc"
    loc = H.index.tz_convert(TZ)
    for s in HH:
        b = bearing(SITE[s], PORT["GCT"])
        H[f"fromport_{s}"] = (~H.calm.astype("boolean").fillna(True)) & (angdiff(H.drct, b) <= SECTOR_DEG)
        H[f"excess_{s}"] = H[f"pm25_{s}"] - H[f"pm25_{BACKGROUND}"]
    tf = D + "sat_tempo\\pixels.csv.gz"
    if os.path.exists(tf):
        te = pd.read_csv(tf, compression="gzip", usecols=["time_utc", "lat", "lon", "no2_trop", "good"])
        te = te[te.good]
        te["hour"] = pd.to_datetime(te.time_utc, format="mixed", utc=True).dt.floor("h")
        lats, lons = np.sort(te.lat.unique()), np.sort(te.lon.unique())
        for s, (la_, lo_) in SITE.items():
            gl, gn = lats[np.abs(lats - la_).argmin()], lons[np.abs(lons - lo_).argmin()]
            H[f"no2_{s}"] = te[(te.lat == gl) & (te.lon == gn)].groupby("hour").no2_trop.mean()
        print(f"\nTEMPO: {te.hour.min()} .. {te.hour.max()} | {te.hour.nunique()} scan-hours joined")
    H["win"] = windows(loc)
    H["date_local"] = loc.date
    smoke = smoke_days()
    H["smoke"] = pd.Series(H.date_local).isin(smoke).values
    H.to_csv(D + "hh_hourly_v2.csv")
    # v4: missingness by wind sector -- the DiD treats missing hours as ignorable; this table says whether a receptor drops out
    #     preferentially in port-sector hours. share_missing = hours with no valid PM / hours in the cell.
    mrows = []
    for s in HH:
        for w in ("ctrl25", "pre26", "post26"):
            for fp in (True, False):
                m = (H.win == w) & (H[f"fromport_{s}"] == fp)
                mrows.append({"site": s, "win": w, "fromport": fp, "hours": int(m.sum()),
                              "share_missing": round(float(H.loc[m, f"pm25_{s}"].isna().mean()), 4) if m.any() else np.nan})
    MS = pd.DataFrame(mrows)
    MS.to_csv(D + "hh_missing_by_sector_v1.csv", index=False)
    print("\nmissing share by window x sector (a port-sector excess of missing hours is non-ignorable):")
    print(MS.pivot_table(index=["site", "win"], columns="fromport", values="share_missing").round(3).to_string())

    # --- diagnostics
    ym = loc.strftime("%Y-%m")
    cov = H[[f"pm25_{s}" for s in SENSORS.values()] + ["no2_ogeecheeton"]].notna().groupby(ym).mean().round(2)
    cov.to_csv(D + "hh_coverage_v2.csv")
    print("\ncoverage share by month:\n", cov.to_string())
    lags = [1, 2, 3, 6, 12, 24, 48, 72, 120, 168]
    print("\nACF of deseasonalised anomalies (hour-of-day x month means removed):")
    print(f"  {'site':12s} " + " ".join(f"{k:>5d}" for k in lags) + " | PACF1 PACF2 PACF3 |     n n_eff block(h)")
    anoms = {}
    for s in SENSORS.values():
        x = H[f"pm25_{s}"]
        an = (x - x.groupby([loc.hour, loc.month]).transform("mean")).values.astype(float)
        anoms[s] = an
        r = acf(an, lags)
        rr = acf(an, range(0, 11))
        pc = pacf(rr, 10)
        rf = acf(an, np.arange(1, 241))
        blk = int(np.arange(1, 241)[np.argmax(rf < 0.1)]) if (rf < 0.1).any() else 240
        n = int(np.sum(~np.isnan(an)))
        neff = int(n * (1 - rr[1]) / (1 + rr[1]))
        print(f"  {s:12s} " + " ".join(f"{v:5.2f}" for v in r) + f" | {pc[1]:5.2f} {pc[2]:5.2f} {pc[3]:5.2f} | "
              f"{n:5d} {neff:5d} {blk:4d}")
    print("\ncross-site correlation of anomalies (shared regional signal => sites are not independent replicates):")
    print(pd.DataFrame(anoms, index=H.index).corr().round(2).to_string())
    X = H[["ws_ms", "relh", "tmpf", "u_ms", "v_ms", "solar_elev"]].dropna()
    print("\ncovariate VIF:", dict(zip(X.columns, np.round(np.diag(np.linalg.inv(np.corrcoef(X.values.T))), 2))))
    print("\nrobust outliers (|z| > 5 on anomalies, MAD scale) and top event days:")
    for s, an in anoms.items():
        med = np.nanmedian(an)
        mad = np.nanmedian(np.abs(an - med)) * 1.4826
        flag = np.abs((an - med) / mad) > 5
        H[f"outlier_{s}"] = flag
        days = pd.Series(flag, index=loc.date).groupby(level=0).sum()
        top = days[days > 0].sort_values(ascending=False).head(5)
        print(f"  {s:12s} {int(flag.sum()):4d} h ({flag.mean():.2%}) | top days "
              + ", ".join(f"{d}({int(n)})" for d, n in top.items()))

    # --- windows: comparability, Tybee relation, TEMPO by sector, DiD
    agg = {"hours": ("date_local", "size"), "smoke_h": ("smoke", "sum"), "ws_ms": ("ws_ms", "mean"), "relh": ("relh", "mean"),
           "tmpf": ("tmpf", "mean"), "calm": ("calm", "mean"), "stable_EFG": ("pg_class", lambda c: (c >= 5).mean())}
    agg.update({f"port_share_{s}": (f"fromport_{s}", "mean") for s in HH})
    agg.update({f"pm25_{s}": (f"pm25_{s}", "mean") for s in SENSORS.values()})
    agg.update({f"no2_{s}": (f"no2_{s}", "mean") for s in SENSORS.values() if f"no2_{s}" in H})
    wm = H.groupby("win").agg(**agg).round(3)
    wm.to_csv(D + "hh_windows_v2.csv")
    print("\nwindow comparability (port-share and meteorology shifts are confounders the formal model must absorb):")
    print(wm.to_string())
    print("\ncorrelation of each HH site with Tybee, by window:")
    print(H.groupby("win")[[f"pm25_{s}" for s in HH] + [f"pm25_{BACKGROUND}"]].corr().xs(f"pm25_{BACKGROUND}", level=1)
          .drop(columns=f"pm25_{BACKGROUND}").round(2).to_string())
    if "no2_ogeecheeton" in H:
        rows = []
        for s in HH:
            for w in ("ctrl25", "pre26", "post26"):
                for fp in (True, False):
                    m = (H.win == w) & (H[f"fromport_{s}"] == fp) & H[f"no2_{s}"].notna()
                    rows.append({"site": s, "win": w, "fromport": fp, "scans": int(m.sum()),
                                 "no2_1e15": round(H.loc[m, f"no2_{s}"].mean() / 1e15, 2),
                                 "tybee_1e15": round(H.loc[m, f"no2_{BACKGROUND}"].mean() / 1e15, 2)})
        nt = pd.DataFrame(rows)
        nt.to_csv(D + "hh_tempo_sector_v2.csv", index=False)
        print("\nTEMPO NO2 by window and wind sector (1e15 molec/cm2):")
        print(nt.to_string(index=False))
    H["date"] = H.date_local
    out = []
    for s in HH:
        for base in ("ctrl25", "pre26"):
            specs = [("pm25", H[~H.smoke], f"pm25_{s}"), ("pm25_minus_tybee", H[~H.smoke], f"excess_{s}")]
            if f"no2_{s}" in H:
                specs.append(("tempo_no2_1e15", H.assign(**{f"no2_{s}": H[f"no2_{s}"] / 1e15}), f"no2_{s}"))
            for lab, d, var in specs:
                r = did(d, s, var, base, N_BOOT)
                out.append({"site": s, "baseline": base, "measure": lab,
                            **({"did": round(r[0], 2), "ci_lo": round(r[1], 2), "ci_hi": round(r[2], 2), "days": r[3]}
                               if r else {"did": np.nan, "ci_lo": np.nan, "ci_hi": np.nan, "days": 0})})
    S = pd.DataFrame(out)
    S.to_csv(D + "hh_prepost_v2.csv", index=False)
    print("\nDiD (port - other)_post26 - (port - other)_baseline; day-block bootstrap 95% CI; PM2.5 excludes HMS smoke days:")
    print(S.to_string(index=False))
    print("  NOTE: one intervention, three correlated sites, sensor gaps, wind-regime shift -> descriptive only.")

    # --- sector-width sensitivity (Assumption 1): same estimand at half-widths SECTOR_SENS
    rows = []
    calm_ = H.calm.astype("boolean").fillna(True)
    for s in HH:
        b = bearing(SITE[s], PORT["GCT"])
        for hw in SECTOR_SENS:
            fp = (~calm_) & (angdiff(H.drct, b) <= hw)
            for base in ("ctrl25", "pre26"):
                specs = [("pm25", H[~H.smoke], f"pm25_{s}")]
                if f"no2_{s}" in H:
                    specs.append(("tempo_no2_1e15", H.assign(**{f"no2_{s}": H[f"no2_{s}"] / 1e15}), f"no2_{s}"))
                for lab, d, var in specs:
                    r = did(d, s, var, base, N_BOOT, fp=fp)
                    rows.append({"site": s, "halfwidth_deg": hw, "baseline": base, "measure": lab,
                                 "did": round(r[0], 2) if r else np.nan, "ci_lo": round(r[1], 2) if r else np.nan,
                                 "ci_hi": round(r[2], 2) if r else np.nan,
                                 "port_h_post": int((fp & (H.win == "post26")).sum()), "port_h_base": int((fp & (H.win == base)).sum())})
    SS = pd.DataFrame(rows)
    SS.to_csv(D + "hh_sector_sensitivity_v2.csv", index=False)
    print("\nsector-width sensitivity of the DiD (half-width in degrees; estimate [lo, hi]):")
    for lab in SS.measure.unique():
        t = SS[SS.measure == lab].assign(cell=lambda x: x.did.map("{:.2f}".format) + " [" + x.ci_lo.map("{:.2f}".format) + ", " + x.ci_hi.map("{:.2f}".format) + "]")
        print(f"  {lab}:")
        print(t.pivot_table(index=["site", "baseline"], columns="halfwidth_deg", values="cell", aggfunc="first").to_string())
    pa.to_csv(D + "purpleair\\derived_pa_qc_hourly_v2.csv", index=False)
    print("\nwrote hh_hourly_v2.csv, hh_prepost_v2.csv, hh_windows_v2.csv, hh_coverage_v2.csv, hh_tempo_sector_v2.csv, "
          "hh_sector_sensitivity_v2.csv, hh_refbias_v2.csv (if a 2026 reference was found), purpleair\\derived_pa_qc_hourly_v2.csv")

if __name__ == "__main__":
    main()
