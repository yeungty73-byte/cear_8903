r"""hh_scale_var_decomp.py v0.2 -- 2026-10-21 CEAR v1.0.33 (turn 20). Adds (F10e) base year = first year with >= --minday days, partial years flagged and
excluded from the year-effect design unless --keep-partial; (F10f) --hourly: an hourly file (datetime_gmt, or date_local + time_local) is reduced to daily means
with >= --mincov valid hours, and the hour-in-day share is printed beside the day<week<month<year shares so fig:so2cp's hour->month aggregation has its rule.
v0.1.1 (turn 19): column aliases for both AQS daily layouts; row counts per filter. v0.1 (turn 18): F10a-d, nested shares, scale diagnostics, year-effect BB.
Rules (METHOD_NOTES GO, GQ):
  F10a  nested variance shares on the working scale; an annual mean is admissible as a descriptive location only with s_year printed beside it.
  F10b  cross-year statements are the year effect of  w = year + cos/sin(365.25) + cos/sin(182.6) + dow + holiday, Bayesian bootstrap over two-week blocks (EN).
  F10c  working scale by diagnostics: log if skew > 1, |skew(log)| < |skew| and <= 5 per cent non-positive; else identity; non-positives counted, never silently logged.
  F10d  grades under tab:programme: Pr >= 0.975 or <= 0.025 SUPPORTED_(POS|NEG); else UNRESOLVED.
  F10e  the base year is the first year with >= minday days; years under minday are flagged and left out of the year-effect design (kept in the shares).
  F10f  hourly input is reduced to the day first (coverage >= mincov hours); the hour-in-day share is reported; hourly p99-type statistics stay within-month.
Usage: python hh_scale_var_decomp.py --csv met\aqs_daily\aqs_westside_daily_1999_2026_v1.csv --filter parameter_code=88101 --filter site_number=1002 --filter "sample_duration=24-HR BLK AVG" --tag pm25_1002_west
       python hh_scale_var_decomp.py --csv met\aqs_region\hourly_42401.csv.gz --hourly --filter site_number=1002 --value sample_measurement --tag so2_1002_hourly
       python hh_scale_var_decomp.py --csv met\ais_vh_daily_2023_from_log_v2.csv --date date --value transit --tag ais_transit
       python hh_scale_var_decomp.py --selftest
numpy, pandas, stdlib only. Output: <out>/scale_decomp_<tag>.csv, <out>/year_effect_<tag>.csv, stdout.
"""
import sys, argparse, os
import numpy as np, pandas as pd
HOL = ["12-24", "12-25", "12-26", "01-01", "07-04", "11-23"]
ALIAS = {"site_number": ["site_number", "site"], "parameter_code": ["parameter_code", "param", "parameter"], "sample_duration": ["sample_duration", "duration"],
         "arithmetic_mean": ["arithmetic_mean", "mean", "value", "sample_measurement"], "date_local": ["date_local", "date"], "poc": ["poc"]}
def col(df, name):
    for c in ALIAS.get(name, [name]):
        if c in df.columns: return c
    raise SystemExit(f"column {name!r} (aliases {ALIAS.get(name, [name])}) not in {list(df.columns)[:16]}")
def skew(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3: return np.nan
    m = x.mean(); s = x.std()
    return np.nan if s == 0 else ((x - m) ** 3).mean() / s ** 3
def choose_scale(y):
    y = np.asarray(y, float); n = len(y); nonpos = int((y <= 0).sum())
    d = dict(n=n, nonpos=nonpos, share_nonpos=nonpos / max(n, 1), skew_id=skew(y), skew_log=skew(np.log(y[y > 0])) if (y > 0).any() else np.nan,
             q=np.nanpercentile(y, [1, 5, 25, 50, 75, 95, 99]).round(3).tolist())
    d["scale"] = "log" if (d["share_nonpos"] <= 0.05 and d["skew_id"] > 1 and abs(d["skew_log"]) < abs(d["skew_id"])) else "identity"
    return d
def nested_ss(df, w):
    g = df.copy(); g["w"] = w; gm = g.w.mean(); tot = ((g.w - gm) ** 2).sum()
    def ssb(keys): return ((g.groupby(keys).w.transform("mean") - gm) ** 2).sum()
    s_year = ssb(["year"]); s_month = ssb(["year", "month"]) - s_year
    s_week = max(ssb(["year", "week"]) - ssb(["year", "month"]), 0.0); s_day = tot - ssb(["year", "week"])
    return dict(total=tot, year=s_year / tot, month_in_year=s_month / tot, week_in_month=s_week / tot, day_in_week=s_day / tot)
def design(idx, years):
    doy = idx.dayofyear.values.astype(float); cols = [np.ones(len(idx))]; names = ["intercept"]
    for y in years[1:]: cols.append((idx.year.values == y).astype(float)); names.append(f"year{y}")
    cols += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25)]; names += ["cos", "sin", "cos2", "sin2"]
    cols.append(np.isin(idx.strftime("%m-%d"), HOL).astype(float)); names.append("holiday")
    for d in range(1, 7): cols.append((idx.dayofweek.values == d).astype(float)); names.append(f"dow{d}")
    return np.column_stack(cols), names
