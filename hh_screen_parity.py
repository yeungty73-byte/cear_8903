#!/usr/bin/env python
r"""hh_screen_parity.py v0.1 -- CEAR 8903 (2026-10-17)
Screen parity: the battery the PM2.5 anomaly field passed in Sec. 5 (distribution, season,
dependence, space-time separability) applied unchanged to SO2 and to counted traffic, plus the
aggregation ladder that decides which time unit a figure may summarise to. Rules R1-R4 are fixed
in METHOD_NOTES DU before any real run.

Definitions (site s, time t, seasonal cell c(t) = month x hour for hourly data, month x weekday for daily):
  a_{s,t} := y_{s,t} - mean_{t' in c(t)} y_{s,t'}                      (anomaly; Sec. 5 house form)
  L*_s    := min{u : rho_s(u) < 0.1}                                   (block length; Tab. acf rule)
  kappa_{ss'}(u) := C_{ss'}(u) C_{ss}(0) / ( C_{ss'}(0) C_{ss}(u) ), both lead orders (separability ratio; 1 iff separable)
  For a year Y with month means m_{Y,k}:  raw  = mean of days;  std = (1/12) sum_k m_{Y,k}
  std_imp fills an absent month k by clim_k + mean_k'(m_{Y,k'} - clim_k');  shift_Y := raw - std_imp;
  admissible_Y :<=> every month has >= 0.75 of its days.
Rules:
  R1 transform: |skew(y)| > 1  and  |skew(log y)| < 0.5  =>  Gaussian-likelihood methods on log scale.
  R2 blocks:    every bootstrap uses blocks of >= L* (hours -> ceil(L*/24) days).
  R3 separable: |rho_{ss'}(0)| >= 0.2 and max_{u <= U} |kappa(u) - 1| > 0.10  =>  non-separable; cross-site contrasts
                remove the shared term first. |rho(0)| < 0.2  =>  kappa undefined (ratio of near-zero covariances); R3 n/a.
  R4 annual:    a year is drawn iff admissible; the drawn value is std with a within-month block-bootstrap interval;
                the trend is the slope of daily anomalies + seasonal mean on time, block-bootstrapped;
                the old annual-point OLS line is drawn beside it, faded.
Usage:
  python hh_screen_parity.py --selftest
  python hh_screen_parity.py --csv FILE --metric pm25 [--time COL --site COL --value COL] [--freq H|D] [--filter QUERY]
  python hh_screen_parity.py --csv hh_hourly_v2.csv --wide og,hh,wv,ty --time COL --metric pm25h
  python hh_screen_parity.py --aqs-json "met/aqs_hourly/h_42401_*_full.json" --metric so2 --freq H
  python hh_screen_parity.py --drakewell "<Dropbox>\...\CS8903_CEAR\drakewell" --metric heavy --freq D
Outputs: met/screen_parity_<metric>_v1.csv, met/screen_parity_<metric>_kappa_v1.csv, met/annual_admissible_<metric>_v1.csv
"""
import argparse, math, os, re, sys
import numpy as np, pandas as pd
from scipy import stats

def detect(df, time=None, site=None, value=None):
    cols = list(df.columns); low = {c: c.lower() for c in cols}
    pick = lambda pats: next((c for p in pats for c in cols if re.search(p, low[c])), None)
    time = time or pick([r"^datetime", r"date[ _]?gmt|date[ _]?local|^date$|^time|timestamp|^valid|^hour|^day"])
    site = site or pick([r"^site$|site[ _]?num|site[ _]?id|station|^sensor|^receptor|^loc"])
    value = value or pick([r"so2|pm2|pm25|volume|count|aadt|^value$|arithmetic mean|sample measurement|^conc"])
    if not time or not value:
        sys.exit(f"cannot detect columns; header = {cols}; pass --time/--site/--value")
    return time, site, value

def acf(x, kmax):
    x = np.asarray(x, float); m = np.isfinite(x); x = np.where(m, x - np.nanmean(x), 0.0)
    v = (x * x).sum() / max(m.sum(), 1); out = [1.0]
    for k in range(1, kmax + 1):
        pm = m[k:] & m[:-k]
        out.append((x[k:] * x[:-k])[pm].sum() / max(pm.sum(), 1) / v if v > 0 else np.nan)
    return np.array(out)

def cell(idx, freq):
    return idx.month * 100 + (idx.hour if freq == "H" else idx.dayofweek)

