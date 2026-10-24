r"""hh_scale_var_decomp.py v0.3.1 (F10h NO_VARIATION for zero-variance series and zero-width intervals; W2b rate columns) -- v0.3 -- 2026-10-22 CEAR v1.0.34 (turn 1). Adds --grain week (F10g): a weekly count file (iso_week, weekdays_n, heavy, total, window)
is reduced to one row per (station, week): overlapping window rows are collapsed by keeping the row with the most weekdays (W1); the value is the per-weekday rate
heavy/weekdays_n (W2); weeks with fewer than --minwk weekdays are dropped (W2); shares are year < month-in-year < week-in-month (no day level) (W3); the year
effect is the week-grain model w = year + cos/sin(52.18) + cos/sin(26.09) + holiday-week, BB over four-week blocks, base = first year with >= --minweeks weeks (W4).
v0.2 (turn 20): F10e base year, F10f --hourly. v0.1.1: aliases. v0.1: F10a-d. Earlier rules unchanged; daily and hourly paths are byte-identical to v0.2.
Usage: python hh_scale_var_decomp.py --csv met\drakewell_weekly_v1.csv --grain week --filter station=290189 --tag heavy_290189_week
       python hh_scale_var_decomp.py --selftest
numpy, pandas, stdlib only. Output: <out>/scale_decomp_<tag>.csv, <out>/year_effect_<tag>.csv, stdout.
"""
import sys, argparse, os
import numpy as np, pandas as pd
HOL = ["12-24", "12-25", "12-26", "01-01", "07-04", "11-23"]
RATE_COLS = ("heavy_share",)   # W2b
HOLWK = [("12-22", "01-02"), ("07-01", "07-07"), ("11-20", "11-30")]   # W4 holiday weeks: a week whose Monday falls in these spans
ALIAS = {"site_number": ["site_number", "site"], "parameter_code": ["parameter_code", "param", "parameter"], "sample_duration": ["sample_duration", "duration"],
         "arithmetic_mean": ["arithmetic_mean", "mean", "value", "sample_measurement"], "date_local": ["date_local", "date"], "poc": ["poc"], "station": ["station"]}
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
def nested_ss(df, w, grain="day"):
    g = df.copy(); g["w"] = w; gm = g.w.mean(); tot = ((g.w - gm) ** 2).sum()
    def ssb(keys): return ((g.groupby(keys).w.transform("mean") - gm) ** 2).sum()
    s_year = ssb(["year"]); s_month = ssb(["year", "month"]) - s_year
    if grain == "week":
        s_week = tot - ssb(["year", "month"]); return dict(total=tot, year=s_year / tot, month_in_year=s_month / tot, week_in_month=s_week / tot, day_in_week=np.nan)
    s_week = max(ssb(["year", "week"]) - ssb(["year", "month"]), 0.0); s_day = tot - ssb(["year", "week"])
    return dict(total=tot, year=s_year / tot, month_in_year=s_month / tot, week_in_month=s_week / tot, day_in_week=s_day / tot)
def design(idx, years):
    doy = idx.dayofyear.values.astype(float); cols = [np.ones(len(idx))]; names = ["intercept"]
    for y in years[1:]: cols.append((idx.year.values == y).astype(float)); names.append(f"year{y}")
    cols += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25)]; names += ["cos", "sin", "cos2", "sin2"]
    cols.append(np.isin(idx.strftime("%m-%d"), HOL).astype(float)); names.append("holiday")
    for d in range(1, 7): cols.append((idx.dayofweek.values == d).astype(float)); names.append(f"dow{d}")
    return np.column_stack(cols), names
def design_week(idx, years):
    doy = idx.dayofyear.values.astype(float); cols = [np.ones(len(idx))]; names = ["intercept"]
    for y in years[1:]: cols.append((idx.year.values == y).astype(float)); names.append(f"year{y}")
    cols += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25)]; names += ["cos", "sin", "cos2", "sin2"]
    md = idx.strftime("%m-%d"); hw = np.zeros(len(idx))
    for a, b in HOLWK: hw += ((md >= a) | (md <= b)).astype(float) if a > b else ((md >= a) & (md <= b)).astype(float)
    cols.append((hw > 0).astype(float)); names.append("holiday_week")
    return np.column_stack(cols), names
def wls(X, y, w):
    sw = np.sqrt(w); b, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None); return b
