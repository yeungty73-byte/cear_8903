"""hh_port_trend.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14). The port-source trend panel.
Question. hh_model_ym.py (met/hh_placebo_grid_v1.csv) found the T640's port-sector decrement ranks first among fictitious opening dates but
sits on a grid that is negative throughout 2024-2026: a decline, not a step. Is that decline a continuation of a longer one, and does any
residual step remain at the opening once a trend is allowed? Free data in hand answer it: the daily regulatory record at L&A (T640 24-h
block averages 2017-11..2026), Mercer (FRM 2008..2019) and Market Street (FRM 2008..2012) under met/aqs_daily/, KSAV hourly wind 2008-2026,
and the hourly SO2 record at 1002 (2024-2026) under open_data/aqs/sample_42401_*.json or met/aqs_hourly/h_42401_*.csv.gz.
Estimands, one basis each.
  (1) Monthly port-sector excess E_m(site) = mean daily PM2.5 on days whose KSAV port-sector share (bearing site -> terminal, +-30 deg,
      non-calm hours) is >= 0.25, minus the mean on the other days of the same month; months with fewer than 3 days on either side are
      left empty. A fixed threshold keeps the series comparable across years (the within-summer tercile of hh_frm_control v0.2 does not).
  (2) Trend-and-step model on the daily record at L&A, 2017-11..2026: PM_d = a + b t_d + c post_d + sum_k g_k share_d + h share_d t_d
      + s share_d post_d + month-of-year effects + e_d, where share_d is the daily port share. The coefficient of interest is s (the change
      in the port-share slope at the opening, net of a linear trend h in that slope) and h (the trend). HC1 standard errors; also a
      block bootstrap by calendar month (2,000 draws, seed 8905).
  (3) SO2 at 1002 by month: share of hours >= MDL (2 ppb), mean of hours >= MDL, port-hour share >= MDL -- the port-side marker on the same axis.
Outputs: met/port_sector_trend_monthly_v1.csv (site, month, n_port_days, n_other_days, excess, excess_12m), met/port_trend_step_v1.csv (model 2),
         met/so2_monthly_v1.csv.
Usage:   python hh_port_trend.py   |   python hh_port_trend.py selftest
Label conventions: AQS daily date_local is the local calendar day; KSAV hourly is converted to local time and floored to the day; SO2 datetime_gmt
is the start of the hour (AQS).
"""
import glob, json, os, sys, numpy as np, pandas as pd
TZ = "America/New_York"; OPEN = pd.Timestamp("2026-07-15"); HALF = 30.0; P = (32.1300, -81.1450); SHARE_CUT = 0.25
SITE = {"0017": ("Market_St", (32.092957, -81.143990)), "0091": ("Mercer", (32.110679, -81.161823)), "1002": ("L&A", (32.090779, -81.130222))}
rng = np.random.default_rng(8905)
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def angdiff(a, b): return np.abs((a - b + 180) % 360 - 180)
def daily_series(d):
    d = d.copy(); d["date"] = pd.to_datetime(d.date_local); d["site"] = d.site.astype(str).str.zfill(4); d["poc"] = d.poc.astype(int); out = {}
    for s in ("0017", "0091"): out[s] = d[(d.site == s) & (d.duration == "24 HOUR") & (d.poc == 1)].groupby("date")["mean"].mean()
    out["1002"] = d[(d.site == "1002") & (d.duration == "24-HR BLK AVG") & (d.poc == 3)].groupby("date")["mean"].mean()
    return out
def port_share(k):
    k = k.dropna(subset=["drct", "ws_ms"]).copy(); t = pd.to_datetime(k.hour, utc=True).dt.tz_convert(TZ); k["date"] = t.dt.tz_localize(None).dt.normalize()
    nc = k.ws_ms >= 0.5; out = pd.DataFrame({"n_h": k.groupby("date").size()})
    for s, (nm, ll) in SITE.items():
        inport = nc & (angdiff(k.drct, bearing(ll, P)) <= HALF); out[f"share_{s}"] = inport.groupby(k.date).sum() / nc.groupby(k.date).sum().replace(0, np.nan)
    return out