def site_screen(s, freq, kmax):
    y = s.values.astype(float); pos = y[np.isfinite(y) & (y > 0)]
    sk = stats.skew(y[np.isfinite(y)]); skl = stats.skew(np.log(pos)) if len(pos) > 10 else np.nan
    lam = stats.boxcox(pos)[1] if len(pos) > 10 and np.ptp(pos) > 0 else np.nan
    aic = {}
    if len(pos) > 30:
        for nm, dist in (("lognorm", stats.lognorm), ("gamma", stats.gamma), ("norm", stats.norm)):
            try:
                p = dist.fit(pos, floc=0) if nm != "norm" else dist.fit(pos)
                aic[nm] = 2 * len(p) - 2 * dist.logpdf(pos, *p).sum()
            except Exception:
                aic[nm] = np.nan
    c = cell(s.index, freq); a = s - s.groupby(c).transform("mean")
    tot = np.nanvar(s.values); mo = s.groupby(s.index.month).transform("mean"); sub = s.groupby(s.index.hour if freq == "H" else s.index.dayofweek).transform("mean")
    r = acf(a.values, kmax); L = next((k for k in range(1, len(r)) if r[k] < 0.1), np.nan)
    r1 = r[1]; n = int(np.isfinite(a.values).sum())
    return dict(n=n, share_nonpos=float(np.mean(y[np.isfinite(y)] <= 0)), skew=sk, skew_log=skl, boxcox_lambda=lam,
                best_fit=min(aic, key=lambda k: aic[k] if np.isfinite(aic[k]) else 1e300) if aic else None,
                eta2_month=np.nanvar(mo.values) / tot, eta2_sub=np.nanvar(sub.values) / tot,
                rho1=r1, Lstar=L, n_eff=n * (1 - r1) / (1 + r1) if np.isfinite(r1) else np.nan,
                R1_log=bool(abs(sk) > 1 and np.isfinite(skl) and abs(skl) < 0.5)), a

def kappa(A, U):
    rows = []; sites = list(A.columns)
    for i, s1 in enumerate(sites):
        for s2 in sites[i + 1:]:
            x, z = A[s1].values, A[s2].values
            def cc(u, p, q):
                pp, qq = (p[u:], q[:-u]) if u else (p, q); m = np.isfinite(pp) & np.isfinite(qq)
                return np.mean((pp[m] - np.mean(pp[m])) * (qq[m] - np.mean(qq[m]))) if m.sum() > 30 else np.nan
            c0, cxx0 = cc(0, x, z), cc(0, x, x)
            czz0 = cc(0, z, z)
            ks = [cc(u, x, z) * cxx0 / (c0 * cc(u, x, x)) if c0 and cc(u, x, x) else np.nan for u in range(1, U + 1)]
            kr = [cc(u, z, x) * czz0 / (c0 * cc(u, z, z)) if c0 and cc(u, z, z) else np.nan for u in range(1, U + 1)]
            r0 = c0 / math.sqrt(cxx0 * czz0) if c0 else np.nan
            both = np.abs(np.r_[ks, kr] - 1); dev = np.nanmax(both) if np.isfinite(both).any() and abs(r0) >= 0.2 else np.nan
            rows.append(dict(pair=f"{s1}-{s2}", rho0=r0,
                             **{f"k{u}": k for u, k in enumerate(ks, 1)}, **{f"k{u}_rev": k for u, k in enumerate(kr, 1)},
                             max_dev=dev, R3_nonsep=(bool(dev > 0.10) if np.isfinite(dev) else "n/a: |rho0|<0.2")))
    return pd.DataFrame(rows)

def annual(d, Ldays, B, rng):
    d = d.dropna(); df = pd.DataFrame({"y": d.values}, index=d.index); df["Y"] = df.index.year; df["M"] = df.index.month
    clim = df.groupby("M").y.mean().reindex(range(1, 13)); out = []
    for Y, g in df.groupby("Y"):
        dim = pd.Series(pd.date_range(f"{Y}-01-01", f"{Y}-12-31").month).value_counts()
        cov = g.groupby("M").size().reindex(range(1, 13), fill_value=0) / dim.sort_index().values
        mm = g.groupby("M").y.mean().reindex(range(1, 13)); ok = bool((cov >= 0.75).all())
        std = mm.mean() if mm.notna().all() else np.nan; lo = hi = np.nan
        off = np.nanmean((mm - clim).values) if mm.notna().any() else np.nan
        std_imp = np.where(mm.isna(), clim + off, mm).mean()
        if ok:
            bs = []
            for _ in range(B):
                ms = []
                for k, gk in g.groupby("M"):
                    v = gk.y.values; nb = max(1, math.ceil(len(v) / Ldays)); st = rng.integers(0, max(len(v) - Ldays, 0) + 1, nb)
                    ms.append(np.concatenate([v[s:s + Ldays] for s in st])[:len(v)].mean())
                bs.append(np.mean(ms))
            lo, hi = np.percentile(bs, [2.5, 97.5])
        out.append(dict(year=Y, days=len(g), months_present=int(mm.notna().sum()), min_month_cov=round(cov.min(), 3),
                        raw=g.y.mean(), std=std, std_imputed=std_imp, shift=g.y.mean() - std_imp, std_lo=lo, std_hi=hi, R4_admissible=ok))
    A = pd.DataFrame(out)
    t = (df.index - df.index[0]).days.values / 365.25; seas = df.groupby("M").y.transform("mean").values
    an = df.y.values - seas; X = np.c_[np.ones_like(t), t]; b = np.linalg.lstsq(X, an, rcond=None)[0][1]; bs = []
    nb = math.ceil(len(an) / Ldays)
    for _ in range(B):
        st = rng.integers(0, len(an) - Ldays + 1, nb); ix = np.concatenate([np.arange(s, s + Ldays) for s in st])[:len(an)]
        bs.append(np.linalg.lstsq(X[ix], an[ix], rcond=None)[0][1])
    adm = A[A.R4_admissible]; old = np.polyfit(A.year, A.raw, 1)[0] if len(A) > 2 else np.nan
    new = dict(slope_daily=b, slope_lo=np.percentile(bs, 2.5), slope_hi=np.percentile(bs, 97.5),
               slope_annual_raw_all=old, slope_annual_std_adm=np.polyfit(adm.year, adm["std"], 1)[0] if len(adm) > 2 else np.nan)
    return A, new