def year_effect(df, w, full_years, draws=2000, seed=11, grain="day"):
    keep = df.index.year.isin(full_years); idx = pd.DatetimeIndex(df.index[keep]); y = np.asarray(w, float)[keep]; years = sorted(idx.year.unique())
    if len(years) < 2: return None
    X, names = (design_week if grain == "week" else design)(idx, years); b0 = wls(X, y, np.ones(len(y)))
    blen = 28 if grain == "week" else 14
    blocks = ((idx - idx[0]).days // blen).values; ub = np.unique(blocks); rng = np.random.default_rng(seed); B = np.empty((draws, X.shape[1]))
    for i in range(draws):
        g = rng.dirichlet(np.ones(len(ub))) * len(ub); B[i] = wls(X, y, g[np.searchsorted(ub, blocks)])
    rows = []
    for j, n in enumerate(names):
        if n.startswith("year"):
            q = np.percentile(B[:, j], [2.5, 50, 97.5]); p = (B[:, j] > 0).mean()
            rows.append(dict(term=n, base=years[0], ols=b0[j], lo=q[0], med=q[1], hi=q[2], pr_pos=p, grade="NO_VARIATION" if q[2] - q[0] <= 1e-12 else "SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"))  # F10h
    return pd.DataFrame(rows), years[0]
def run(df, tag, out, draws, minday=300, hour_share=None, grain="day", minweeks=40):
    df = df.sort_index(); df["year"] = df.index.year; df["month"] = df.index.month; df["week"] = df.index.isocalendar().week.values
    diag = choose_scale(df.v.values)
    if diag["scale"] == "log": df = df[df.v > 0]; w = np.log(df.v.values)
    else: w = df.v.values.astype(float)
    if len(df) < 3 or float(np.var(np.asarray(w, float))) <= 1e-12:
        print(f"[{tag}] F10h NO_VARIATION: {len(df)} rows, working-scale variance {float(np.var(np.asarray(w, float))) if len(df) else 0:.3g}; no shares, no year effect"); os.makedirs(out, exist_ok=True)
        pd.DataFrame([dict(tag=tag, grain=grain, scale=diag["scale"], verdict="NO_VARIATION", n=len(df))]).to_csv(os.path.join(out, f"scale_decomp_{tag}.csv"), index=False); return None, None, [], []
    ss = nested_ss(df, w, grain); ann = df.groupby("year").v.agg(["mean", "median", "count"]); thr = minweeks if grain == "week" else minday
    full = [y for y, c in ann["count"].items() if c >= thr]; partial = [y for y in ann.index if y not in full]; unit = "weeks" if grain == "week" else "days"
    print(f"[{tag}] n {diag['n']}, non-positive {diag['nonpos']} ({diag['share_nonpos']:.3f}), skew identity {diag['skew_id']:.2f}, skew log {diag['skew_log']:.2f} -> working scale {diag['scale']}; quantiles 1/5/25/50/75/95/99: {diag['q']}")
    if hour_share is not None: print(f"[{tag}] F10f hour-in-day share of the hourly variance (identity scale): {hour_share:.3f}; daily means below used from here")
    if grain == "week": print(f"[{tag}] F10g variance shares on {diag['scale']} scale (week grain): year {ss['year']:.3f}, month-in-year {ss['month_in_year']:.3f}, week-in-month {ss['week_in_month']:.3f}")
    else: print(f"[{tag}] variance shares on {diag['scale']} scale: year {ss['year']:.3f}, month-in-year {ss['month_in_year']:.3f}, week-in-month {ss['week_in_month']:.3f}, day-in-week {ss['day_in_week']:.3f}")
    print(f"[{tag}] F10a verdict: annual means {'ARE' if ss['year'] >= 0.5 else 'are NOT'} the dominant structure (between-year share {ss['year']:.3f})")
    print(f"[{tag}] {unit} per year: {ann['count'].to_dict()}; F10e full years (>= {thr} {unit}): {full}; partial (flagged, out of the year-effect design): {partial}")
    os.makedirs(out, exist_ok=True)
    pd.DataFrame([dict(tag=tag, grain=grain, scale=diag["scale"], hour_in_day=hour_share, **ss, full_years=";".join(map(str, full)), partial_years=";".join(map(str, partial)), **{f"ann_mean_{y}": m for y, m in ann["mean"].items()})]).to_csv(os.path.join(out, f"scale_decomp_{tag}.csv"), index=False)
    ye = year_effect(df, w, full, draws, grain=grain)
    if ye is not None:
        T, base = ye; T.to_csv(os.path.join(out, f"year_effect_{tag}.csv"), index=False)
        print(f"[{tag}] F10b year effects relative to {base} (first full year; {'week-grain model, two harmonics, holiday week; BB over four-week blocks' if grain == 'week' else 'daily model, two harmonics, dow, holiday; BB over two-week blocks'}, {draws} draws):")
        print(T.round(3).to_string(index=False)); print(f"[{tag}] old method beside it: raw annual means {ann['mean'].round(3).to_dict()}")
    else: print(f"[{tag}] F10b year effect not identified: fewer than two full years")
    return ss, ye, full, partial
def load_week(a, df):
    need = ["iso_week", "weekdays_n", "heavy"]
    for c in need:
        if c not in df.columns: raise SystemExit(f"--grain week needs columns {need}; got {list(df.columns)}")
    df = df.copy(); df["iso_week"] = pd.to_datetime(df["iso_week"], errors="coerce"); df = df.dropna(subset=["iso_week"])
    keys = ["iso_week"] + (["station"] if "station" in df.columns else [])
    n0 = len(df); df = df.sort_values(keys + ["weekdays_n"], ascending=[True] * len(keys) + [False]).drop_duplicates(keys, keep="first")
    print(f"W1 window overlap: {n0} rows -> {len(df)} distinct (station, week) rows, the row with most weekdays kept")
    n1 = len(df); df = df[df["weekdays_n"] >= a.minwk]; print(f"W2 completeness: {n1 - len(df)} weeks with < {a.minwk} weekdays dropped; {len(df)} weeks kept")
    colv = a.value if a.value in df.columns else "heavy"; v = pd.to_numeric(df[colv], errors="coerce")
    if colv not in RATE_COLS: v = v / df["weekdays_n"].astype(float)   # W2b: a rate column is not divided by weekdays
    return pd.DataFrame(dict(v=v.values), index=pd.DatetimeIndex(df["iso_week"])).dropna()
def load(a):
    df = pd.read_csv(a.csv, low_memory=False)
    for f in a.filter or []:
        k, v = f.split("=", 1); c = col(df, k); df = df[df[c].astype(str).str.strip().str.lstrip("0") == v.strip().lstrip("0")]; print(f"filter {k}={v} via column {c!r}: {len(df)} rows")
    if a.grain == "week": return load_week(a, df), None
    if a.poc_rule == "min" and "poc" in df and len(df): df = df[df.poc == df.poc.min()]
    v = pd.to_numeric(df[col(df, a.value)], errors="coerce"); hour_share = None
    if a.hourly:
        if "datetime_gmt" in df: ts = pd.to_datetime(df["datetime_gmt"], errors="coerce") - pd.Timedelta(hours=5)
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
    # F10g fixture: weekly counts, three years, 2026 shifted +12 per cent, overlapping window rows and short weeks injected
    wk = pd.date_range("2024-01-01", "2026-12-28", freq="W-MON"); d2 = wk.dayofyear.values
    rate = 9000 * np.exp(0.05 * np.cos(2 * np.pi * d2 / 365.25) + np.where(wk.year == 2026, np.log(1.12), 0.0) + rng.normal(0, 0.04, len(wk)))
    W = pd.DataFrame(dict(station=1, iso_week=wk.strftime("%Y-%m-%d"), window="none", weekdays_n=5, heavy=(rate * 5).round(), total=rate * 25))
    dup = W.iloc[10:20].copy(); dup["window"] = "ctrl"; dup["weekdays_n"] = 3; dup["heavy"] = (dup["heavy"] / 5 * 3).round()
    short = W.iloc[[30, 60]].copy(); short["weekdays_n"] = 1; short["heavy"] = (short["heavy"] / 5).round(); W.loc[[30, 60], "weekdays_n"] = 1; W.loc[[30, 60], "heavy"] = short["heavy"].values
    W = pd.concat([W, dup]); p = os.path.join("graph_selftest_tmp", "wfix.csv"); os.makedirs("graph_selftest_tmp", exist_ok=True); W.to_csv(p, index=False)
    a = argparse.Namespace(csv=p, filter=["station=1"], poc_rule="min", value="heavy", hourly=False, mincov=18, date="date_local", dupes="mean", grain="week", minwk=4)
    s, _ = load(a); assert len(s) == len(wk) - 2, len(s)
    ss2, (T2, base2), full2, partial2 = run(s, "selftest_week", "graph_selftest_tmp", draws=600, grain="week", minweeks=40)
    S2 = T2.set_index("term"); exp_shift = 0.12 * s[s.index.year == 2024].v.mean()   # F10c chose identity (skew 0.29), so the injected 12 per cent reads as a rate shift
    assert base2 == 2024 and S2.loc["year2026", "grade"] == "SUPPORTED_POS" and abs(S2.loc["year2026", "med"] - exp_shift) < 0.1 * exp_shift and S2.loc["year2025", "grade"] == "UNRESOLVED", (S2, exp_shift)
    assert np.isnan(ss2["day_in_week"]) and abs(ss2["year"] + ss2["month_in_year"] + ss2["week_in_month"] - 1) < 1e-9
    print(f"selftest passed: daily path unchanged (base {base}); week path W1 collapsed 10 overlap rows, W2 dropped 2 short weeks, 2026 shift {S2.loc['year2026','med']:.1f} per weekday recovered against the injected {exp_shift:.1f}, 2025 null UNRESOLVED")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv"); ap.add_argument("--date", default="date_local"); ap.add_argument("--value", default="arithmetic_mean"); ap.add_argument("--filter", action="append")
    ap.add_argument("--tag", default="series"); ap.add_argument("--out", default="met"); ap.add_argument("--draws", type=int, default=2000); ap.add_argument("--poc-rule", dest="poc_rule", default="min"); ap.add_argument("--dupes", default="mean")
    ap.add_argument("--hourly", action="store_true"); ap.add_argument("--mincov", type=int, default=18); ap.add_argument("--minday", type=int, default=300); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--grain", default="day", choices=["day", "week"]); ap.add_argument("--minwk", type=int, default=4); ap.add_argument("--minweeks", type=int, default=40)
    a = ap.parse_args()
    if a.selftest: selftest()
    else:
        s, hs = load(a); run(s, a.tag, a.out, a.draws, a.minday, hs, a.grain, a.minweeks)
