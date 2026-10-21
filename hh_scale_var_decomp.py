r"""hh_scale_var_decomp.py v0.1 -- 2026-10-21 CEAR v1.0.33 (turn 18). Resolves the fig 10 contradiction (daily-only aggregation in sec:st, yearly bars in fig 10)
by putting a rule and a number beside every annual summary, and adds the distribution diagnostics that SO2 and the traffic series never received.
Rules fixed before the run (METHOD_NOTES GO):
  F10a  the variance of a daily series is decomposed by nesting day < week < month < year (ANOVA sums of squares on the working scale);
        an annual mean is admissible as a descriptive location only when the between-year share s_year is printed beside it.
  F10b  a cross-year contrast is inferential only as the year effect of the daily model  log y = year + cos/sin(365.25) + cos/sin(182.6) + dow + holiday,
        with a Bayesian bootstrap (Dirichlet(1) weights over two-week blocks, EN) for its interval; the raw difference of annual means is kept beside it (old method).
  F10c  the working scale is chosen by the diagnostics: log if skew(y) > 1 and skew(log y) is nearer 0 and min(y) > 0, else identity; zeros and sub-MDL
        values are counted and reported, never silently logged; a series with > 5 per cent non-positive values stays on the identity scale with a note.
  F10d  grading follows tab:programme: Pr(effect > 0) >= 0.975 or <= 0.025 SUPPORTED_(POS|NEG); else UNRESOLVED (never 'no effect').
Usage: python hh_scale_var_decomp.py --csv met\aqs_daily\d_1999_2026_plus_epd_v1.csv --date date_local --value arithmetic_mean --filter parameter_code=42401 --filter site_number=1002 --filter "sample_duration=24-HR BLK AVG" --tag so2_1002
       python hh_scale_var_decomp.py --csv met\ais_vh_daily_2023_from_log_v2.csv --date date --value transit --tag ais_transit
       python hh_scale_var_decomp.py --selftest
numpy, pandas, stdlib only. Output: <out>/scale_decomp_<tag>.csv (shares), <out>/year_effect_<tag>.csv (BB posterior), stdout summary.
"""
import sys, argparse, os
import numpy as np, pandas as pd
HOL = ["12-24", "12-25", "12-26", "01-01", "07-04", "11-23"]
def skew(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3: return np.nan
    m = x.mean(); s = x.std()
    return np.nan if s == 0 else ((x - m) ** 3).mean() / s ** 3
def choose_scale(y):
    y = np.asarray(y, float); n = len(y); nonpos = int((y <= 0).sum())
    d = dict(n=n, nonpos=nonpos, share_nonpos=nonpos / max(n, 1), skew_id=skew(y), skew_log=skew(np.log(y[y > 0])) if (y > 0).any() else np.nan,
             q=np.nanpercentile(y, [1, 5, 25, 50, 75, 95, 99]).round(3).tolist())
    if d["share_nonpos"] <= 0.05 and d["skew_id"] > 1 and abs(d["skew_log"]) < abs(d["skew_id"]): d["scale"] = "log"
    else: d["scale"] = "identity"
    return d
def nested_ss(df, w):
    g = df.copy(); g["w"] = w
    gm = g.w.mean(); tot = ((g.w - gm) ** 2).sum()
    def ss_between(keys):
        m = g.groupby(keys).w.transform("mean"); return ((m - gm) ** 2).sum()
    s_year = ss_between(["year"]); s_month = ss_between(["year", "month"]) - s_year
    s_week = max(ss_between(["year", "week"]) - ss_between(["year", "month"]), 0.0); s_day = tot - ss_between(["year", "week"])
    return dict(total=tot, year=s_year / tot, month_in_year=s_month / tot, week_in_month=s_week / tot, day_in_week=s_day / tot)
def design(idx, years):
    doy = idx.dayofyear.values.astype(float)
    cols = [np.ones(len(idx))]; names = ["intercept"]
    for y in years[1:]: cols.append((idx.year.values == y).astype(float)); names.append(f"year{y}")
    cols += [np.cos(2 * np.pi * doy / 365.25), np.sin(2 * np.pi * doy / 365.25), np.cos(4 * np.pi * doy / 365.25), np.sin(4 * np.pi * doy / 365.25)]
    names += ["cos", "sin", "cos2", "sin2"]
    cols.append(np.isin(idx.strftime("%m-%d"), HOL).astype(float)); names.append("holiday")
    for d in range(1, 7): cols.append((idx.dayofweek.values == d).astype(float)); names.append(f"dow{d}")
    return np.column_stack(cols), names
def wls(X, y, w):
    sw = np.sqrt(w); b, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None); return b