def load_aqs_json(pattern, poc=None):
    import glob, json
    rows = []
    for f in sorted(glob.glob(pattern)):
        d = json.load(open(f, encoding="utf-8")); rows += d.get("Data", d if isinstance(d, list) else [])
        print(f"loaded {f}: {len(d.get('Data', []))} rows", flush=True)
    df = pd.DataFrame(rows)
    if poc is not None and "poc" in df:
        df = df[df.poc.astype(str) == str(poc)]
    df["t"] = pd.to_datetime(df.date_local + " " + df.time_local, errors="coerce")
    df = df[["t", "site_number", "sample_measurement"]].rename(columns={"site_number": "site", "sample_measurement": "value"})
    df.attrs["cols"] = ("t", "site", "value"); return df

def load_drakewell(folder):
    import glob
    out = []
    for f in sorted(glob.glob(os.path.join(folder, "0000*.csv"))):
        d = pd.read_csv(f)
        if "Statistic" not in d.columns or "F8" not in d.columns:
            continue
        d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["t"] = pd.to_datetime(d.Statistic)
        d["value"] = d[[f"F{i}" for i in range(8, 14)]].apply(pd.to_numeric, errors="coerce").sum(1)
        g = d.groupby("t", as_index=False).value.sum(); g["site"] = os.path.basename(f)[6:12]; out.append(g)
    df = pd.concat(out); df = df.groupby(["t", "site"], as_index=False).value.sum()
    print(f"drakewell stations {df.site.nunique()} days {df.t.nunique()}", flush=True)
    df.attrs["cols"] = ("t", "site", "value"); return df

def run(df, metric, freq, B, U, kmax, seed=8903, out=True):
    rng = np.random.default_rng(seed); t, s, v = df.attrs["cols"]
    df = df.assign(_t=pd.to_datetime(df[t], errors="coerce"), _v=pd.to_numeric(df[v], errors="coerce")).dropna(subset=["_t"])
    df["_s"] = df[s].astype(str) if s else "all"
    W = df.pivot_table(index="_t", columns="_s", values="_v", aggfunc="mean").sort_index()
    W = W.asfreq("h" if freq == "H" else "D")
    rows, A = [], {}
    for c in W.columns:
        r, a = site_screen(W[c], freq, kmax); rows.append(dict(site=c, metric=metric, freq=freq, **r)); A[c] = a
    S = pd.DataFrame(rows); K = kappa(pd.DataFrame(A), U) if len(A) > 1 else pd.DataFrame()
    Ann, tr = [], []
    for c in W.columns:
        d = W[c].resample("D").mean() if freq == "H" else W[c]
        L = S.loc[S.site == c, "Lstar"].iloc[0]; Ld = int(max(1, math.ceil(L / 24))) if freq == "H" and np.isfinite(L) else int(L) if np.isfinite(L) else 3
        if d.dropna().shape[0] < 400:
            continue
        a_, n_ = annual(d, max(Ld, 1), B, rng); a_.insert(0, "site", c); Ann.append(a_); tr.append(dict(site=c, block_days=Ld, **n_))
    Ann = pd.concat(Ann) if Ann else pd.DataFrame(); T = pd.DataFrame(tr)
    if out:
        os.makedirs("met", exist_ok=True)
        (S.merge(T, on="site", how="left") if len(T) else S).to_csv(f"met/screen_parity_{metric}_v1.csv", index=False)
        K.to_csv(f"met/screen_parity_{metric}_kappa_v1.csv", index=False); Ann.to_csv(f"met/annual_admissible_{metric}_v1.csv", index=False)
        pd.set_option("display.width", 200)
        print(S.round(3).to_string(index=False)); print(K.round(3).to_string(index=False)); print(T.round(4).to_string(index=False))
        if len(Ann):
            print(Ann[~Ann.R4_admissible | (Ann["shift"].abs() > 0.5)].round(3).to_string(index=False))
    return S, K, Ann, T

