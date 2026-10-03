import os, glob, sys
import numpy as np, pandas as pd

# hh_hourly_join v2.1 - DATA ASSEMBLY + DIAGNOSTICS for the four HH/CFEJ areas. Not an inferential analysis.
# Lives in cear_8903_repo; reads/writes data under C:\Users\TimothyLeung. Design: ANALYSIS_PLAN.md.
# v2.1: only raw PurpleAir downloads (purpleair\pa_<sensor>_<start>_<end>.csv) are read; derived files are skipped.
#  1 PurpleAir: EPA hourly QC (|A-B|<=5 ug/m3 or <70% rel. diff; Barkjohn et al. 2022) + US-wide correction
#    (0.524*cf1 - 0.0862*RH + 5.75; Barkjohn et al. 2021). Missing sensor RH filled from KSAV (flagged).
#    Local correction vs AQS L&A as a sensitivity.
#  2 Meteorology: KSAV wind components, calm flag, Pasquill-Gifford class (Turner method).
#  3 Diagnostics: ACF/PACF of deseasonalised anomalies, effective n, block length, cross-site correlation, VIF,
#    robust outliers + event days, drift vs L&A by month.
#  4 Exploratory before/after: within-hour-of-day contrast with moving-block bootstrap (ACF-chosen block length).
D = r"C:\Users\TimothyLeung" + "\\"
TZ = "America/New_York"
WIN = {"pre": ("2025-07-15", "2025-10-01"), "post": ("2026-07-15", "2026-10-01")}
SENSORS = {55353: "ogeecheeton", 177899: "hudson", 176259: "woodville", 203179: "tybee"}
BACKGROUND = "tybee"
SITE = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
        "tybee": (31.994675, -80.84849)}
PORT = {"GCT": (32.1300, -81.1450)}  # APPROXIMATE - verify on a map and edit
KSAV = (32.1276, -81.2021)
SECTOR_DEG, CALM_KT, N_BOOT = 30, 2, 400
LA_SITE, CALIB_SITE = "1002", "hudson"
NEED = ["pm2.5_cf_1_a", "pm2.5_cf_1_b", "humidity_a", "temperature_a", "time_utc", "sensor_index"]
rng = np.random.default_rng(8903)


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
    """Turner (1964) stability class 1(A)..7(G). Cloud cover from METAR sky code (oktas proxy)."""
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


def load_purpleair():
    rows, skipped = [], []
    for f in sorted(glob.glob(D + "purpleair\\pa_[0-9]*_*.csv")):
        d = pd.read_csv(f, nrows=0)
        if not set(NEED) <= set(d.columns):
            skipped.append(os.path.basename(f))
            continue
        d = pd.read_csv(f)
        idx = int(d.sensor_index.iloc[0])
        if idx not in SENSORS:
            continue
        for c in NEED[:4]:
            d[c] = pd.to_numeric(d[c], errors="coerce").astype(float)
        a, b = d["pm2.5_cf_1_a"], d["pm2.5_cf_1_b"]
        rel = (a - b).abs() / ((a + b) / 2).replace(0, np.nan) * 100
        d["ab_ok"] = a.notna() & b.notna() & (((a - b).abs() <= 5) | (rel < 70))
        d["cf1"] = (a + b) / 2
        d["hour"] = pd.to_datetime(d.time_utc, utc=True).dt.floor("h")
        d["site"] = SENSORS[idx]
        rows.append(d[["site", "hour", "cf1", "humidity_a", "temperature_a", "ab_ok"]])
    if skipped:
        print("skipped non-download files in purpleair\\:", ", ".join(skipped))
    if not rows:
        sys.exit("no PurpleAir download files (pa_<sensor>_<start>_<end>.csv) found")
    return pd.concat(rows, ignore_index=True).drop_duplicates(["site", "hour"])