def monthly_excess(series, ps):
    rows = []
    for s, (nm, _) in SITE.items():
        y = series[s].rename("pm").to_frame().join(ps[[f"share_{s}"]], how="inner").dropna(); y["m"] = y.index.to_period("M"); y["port"] = y[f"share_{s}"] >= SHARE_CUT
        for m, g in y.groupby("m"):
            a, b = g.pm[g.port], g.pm[~g.port]
            rows.append(dict(site=nm, month=str(m), n_days=len(g), n_port_days=len(a), n_other_days=len(b), mean_port=a.mean() if len(a) else np.nan, mean_other=b.mean() if len(b) else np.nan,
                             excess=(a.mean() - b.mean()) if (len(a) >= 3 and len(b) >= 3) else np.nan, mean_share=g[f"share_{s}"].mean()))
    E = pd.DataFrame(rows)
    E["excess_12m"] = E.groupby("site").excess.transform(lambda x: x.rolling(12, center=True, min_periods=6).mean())
    return E
def ols_hc1(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b; XtXi = np.linalg.pinv(X.T @ X)
    V = XtXi @ (X.T * e ** 2) @ X @ XtXi * len(y) / max(len(y) - X.shape[1], 1); return b, np.sqrt(np.diag(V)), e
def trend_step(series, ps, s="1002", start="2017-11-01"):
    y = series[s].rename("pm").to_frame().join(ps[[f"share_{s}"]], how="inner").dropna(); y = y[y.index >= start]
    t = (y.index - pd.Timestamp(start)).days / 365.25; post = (y.index >= OPEN).astype(float); sh = y[f"share_{s}"].values
    moy = pd.get_dummies(y.index.month, drop_first=True, dtype=float).values
    X = np.column_stack([np.ones(len(y)), t, post, sh, sh * t, sh * post, moy]); names = ["const", "t_yr", "post", "share", "share_x_t", "share_x_post"]
    b, se, e = ols_hc1(X, y.pm.values)
    months = y.index.to_period("M").values; um = np.unique(months); idx = {m: np.where(months == m)[0] for m in um}; draws = []
    for _ in range(2000):
        pick = rng.choice(um, len(um)); ix = np.concatenate([idx[m] for m in pick]); bb, *_ = np.linalg.lstsq(X[ix], y.pm.values[ix], rcond=None); draws.append(bb[:6])
    D = np.array(draws)
    rows = [dict(site=SITE[s][0], term=n, est=b[i], se_hc1=se[i], boot_lo=np.percentile(D[:, i], 2.5), boot_hi=np.percentile(D[:, i], 97.5), n_days=len(y), first=str(y.index.min().date()), last=str(y.index.max().date()),
                 basis=f"daily 24-h PM on KSAV daily port share; linear trend in the share slope + step at {OPEN.date()}; month-of-year effects; HC1 + 2000 month-block bootstrap seed 8905") for i, n in enumerate(names)]
    # the same model without the step, and the step without the trend, for the reader
    X2 = np.column_stack([np.ones(len(y)), t, post, sh, sh * post, moy]); b2, se2, _ = ols_hc1(X2, y.pm.values)
    rows.append(dict(site=SITE[s][0], term="share_x_post_WITHOUT_share_trend", est=b2[4], se_hc1=se2[4], boot_lo=np.nan, boot_hi=np.nan, n_days=len(y), first=str(y.index.min().date()), last=str(y.index.max().date()), basis="same model, share x t removed"))
    return pd.DataFrame(rows)
def so2_monthly():
    fs = sorted(glob.glob("open_data/aqs/sample_42401_*.json"))
    if fs:
        d = pd.concat([pd.DataFrame(json.load(open(f))["Data"]) for f in fs], ignore_index=True); d = d[d.site_number == "1002"]
        t = pd.to_datetime(d.date_gmt + " " + d.time_gmt, utc=True); v = pd.to_numeric(d.sample_measurement, errors="coerce"); mdl = pd.to_numeric(d.detection_limit, errors="coerce").median()
    else:
        gz = sorted(glob.glob("met/aqs_hourly/h_42401_*.csv.gz"))
        if not gz: return pd.DataFrame()
        d = pd.concat([pd.read_csv(f, dtype={"site": str}) for f in gz]); d = d[d.site == "1002"]; t = pd.to_datetime(d.datetime_gmt, format="%Y-%m-%dT%H", utc=True); v = pd.to_numeric(d.value, errors="coerce"); mdl = 2.0
    s = pd.DataFrame({"v": v.values}, index=t).dropna(); s["m"] = s.index.tz_convert(TZ).to_period("M")
    out = s.groupby("m").agg(n_h=("v", "size"), share_ge_mdl=("v", lambda x: (x >= mdl).mean()), mean_ge_mdl=("v", lambda x: x[x >= mdl].mean() if (x >= mdl).any() else np.nan), p99=("v", lambda x: x.quantile(.99))).reset_index()
    out["month"] = out.m.astype(str); out["mdl_ppb"] = mdl; return out.drop(columns="m")
def main():
    from hh_store import read_gz_glob
    d = read_gz_glob("met/aqs_daily/d_*_88101.csv.gz", dtype={"site": str, "param": str}); k = pd.read_csv("met/ksav_hourly.csv", usecols=["hour", "drct", "ws_ms"])
    series = daily_series(d); ps = port_share(k)
    E = monthly_excess(series, ps); E.round(4).to_csv("met/port_sector_trend_monthly_v1.csv", index=False)
    T = trend_step(series, ps); T.round(4).to_csv("met/port_trend_step_v1.csv", index=False)
    S = so2_monthly(); S.round(4).to_csv("met/so2_monthly_v1.csv", index=False)
    pd.set_option("display.width", 250)
    print("== MONTHLY PORT-SECTOR EXCESS, 12-month centred mean, by year (L&A T640):"); la = E[E.site == "L&A"].copy(); la["year"] = la.month.str[:4]
    print(la.groupby("year").agg(months=("excess", "count"), excess_mean=("excess", "mean"), excess_12m_mean=("excess_12m", "mean"), port_days=("n_port_days", "sum")).round(2).to_string())
    print("\n== last 30 months at L&A:"); print(la[["month", "n_port_days", "n_other_days", "excess", "excess_12m"]].tail(30).round(2).to_string(index=False))
    print("\n== TREND AND STEP (L&A daily, 2017-11..):"); print(T.drop(columns="basis").round(3).to_string(index=False))
    if len(S): print("\n== SO2 at 1002 by month (share of hours >= MDL):"); print(S[["month", "n_h", "share_ge_mdl", "mean_ge_mdl", "p99"]].round(3).to_string(index=False))
def selftest():
    r = np.random.default_rng(7); hrs = pd.date_range("2017-11-01", "2026-09-30 23:00", freq="h", tz="UTC")
    k = pd.DataFrame(dict(hour=hrs, drct=r.uniform(0, 360, len(hrs)), ws_ms=r.gamma(2, 1.5, len(hrs)))); ps = port_share(k)
    days = ps.index; t = (days - pd.Timestamp("2017-11-01")).days / 365.25; post = (days >= OPEN).astype(float)
    sh = ps["share_1002"].fillna(0).values; pm = 8 + 2 * np.sin(2 * np.pi * days.dayofyear / 365) + sh * (3.0 - 0.3 * t - 1.5 * post) + r.normal(0, 1.5, len(days))
    d = pd.DataFrame(dict(site="1002", poc=3, param="88101", duration="24-HR BLK AVG", date_local=days.strftime("%Y-%m-%d"), mean=pm))
    d = pd.concat([d, pd.DataFrame(dict(site="0091", poc=1, param="88101", duration="24 HOUR", date_local=days[:800:3].strftime("%Y-%m-%d"), mean=pm[:800:3]))])
    series = daily_series(d); E = monthly_excess(series, ps); T = trend_step(series, ps)
    h = T[T.term == "share_x_t"].est.iloc[0]; s = T[T.term == "share_x_post"].est.iloc[0]; s_se = T[T.term == "share_x_post"].se_hc1.iloc[0]
    assert abs(h + 0.3) < 0.15 and abs(s + 1.5) < 2.5 * s_se, (h, s, s_se)
    assert E[E.site == "L&A"].excess.notna().sum() > 60; print("selftest ok: trend in share slope %.2f (true -0.30), step %.2f +- %.2f (true -1.50), months with excess %d" % (h, s, s_se, E[E.site == "L&A"].excess.notna().sum()))
if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