def selftest():
    rng = np.random.default_rng(1); idx = pd.date_range("2018-01-01", "2021-12-31 23:00", freq="h"); n = len(idx)
    seas = 0.6 * np.cos(2 * np.pi * (idx.dayofyear - 20) / 365.25) + 0.3 * np.sin(2 * np.pi * idx.hour / 24)
    e = np.zeros(n); z = rng.normal(0, 0.35, n)
    for i in range(1, n): e[i] = 0.93 * e[i - 1] + z[i]
    shared = e; local = np.zeros(n); z2 = rng.normal(0, 0.2, n)
    for i in range(1, n): local[i] = 0.8 * local[i - 1] + z2[i]
    a = np.exp(1.5 + seas + shared); b = np.exp(1.4 + seas + np.r_[np.zeros(3), shared[:-3]] * 0.9 + local)
    df = pd.DataFrame({"t": np.r_[idx, idx], "site": ["a"] * n + ["b"] * n, "so2": np.r_[a, b]})
    keep = ~((df.t.dt.year == 2019) & (df.t.dt.month.isin([6, 7, 8, 9])) & (df.site == "a"))
    df = df[keep]; df.attrs["cols"] = ("t", "site", "so2")
    S, K, A, T = run(df, "selftest", "H", 60, 6, 120, out=False)
    assert S.R1_log.all(), S[["skew", "skew_log"]]
    sk = S["skew"]
    assert (S.Lstar > 6).all(), S.Lstar
    assert K.R3_nonsep.iloc[0] == True, K
    flag = A[(A.site == "a") & (A.year == 2019)].iloc[0]
    assert not flag.R4_admissible and abs(flag["shift"]) > 0.3, flag
    assert A[(A.site == "b")].R4_admissible.all()
    print(f"selftest ok: R1 log chosen (skew {sk.iloc[0]:.2f} -> {S.skew_log.iloc[0]:.2f}); L* {int(S.Lstar.iloc[0])} h; "
          f"kappa max dev {K.max_dev.iloc[0]:.2f} -> non-separable; summer-gap year shift {flag['shift']:+.2f} flagged inadmissible")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--csv"); ap.add_argument("--metric", default="x")
    ap.add_argument("--time"); ap.add_argument("--site"); ap.add_argument("--value"); ap.add_argument("--freq", default="H")
    ap.add_argument("--B", type=int, default=400); ap.add_argument("--U", type=int, default=6); ap.add_argument("--kmax", type=int, default=240)
    ap.add_argument("--aqs-json", help="glob of AQS sampleData JSON, e.g. met/aqs_hourly/h_42401_*_full.json"); ap.add_argument("--poc")
    ap.add_argument("--wide", help="comma list of site columns in a wide CSV (e.g. og,hh,wv,ty); melted to long; pass --time")
    ap.add_argument("--drakewell", help="folder of Drakewell daily per-direction CSVs (FHWA F8-F13 heavy summed)")
    ap.add_argument("--filter", help="pandas query, e.g. \"`Sample Duration`=='24 HOUR'\""); ap.add_argument("--header", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not (a.csv or a.aqs_json or a.drakewell):
        selftest(); sys.exit()
    if a.header and a.csv:
        print(list(pd.read_csv(a.csv, nrows=3).columns)); sys.exit()
    if a.aqs_json:
        df = load_aqs_json(a.aqs_json, a.poc)
    elif a.drakewell:
        df = load_drakewell(a.drakewell); a.freq = "D"
    else:
        df = pd.read_csv(a.csv, low_memory=False)
        if a.filter:
            df = df.query(a.filter)
        if a.wide:
            if not a.time:
                sys.exit(f"--wide needs --time; header = {list(df.columns)}")
            df = df.melt(id_vars=[a.time], value_vars=[c.strip() for c in a.wide.split(",")], var_name="site", value_name="value")
            df.attrs["cols"] = (a.time, "site", "value")
        else:
            df.attrs["cols"] = detect(df, a.time, a.site, a.value)
    print("columns", df.attrs["cols"], "rows", len(df), flush=True)
    run(df, a.metric, a.freq, a.B, a.U, a.kmax)
