r"""hh_metric_screen.py v0.1.1 -- CEAR CS 8903, 2026-10-14 (chat v1.0.23).
The screening battery Sections 5 and 7 ran on PM2.5 (distribution, seasonality, temporal dependence, admissible
aggregation level), applied to the two metrics the TeX uses without having screened them: the hourly SO2 record at
1002 (AQS 42401) and the Drakewell daily counts on the legacy streets. Spatial separability is not testable for SO2
(one site) and is already carried for counts by hh_count_septest.py; this script does not repeat it.

Estimands, one basis each.
  (1) Distribution: n, share at or below MDL (SO2 only), quantiles 0.05/0.5/0.95/0.99, skewness and excess kurtosis of
      the raw values and of log(value) over the values above MDL -- the log-normality check that licensed the log-scale
      contrast C3 for PM2.5.
  (2) Seasonality: variance decomposition of the hourly (SO2) or daily (counts) series into hour-of-day, day-of-week and
      month-of-year components by sequential one-way means, each reported as a share of total variance; the two-way
      hour-by-month interaction share says whether a pooled diurnal profile is admissible across a season.
  (3) Temporal dependence: autocorrelation of the residual after the seasonal means at lags 1, 7, 30 (days) for counts and
      1, 24, 168 (hours) for SO2; the lag at which |acf| first falls below 0.1 is the independence lag the block
      bootstrap must exceed.
  (4) Admissible aggregation: for each level hour -> day -> week -> month -> year, the between-level share of total
      variance and the within-level coefficient of variation. The rule applied to PM2.5 was: aggregate only to the level
      at which the seasonal component is still resolved, i.e. the coarsest level whose period is shorter than the
      dominant seasonal period; the script reports the levels and lets the TeX state the ceiling.
Inputs: SO2 from open_data/aqs/sample_42401_*.json or met/aqs_hourly/h_42401_*.csv.gz (as hh_port_trend.py); counts via
hh_count_septest.load_daily (weekday window rows, hourly columns 'HH:00', '24hr Total', heavy class 8--13).
Outputs: met/hh_metric_screen_so2_v1.csv, met/hh_metric_screen_counts_v1.csv (long: metric, block, key, value).
Usage: python hh_metric_screen.py [--counts PATHGLOB] [--selftest]
"""
import argparse, glob, json, os, sys
import numpy as np, pandas as pd
TZ = "America/New_York"