def wls(X, y, w):
    sw = np.sqrt(w); b, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None); return b
def year_effect(df, w, full_years, draws=2000, seed=11):
    keep = df.index.year.isin(full_years); idx = pd.DatetimeIndex(df.index[keep]); y = np.asarray(w, float)[keep]; years = sorted(idx.year.unique())
    if len(years) < 2: return None
    X, names = design(idx, years); b0 = wls(X, y, np.ones(len(y)))
    blocks = ((idx - idx[0]).days // 14).values; ub = np.unique(blocks); rng = np.random.default_rng(seed); B = np.empty((draws, X.shape[1]))
    for i in range(draws):
        g = rng.dirichlet(np.ones(len(ub))) * len(ub); B[i] = wls(X, y, g[np.searchsorted(ub, blocks)])
    rows = []
    for j, n in enumerate(names):
        if n.startswith("year"):
            q = np.percentile(B[:, j], [2.5, 50, 97.5]); p = (B[:, j] > 0).mean()
            rows.append(dict(term=n, base=years[0], ols=b0[j], lo=q[0], med=q[1], hi=q[2], pr_pos=p, grade="SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"))
    return pd.DataFrame(rows), years[0]
def run(df, tag, out, draws, minday=300, hour_share=None):
    df = df.sort_index(); df["year"] = df.index.year; df["month"] = df.index.month; df["week"] = df.index.isocalendar().week.values
    diag = choose_scale(df.v.values)
    if diag["scale"] == "log": df = df[df.v > 0]; w = np.log(df.v.values)
    else: w = df.v.values.astype(float)
    ss = nested_ss(df, w); ann = df.groupby("year").v.agg(["mean", "median", "count"]); full = [y for y, c in ann["count"].items() if c >= minday]; partial = [y for y in ann.index if y not in full]
    print(f"[{tag}] n {diag['n']}, non-positive {diag['nonpos']} ({diag['share_nonpos']:.3f}), skew identity {diag['skew_id']:.2f}, skew log {diag['skew_log']:.2f} -> working scale {diag['scale']}; quantiles 1/5/25/50/75/95/99: {diag['q']}")
    if hour_share is not None: print(f"[{tag}] F10f hour-in-day share of the hourly variance (identity scale): {hour_share:.3f}; daily means below used from here")
    print(f"[{tag}] variance shares on {diag['scale']} scale: year {ss['year']:.3f}, month-in-year {ss['month_in_year']:.3f}, week-in-month {ss['week_in_month']:.3f}, day-in-week {ss['day_in_week']:.3f}")
    print(f"[{tag}] F10a verdict: annual means {'ARE' if ss['year'] >= 0.5 else 'are NOT'} the dominant structure (between-year share {ss['year']:.3f})")
    print(f"[{tag}] days per year: {ann['count'].to_dict()}; F10e full years (>= {minday} d): {full}; partial (flagged, out of the year-effect design): {partial}")
    os.makedirs(out, exist_ok=True)
    pd.DataFrame([dict(tag=tag, scale=diag["scale"], hour_in_day=hour_share, **ss, full_years=";".join(map(str, full)), partial_years=";".join(map(str, partial)), **{f"ann_mean_{y}": m for y, m in ann["mean"].items()})]).to_csv(os.path.join(out, f"scale_decomp_{tag}.csv"), index=False)
    ye = year_effect(df, w, full, draws)
    if ye is not None:
        T, base = ye; T.to_csv(os.path.join(out, f"year_effect_{tag}.csv"), index=False)
        print(f"[{tag}] F10b year effects relative to {base} (first full year; daily model, two harmonics, dow, holiday; BB over two-week blocks, {draws} draws):")
        print(T.round(3).to_string(index=False)); print(f"[{tag}] old method beside it: raw annual means {ann['mean'].round(3).to_dict()}")
    return ss, ye, full, partial
def load(a):
    df = pd.read_csv(a.csv, low_memory=False)
    for f in a.filter or []:
        k, v = f.split("=", 1); c = col(df, k); df = df[df[c].astype(str).str.strip().str.lstrip("0") == v.strip().lstrip("0")]; print(f"filter {k}={v} via column {c!r}: {len(df)} rows")
    if a.poc_rule == "min" and "poc" in df and len(df): df = df[df.poc == df.poc.min()]
    v = pd.to_numeric(df[col(df, a.value)], errors="coerce"); hour_share = None
    if a.hourly:
        if "datetime_gmt" in df: ts = pd.to_datetime(df["datetime_gmt"], errors="coerce") - pd.Timedelta(hours=5)  # EST, fixed offset (J2)
        else: ts = pd.to_datetime(df[col(df, "date_local")].astype(str) + " " + df["time_local"].astype(str), errors="coerce")
        h = pd.DataFrame(dict(v=v.values), index=ts).dropna(); h = h[~h.index.duplicated(keep="first")]
        day = h.index.normalize(); gm = h.v.mean(); tot = ((h.v - gm) ** 2).sum(); hour_share = float((tot - ((h.groupby(day).v.transform("mean") - gm) ** 2).sum()) / tot) if tot > 0 else np.nan
        g = h.groupby(day).v.agg(["mean", "count"]); g = g[g["count"] >= a.mincov]; print(f"hourly -> daily: {len(h)} hours, {len(g)} days with >= {a.mincov} hours")
        return pd.DataFrame(dict(v=g["mean"].values), index=pd.DatetimeIndex(g.index)), hour_share
    d = pd.to_datetime(df[col(df, a.date)], errors="coerce"); s = pd.DataFrame(dict(v=v.values), index=d).dropna()
    if not len(s): raise SystemExit("no rows after filters")
    return (s[~s.index.duplicated(keep="first")] if a.dupes == "first" else s.groupby(level=0).mean()), None
def selftest():
    rng = np.random.default_rng(3); idx = pd.date_range("2020-11-01", "2023-12-31", freq="D"); doy = idx.dayofyear.values
    mu = 2.0 + 0.3 * np.cos(2 * np.pi * doy / 365.25) + 0.2 * np.sin(4 * np.pi * doy / 365.25) + np.where(idx.year == 2023, 0.25, 0.0) - 0.1 * (idx.dayofweek >= 5)
    df = pd.DataFrame(dict(v=np.exp(mu + rng.normal(0, 0.45, len(idx)))), index=idx); ss, (T, base), full, partial = run(df, "selftest", "graph_selftest_tmp", draws=600)
    S = T.set_index("term"); assert partial == [2020] and base == 2021, (partial, base)
    assert ss["year"] < 0.5; assert S.loc["year2023", "grade"] == "SUPPORTED_POS" and abs(S.loc["year2023", "med"] - 0.25) < 0.08; assert S.loc["year2022", "grade"] == "UNRESOLVED"
    hidx = pd.date_range("2022-01-01", "2022-12-31 23:00", freq="h"); hv = np.exp(1 + 0.5 * np.sin(2 * np.pi * hidx.hour / 24) + rng.normal(0, 0.3, len(hidx)))
    hdf = pd.DataFrame(dict(site_number=1002, datetime_gmt=(hidx + pd.Timedelta(hours=5)).strftime("%Y-%m-%dT%H:%M"), sample_measurement=hv)); hdf.iloc[::7, 2] = np.nan
    p = os.path.join("graph_selftest_tmp", "hfix.csv"); os.makedirs("graph_selftest_tmp", exist_ok=True); hdf.to_csv(p, index=False)
    a = argparse.Namespace(csv=p, filter=["site_number=1002"], poc_rule="min", value="sample_measurement", hourly=True, mincov=18, date="date_local", dupes="mean")
    s, hs = load(a); assert 360 <= len(s) <= 365 and 0.5 < hs < 1.0, (len(s), hs)
    print(f"selftest passed: partial base year excluded (base {base}), shift recovered, null UNRESOLVED; hourly reduction {len(s)} days, hour-in-day share {hs:.2f}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv"); ap.add_argument("--date", default="date_local"); ap.add_argument("--value", default="arithmetic_mean"); ap.add_argument("--filter", action="append")
    ap.add_argument("--tag", default="series"); ap.add_argument("--out", default="met"); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--poc-rule", dest="poc_rule", default="min"); ap.add_argument("--dupes", default="mean")
    ap.add_argument("--hourly", action="store_true"); ap.add_argument("--mincov", type=int, default=18); ap.add_argument("--minday", type=int, default=300); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest()
    else:
        s, hs = load(a); run(s, a.tag, a.out, a.draws, a.minday, hs)