def main():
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

    pa = load_purpleair()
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
            print(f" {s:12s} filled {int(miss.sum()):5d} h | fit n={int(ok.sum())} R2={r2:.2f} "
                  f"coef [1, KSAV RH, KSAV T] = {np.round(beta, 3).tolist()}")
    pa["valid"] = pa.ab_ok & pa.humidity_a.between(0, 100) & (pa.cf1 <= 300)
    pa["pm25"] = np.where(pa.valid, correct(pa.cf1, pa.humidity_a), np.nan)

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
        print("\nEPA-corrected PurpleAir vs AQS L&A (daily, >=18 valid h):")
        for s, g in dd.groupby("site"):
            print(f" {s:12s} days {len(g):4d} | r {g[['pm25', 'la']].corr().iloc[0, 1]:.3f} | "
                  f"mean diff {(g.pm25 - g.la).mean():+.2f} | ratio {g.pm25.mean() / g.la.mean():.3f}")
        cal = dd[dd.site == CALIB_SITE]
        src = CALIB_SITE
        if len(cal) < 60:
            cal, src = dd[dd.site != BACKGROUND], "pooled HH sensors (site differences absorbed - weaker)"
        X = np.c_[cal.cf1, cal.rh, np.ones(len(cal))]
        beta, *_ = np.linalg.lstsq(X, cal.la.values, rcond=None)
        res = cal.la.values - X @ beta
        print(f" local correction fit on {src}: la = {beta[0]:.3f}*cf1 {beta[1]:+.4f}*RH {beta[2]:+.2f} | "
              f"n={len(cal)} RMSE {np.sqrt(np.mean(res ** 2)):.2f} (EPA: 0.524, -0.0862, +5.75)")
        pa["pm25_local"] = np.where(pa.valid, beta[0] * pa.cf1 + beta[1] * pa.humidity_a + beta[2], np.nan)
        dd["ym"] = dd.date.str[:7]
        drift = dd.assign(diff=dd.pm25 - dd.la).pivot_table(index="ym", columns="site", values="diff", aggfunc="mean")
        print("\nmonthly mean (EPA-corrected PA - L&A), drift check:")
        print(drift.round(2).to_string())

    print("\nQC (hours): received | A/B fail | RH missing->filled | valid")
    for s, g in pa.groupby("site"):
        print(f" {s:12s} {len(g):6d} | {int((~g.ab_ok).sum()):5d} | {int(g.rh_imputed.sum()):5d} | {int(g.valid.sum()):6d}")

    W = pa.pivot_table(index="hour", columns="site", values="pm25")
    W.columns = [f"pm25_{c}" for c in W.columns]
    WL = pa.pivot_table(index="hour", columns="site", values="pm25_local")
    WL.columns = [f"pm25loc_{c}" for c in WL.columns]
    H = W.join(WL).join(met[["drct", "sknt", "ws_ms", "u_ms", "v_ms", "tmpf", "relh", "calm", "solar_elev", "pg_class"]])
    H = H.reindex(pd.date_range(H.index.min(), H.index.max(), freq="h", tz="UTC"))
    H.index.name = "hour_utc"
    loc = H.index.tz_convert(TZ)
    calm = H.calm.astype("boolean").fillna(True).astype(bool)
    for s in SENSORS.values():
        if s == BACKGROUND:
            continue
        b = bearing(SITE[s], PORT["GCT"])
        H[f"fromport_{s}"] = (~calm) & (angdiff(H.drct, b) <= SECTOR_DEG)
        H[f"excess_{s}"] = H[f"pm25_{s}"] - H[f"pm25_{BACKGROUND}"]
    tf = D + "sat_tempo\\pixels.csv.gz"
    if os.path.exists(tf):
        te = pd.read_csv(tf, compression="gzip", usecols=["time_utc", "lat", "lon", "no2_trop", "good"])
        te = te[te.good]
        te["hour"] = pd.to_datetime(te.time_utc, utc=True).dt.floor("h")
        lats, lons = np.sort(te.lat.unique()), np.sort(te.lon.unique())
        for s, (la_, lo_) in SITE.items():
            gl, gn = lats[np.abs(lats - la_).argmin()], lons[np.abs(lons - lo_).argmin()]
            H[f"no2_{s}"] = te[(te.lat == gl) & (te.lon == gn)].groupby("hour").no2_trop.mean()
        print(f"\nTEMPO: {te.hour.min()} .. {te.hour.max()} | {te.hour.nunique()} scan-hours joined")
    H.to_csv(D + "hh_hourly_v2.csv")

    lags = [1, 2, 3, 6, 12, 24, 48, 72, 120, 168]
    print("\nACF of deseasonalised anomalies (hour-of-day x month means removed):")
    print(f" {'site':12s} " + " ".join(f"{k:>5d}" for k in lags) + " | PACF1 PACF2 PACF3 |     n n_eff block(h)")
    anoms, blocks = {}, {}
    for s in SENSORS.values():
        x = H[f"pm25_{s}"]
        an = (x - x.groupby([loc.hour, loc.month]).transform("mean")).values.astype(float)
        anoms[s] = an
        r = acf(an, lags)
        pc = pacf(acf(an, range(0, 11)), 10)
        lagfine = np.arange(1, 241)
        rf = acf(an, lagfine)
        blk = int(lagfine[np.argmax(rf < 0.1)]) if (rf < 0.1).any() else 240
        blocks[s] = blk
        n = int(np.sum(~np.isnan(an)))
        neff = int(n * (1 - pc[1]) / (1 + pc[1]))
        print(f" {s:12s} " + " ".join(f"{v:5.2f}" for v in r) + f" | {pc[1]:5.2f} {pc[2]:5.2f} {pc[3]:5.2f} | "
              f"{n:5d} {neff:5d} {blk:4d}")
    print("\ncross-site correlation of anomalies:")
    print(pd.DataFrame(anoms, index=H.index).corr().round(2).to_string())
    X = H[["ws_ms", "relh", "tmpf", "u_ms", "v_ms", "solar_elev"]].dropna()
    print("\ncovariate VIF:", dict(zip(X.columns, np.round(np.diag(np.linalg.inv(np.corrcoef(X.values.T))), 2))))
    print("\nrobust outliers (|z| > 5 on anomalies, MAD scale) and top event days (local date, flagged hours):")
    for s, an in anoms.items():
        med = np.nanmedian(an)
        z = (an - med) / (np.nanmedian(np.abs(an - med)) * 1.4826)
        flag = np.abs(z) > 5
        H[f"outlier_{s}"] = flag
        days = pd.Series(flag, index=loc.date).groupby(level=0).sum()
        top = days[days > 0].sort_values(ascending=False).head(6)
        print(f" {s:12s} {int(flag.sum()):4d} h ({flag.mean():.2%}) | " + ", ".join(f"{d}({int(k)})" for d, k in top.items()))
    print(" check top days against July 4 / New Year fireworks, wildfire smoke, Saharan dust, sensor faults")

    H["win"] = None
    for k, (a, b) in WIN.items():
        H.loc[(loc >= pd.Timestamp(a, tz=TZ)) & (loc < pd.Timestamp(b, tz=TZ)), "win"] = k
    H["hod"] = loc.hour
    print("\nEXPLORATORY within-hour-of-day contrast [post(port-other) - pre(port-other)], ug/m3, moving-block bootstrap:")
    out = []
    for s in [k for k in SENSORS.values() if k != BACKGROUND]:
        for var in (f"pm25_{s}", f"pm25loc_{s}", f"excess_{s}"):
            d = H[H.win.notna() & H[var].notna() & ~calm][[var, "win", "hod", f"fromport_{s}"]]
            d = d.rename(columns={var: "y", f"fromport_{s}": "fp"})

            def est(x):
                g = x.groupby(["win", "hod", "fp"]).y.mean().unstack("fp")
                if True not in g or False not in g:
                    return np.nan
                c = (g[True] - g[False]).unstack("win").dropna()
                return (c["post"] - c["pre"]).mean() if {"pre", "post"} <= set(c.columns) and len(c) else np.nan

            e = est(d)
            if not np.isfinite(e):
                continue
            blk = max(1, blocks[s])
            idx = np.arange(len(d))
            nb = int(np.ceil(len(d) / blk))
            bs = []
            for _ in range(N_BOOT):
                st = rng.integers(0, max(1, len(d) - blk), nb)
                bs.append(est(d.iloc[np.concatenate([idx[s0:s0 + blk] for s0 in st])[:len(d)]]))
            lo, hi = np.nanpercentile(bs, [2.5, 97.5])
            out.append({"area": s, "series": var.split("_")[0], "estimate": round(e, 2), "ci_lo": round(lo, 2),
                        "ci_hi": round(hi, 2), "block_h": blk, "pre_port_h": int((d.fp & (d.win == "pre")).sum()),
                        "post_port_h": int((d.fp & (d.win == "post")).sum())})
    S = pd.DataFrame(out)
    print(S.to_string(index=False))
    print(" one intervention, correlated sites, sensor gaps, wind-regime shifts -> descriptive only")
    sh = H[H.win.notna()].groupby("win").agg(**{f"port_share_{s}": (f"fromport_{s}", "mean") for s in SITE if s != BACKGROUND},
                                             ws=("ws_ms", "mean"), rh=("relh", "mean"),
                                             stable_EFG=("pg_class", lambda c: (c >= 5).mean()))
    print("\nwindow meteorology (confounders the formal model must absorb):")
    print(sh.round(3).to_string())
    S.to_csv(D + "hh_prepost_v2.csv", index=False)
    pa.to_csv(D + "purpleair\\derived_pa_qc_hourly_v2.csv", index=False)
    print("\nwrote hh_hourly_v2.csv, hh_prepost_v2.csv, purpleair\\derived_pa_qc_hourly_v2.csv")


if __name__ == "__main__":
    main()