def moments(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 4: return dict(n=len(x))
    m, s = x.mean(), x.std(ddof=1); z = (x - m) / s if s > 0 else x * 0
    return dict(n=len(x), mean=m, sd=s, q05=np.quantile(x, .05), q50=np.quantile(x, .5), q95=np.quantile(x, .95),
                q99=np.quantile(x, .99), skew=(z ** 3).mean(), exkurt=(z ** 4).mean() - 3)

def var_shares(y, keys):
    """Sequential one-way decompositions: share of var(y) explained by group means of each key, each on the residual
    of the previous one (order matters and is reported), then the two-way hour x month share on the raw series."""
    y = y.copy(); tot = y.var(ddof=0); out = {}; r = y - y.mean()
    for k in keys:
        g = r.groupby(keys[k]).transform("mean"); out[f"share_{k}"] = g.var(ddof=0) / tot if tot > 0 else np.nan; r = r - g
    out["share_residual"] = r.var(ddof=0) / tot if tot > 0 else np.nan
    return out, r

def acf(r, lags):
    r = np.asarray(r, float); r = r - np.nanmean(r); d = np.nansum(r * r); out = {}
    for L in lags:
        a, b = r[L:], r[:-L]; ok = np.isfinite(a) & np.isfinite(b)
        out[f"acf_{L}"] = np.sum(a[ok] * b[ok]) / d if d > 0 else np.nan
    return out

def independence_lag(r, maxlag):
    r = np.asarray(r, float); r = r - np.nanmean(r); d = np.nansum(r * r)
    for L in range(1, maxlag + 1):
        a, b = r[L:], r[:-L]; ok = np.isfinite(a) & np.isfinite(b)
        if d > 0 and abs(np.sum(a[ok] * b[ok]) / d) < 0.1: return L
    return np.nan

def aggregation_ladder(s, levels):
    """s: Series indexed by timestamp. For each level, between-level variance share and median within-level CV."""
    tot = s.var(ddof=0); rows = []
    ix = s.index.tz_localize(None) if getattr(s.index, "tz", None) is not None else s.index
    for name, rule in levels:
        g = s.groupby(ix.to_period(rule) if rule != "Y" else ix.year)
        m = g.transform("mean"); n = g.size()
        cv = (g.std(ddof=0) / g.mean()).replace([np.inf, -np.inf], np.nan)
        rows.append(dict(level=name, n_groups=int(n.shape[0]), median_n_per_group=float(n.median()),
                         between_share=float(m.var(ddof=0) / tot) if tot > 0 else np.nan, median_within_cv=float(cv.median())))
    return pd.DataFrame(rows)

def screen_series(s, metric, mdl=None, hourly=True):
    """s: Series with tz-aware or naive DatetimeIndex, regular cadence (hourly or daily)."""
    s = s.dropna().sort_index(); rows = []
    def put(block, d):
        for k, v in d.items(): rows.append(dict(metric=metric, block=block, key=k, value=v))
    put("distribution_raw", moments(s.values))
    if mdl is not None:
        put("distribution_raw", {"share_le_mdl": float((s <= mdl).mean()), "mdl": mdl})
        above = s[s > mdl]; put("distribution_log_above_mdl", moments(np.log(above.values)))
    else:
        put("distribution_log", moments(np.log(s[s > 0].values)))
    idx = s.index
    keys = {"month": idx.month, "dow": idx.dayofweek}
    if hourly: keys = {"hour": idx.hour, **keys}
    shares, r = var_shares(s, keys); put("seasonality_sequential", shares)
    if hourly:
        hm = s.groupby([idx.month, idx.hour]).transform("mean"); h = s.groupby(idx.hour).transform("mean"); mo = s.groupby(idx.month).transform("mean")
        inter = hm - h - mo + s.mean(); put("seasonality_sequential", {"share_hour_x_month_interaction": float(inter.var(ddof=0) / s.var(ddof=0))})
    lags = (1, 24, 168) if hourly else (1, 7, 30)
    put("dependence_residual", acf(r.values, lags)); put("dependence_residual", {"independence_lag": independence_lag(r.values, 24 * 14 if hourly else 60)})
    levels = ([("hour", "h")] if hourly else []) + [("day", "D"), ("week", "W"), ("month", "M"), ("year", "Y")]
    L = aggregation_ladder(s, levels)
    for _, row in L.iterrows():
        for k in ("n_groups", "median_n_per_group", "between_share", "median_within_cv"): rows.append(dict(metric=metric, block=f"aggregation_{row.level}", key=k, value=row[k]))
    return pd.DataFrame(rows)

def load_so2():
    fs = sorted(glob.glob("open_data/aqs/sample_42401_*.json"))
    if fs:
        d = pd.concat([pd.DataFrame(json.load(open(f))["Data"]) for f in fs], ignore_index=True); d = d[d.site_number == "1002"]
        t = pd.to_datetime(d.date_gmt + " " + d.time_gmt, utc=True); v = pd.to_numeric(d.sample_measurement, errors="coerce")
        mdl = float(pd.to_numeric(d.detection_limit, errors="coerce").median())
    else:
        gz = sorted(glob.glob("met/aqs_hourly/h_42401_*.csv.gz"))
        if not gz: return None, None
        d = pd.concat([pd.read_csv(f, dtype={"site": str}) for f in gz]); d = d[d.site == "1002"]
        t = pd.to_datetime(d.datetime_gmt, format="%Y-%m-%dT%H", utc=True); v = pd.to_numeric(d.value, errors="coerce"); mdl = 2.0
    s = pd.Series(v.values, index=t.dt.tz_convert(TZ)).sort_index(); s = s[~s.index.duplicated()]
    return s, mdl

def load_counts(src):
    from hh_count_septest import load_daily
    D, _ = load_daily(src); D = D[D.class_ok & D.hour_ok].copy(); out = {}
    for (st, dr), g in D.groupby(["station", "direction"]):
        out[f"{st}:{dr}:heavy"] = pd.Series(g.heavy.values, index=pd.to_datetime(g.date)).sort_index()
        out[f"{st}:{dr}:total"] = pd.Series(g["24hr Total"].values, index=pd.to_datetime(g.date)).sort_index()
    return out

def main(a):
    os.makedirs("met", exist_ok=True); pd.set_option("display.width", 220)
    s, mdl = load_so2()
    if s is not None:
        R = screen_series(s, "SO2_1002_hourly_ppb", mdl=mdl, hourly=True); R.to_csv("met/hh_metric_screen_so2_v1.csv", index=False)
        print("== SO2 1002:", f"{len(s)} hours {s.index.min()} .. {s.index.max()}, MDL {mdl}"); print(R.to_string(index=False))
    else: print("SO2: no input found under open_data/aqs or met/aqs_hourly")
    C = load_counts(a.counts); parts = []
    for k, ser in C.items(): parts.append(screen_series(ser, k, hourly=False))
    if parts:
        R = pd.concat(parts, ignore_index=True); R.to_csv("met/hh_metric_screen_counts_v1.csv", index=False)
        print("== COUNTS (weekday window rows via hh_count_septest.load_daily):")
        print(R[R.block.isin(["seasonality_sequential", "dependence_residual"]) | R.block.str.startswith("aggregation")].to_string(index=False))

def selftest():
    rng = np.random.default_rng(11); t = pd.date_range("2024-01-01", "2026-09-30 23:00", freq="h", tz=TZ)
    hour, month = t.hour.values, t.month.values
    diurnal = 1.0 + 0.8 * np.sin(2 * np.pi * (hour - 14) / 24); season = 1.0 + 0.5 * np.cos(2 * np.pi * (month - 1) / 12)
    ar = np.zeros(len(t)); e = rng.normal(0, 1, len(t))
    for i in range(1, len(t)): ar[i] = 0.7 * ar[i - 1] + e[i]
    x = np.exp(0.3 * diurnal * season + 0.25 * ar) * 1.5; x = np.where(x < 2.0, 2.0, x)  # MDL floor at 2 ppb
    R = screen_series(pd.Series(x, index=t), "fixture", mdl=2.0, hourly=True)
    g = lambda b, k: R[(R.block == b) & (R.key == k)].value.iloc[0]
    assert g("seasonality_sequential", "share_hour") > 0.05 and g("seasonality_sequential", "share_month") > 0.02, R
    assert g("dependence_residual", "acf_1") > 0.4 and g("dependence_residual", "acf_168") < 0.3
    lad = {b.replace("aggregation_", ""): None for b in R.block.unique() if b.startswith("aggregation")}
    assert list(lad) == ["hour", "day", "week", "month", "year"]
    assert g("aggregation_year", "between_share") < g("aggregation_month", "between_share") < g("aggregation_day", "between_share")
    # the planted structure is diurnal x seasonal, so the interaction share must be positive and the yearly level loses it
    assert g("seasonality_sequential", "share_hour_x_month_interaction") > 0.001
    d = pd.Series(rng.poisson(200 + 40 * np.cos(2 * np.pi * np.arange(600) / 365.25)), index=pd.bdate_range("2024-01-01", periods=600))
    Rd = screen_series(d, "counts_fixture", hourly=False); assert (Rd.block == "aggregation_day").any() and not (Rd.block == "aggregation_hour").any()
    print("selftest ok: hour %.3f month %.3f interaction %.4f acf1 %.2f indep_lag %s; ladder day>month>year holds" % (
        g("seasonality_sequential", "share_hour"), g("seasonality_sequential", "share_month"), g("seasonality_sequential", "share_hour_x_month_interaction"),
        g("dependence_residual", "acf_1"), g("dependence_residual", "independence_lag")))

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--counts", default=None); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    if a.selftest: selftest()
    else:
        if a.counts is None:
            from hh_count_septest import DEFAULT; a.counts = DEFAULT
        main(a)