def year_effect(df, w, draws=2000, seed=11):
    idx = pd.DatetimeIndex(df.index); years = sorted(idx.year.unique())
    if len(years) < 2: return None
    X, names = design(idx, years); y = np.asarray(w, float)
    b0 = wls(X, y, np.ones(len(y)))
    blocks = ((idx - idx[0]).days // 14).values; ub = np.unique(blocks); rng = np.random.default_rng(seed)
    B = np.empty((draws, X.shape[1]))
    for i in range(draws):
        g = rng.dirichlet(np.ones(len(ub))) * len(ub); B[i] = wls(X, y, g[np.searchsorted(ub, blocks)])
    rows = []
    for j, n in enumerate(names):
        if n.startswith("year"):
            q = np.percentile(B[:, j], [2.5, 50, 97.5]); p = (B[:, j] > 0).mean()
            rows.append(dict(term=n, ols=b0[j], lo=q[0], med=q[1], hi=q[2], pr_pos=p, grade="SUPPORTED_POS" if p >= 0.975 else "SUPPORTED_NEG" if p <= 0.025 else "UNRESOLVED"))
    return pd.DataFrame(rows), years[0]
def run(df, tag, out, draws):
    df = df.sort_index(); df["year"] = df.index.year; df["month"] = df.index.month; df["week"] = df.index.isocalendar().week.values
    diag = choose_scale(df.v.values)
    if diag["scale"] == "log": df = df[df.v > 0]; w = np.log(df.v.values)
    else: w = df.v.values.astype(float)
    ss = nested_ss(df, w); ann = df.groupby("year").v.agg(["mean", "median", "count"])
    print(f"[{tag}] n {diag['n']}, non-positive {diag['nonpos']} ({diag['share_nonpos']:.3f}), skew identity {diag['skew_id']:.2f}, skew log {diag['skew_log']:.2f} -> working scale {diag['scale']}; quantiles 1/5/25/50/75/95/99: {diag['q']}")
    print(f"[{tag}] variance shares on {diag['scale']} scale: year {ss['year']:.3f}, month-in-year {ss['month_in_year']:.3f}, week-in-month {ss['week_in_month']:.3f}, day-in-week {ss['day_in_week']:.3f}")
    print(f"[{tag}] F10a verdict: annual means {'ARE' if ss['year'] >= 0.5 else 'are NOT'} the dominant structure (between-year share {ss['year']:.3f}); fig 10 bars need this share in the caption")
    print(f"[{tag}] days per year: {ann['count'].to_dict()}  (a year under 300 days is flagged in the caption)")
    os.makedirs(out, exist_ok=True)
    pd.DataFrame([dict(tag=tag, scale=diag["scale"], **{k: v for k, v in ss.items()}, **{f"ann_mean_{y}": m for y, m in ann["mean"].items()})]).to_csv(os.path.join(out, f"scale_decomp_{tag}.csv"), index=False)
    ye = year_effect(df, w, draws)
    if ye is not None:
        T, base = ye; T.to_csv(os.path.join(out, f"year_effect_{tag}.csv"), index=False)
        print(f"[{tag}] F10b year effects relative to {base} (daily model, two harmonics, dow, holiday; BB over two-week blocks, {draws} draws):")
        print(T.round(3).to_string(index=False))
        print(f"[{tag}] old method beside it: raw annual means {ann['mean'].round(3).to_dict()}")
    return ss, ye
def load(a):
    df = pd.read_csv(a.csv, low_memory=False)
    for f in a.filter or []:
        k, v = f.split("=", 1); df = df[df[k].astype(str).str.strip() == v.strip()]
    if a.poc_rule == "min" and "poc" in df: df = df[df.poc == df.poc.min()]
    d = pd.to_datetime(df[a.date], errors="coerce"); v = pd.to_numeric(df[a.value], errors="coerce")
    s = pd.DataFrame(dict(v=v.values), index=d).dropna()
    return s[~s.index.duplicated(keep="first")] if a.dupes == "first" else s.groupby(level=0).mean()
def selftest():
    rng = np.random.default_rng(3); idx = pd.date_range("2021-01-01", "2023-12-31", freq="D"); doy = idx.dayofyear.values
    mu = 2.0 + 0.3 * np.cos(2 * np.pi * doy / 365.25) + 0.2 * np.sin(4 * np.pi * doy / 365.25) + np.where(idx.year == 2023, 0.25, 0.0) - 0.1 * (idx.dayofweek >= 5)
    df = pd.DataFrame(dict(v=np.exp(mu + rng.normal(0, 0.45, len(idx)))), index=idx); ss, (T, base) = run(df, "selftest", "graph_selftest_tmp", draws=600)
    S = T.set_index("term")
    assert ss["year"] < 0.5, ss; assert S.loc["year2023", "grade"] == "SUPPORTED_POS", T; assert abs(S.loc["year2023", "med"] - 0.25) < 0.08, T; assert S.loc["year2022", "grade"] == "UNRESOLVED", T
    print("selftest passed: within-year variance dominates, the 2023 shift of 0.25 is recovered, the null 2022 contrast is UNRESOLVED")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv"); ap.add_argument("--date", default="date_local"); ap.add_argument("--value", default="arithmetic_mean")
    ap.add_argument("--filter", action="append"); ap.add_argument("--tag", default="series"); ap.add_argument("--out", default="met"); ap.add_argument("--draws", type=int, default=2000)
    ap.add_argument("--poc-rule", dest="poc_rule", default="min"); ap.add_argument("--dupes", default="mean"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest()
    else: run(load(a), a.tag, a.out, a.draws)
