#!/usr/bin/env python
r"""hh_weekend_contrast.py v0.1 -- CEAR 8903 (2026-10-17)
Foundation test by the weekly cycle: heavy-truck volume falls on weekends for reasons exogenous to the
atmosphere, so a receptor excess that tracks counted freight must fall with it.
Definitions (receptor s, local day d, Tybee background ty):
  e_{s,d} := mean_h pm25_s - mean_h pm25_ty, over hours where both exist; day kept iff >= 18 such hours and no smoke.
  raw contrast        C_s  := mean(e | Mon-Fri) - mean(e | Sat-Sun)
  adjusted contrast   C~_s := same contrast on residuals of e on month fixed effects + log(mean wind speed)
  secondary           C2_s := mean(e~ | Tue-Thu) - mean(e~ | Sun)
  heavy ratio         r_H  := mean(heavy | Sat-Sun) / mean(heavy | Mon-Fri), Drakewell F8-F13, same days
  implied coupling    b_s  := C~_s / (Hbar_wd - Hbar_we)     (ug m-3 per heavy vehicle-day)
Interval: whole calendar weeks resampled (block 7 d >= L* of the daily PM2.5 anomaly), B draws.
Rule (METHOD_NOTES DV s.2, fixed before the run), on C~_s:
  SUPPORTED     :<=> CI95(C~_s) > 0  AND  r_H <= 0.7
  NOT-DETECTED  :<=> 0 in CI95(C~_s); MDI_s := 1.96 * SE_boot reported beside it
  OPPOSITE      :<=> CI95(C~_s) < 0  (weekly cycle against freight => a non-freight weekly source; confound flag)
Usage:
  python hh_weekend_contrast.py --selftest
  python hh_weekend_contrast.py --hourly hh_hourly_v2.csv --drakewell DIR --stations 510107,510129,510649 [--B 2000]
  python hh_weekend_contrast.py --hourly hh_hourly_v2.csv --prefix no2 --minh 3   (TEMPO scan-hours; steep-gradient tracer)
Outputs: met/weekend_contrast_<prefix>_v1.csv, met/weekend_daily_<prefix>_v1.csv
Upgrade from reading (DL): weekly-cycle contrasts are the classic traffic signature for NO/NO2, weak or mixed for PM2.5
(Saturday -4 %, Sunday +5 % PM2.5 in a GAM with weekly cycle + meteorology; null at industrial and rural stations), so
NO2 runs beside PM2.5 and PM2.5 NOT-DETECTED is read against the NO2 row, never alone.
"""
import argparse, glob, os, sys
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
REC = ("woodville", "hudson", "ogeecheeton")

def daily(h, P="pm25", minh=18):
    h = h.copy(); h["d"] = pd.to_datetime(h["date_local"]).dt.normalize()
    smoke = h.groupby("d")["smoke"].apply(lambda x: x.astype(str).str.lower().isin(["true", "1", "1.0"]).any()) if "smoke" in h else None
    out = pd.DataFrame(index=sorted(h.d.unique()))
    for s in REC:
        m = h[f"{P}_{s}"].notna() & h[f"{P}_tybee"].notna(); g = h[m].groupby("d")
        e = g[f"{P}_{s}"].mean() - g[f"{P}_tybee"].mean(); n = g.size()
        out[f"e_{s}"] = e.where(n >= minh)
    out["ty"] = h.groupby("d")[f"{P}_tybee"].mean()
    out["lws"] = np.log(h.groupby("d")["ws_ms"].mean().clip(lower=0.3))
    if smoke is not None:
        out.loc[smoke[smoke].index.intersection(out.index), [f"e_{s}" for s in REC]] = np.nan
    out["dow"] = out.index.dayofweek; out["month"] = out.index.month; out["wk"] = out.index.to_period("W-SUN")
    return out

def resid(D, col):
    m = D[col].notna() & D.lws.notna(); X = pd.get_dummies(D.loc[m, "month"].astype(str), drop_first=False).astype(float)
    X["lws"] = D.loc[m, "lws"]; y = D.loc[m, col].values; b = np.linalg.lstsq(X.values, y, rcond=None)[0]
    r = pd.Series(np.nan, index=D.index); r[m] = y - X.values @ b + y.mean(); return r

def contrast(x, dow, a, b):
    return np.nanmean(x[np.isin(dow, a)]) - np.nanmean(x[np.isin(dow, b)])

def boot(D, col, a, b, B, rng):
    weeks = D.wk.unique(); idx = {w: np.where(D.wk.values == w)[0] for w in weeks}; x = D[col].values; dw = D.dow.values; vals = []
    for _ in range(B):
        ii = np.concatenate([idx[w] for w in rng.choice(weeks, len(weeks))]); vals.append(contrast(x[ii], dw[ii], a, b))
    v = np.array(vals); return np.nanpercentile(v, [2.5, 97.5]), np.nanstd(v)

WD, WE, MID, SUN = [0, 1, 2, 3, 4], [5, 6], [1, 2, 3], [6]

def heavy(folder, stations):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "0000*.csv"))):
        st = os.path.basename(f)[6:12]
        if stations and st not in stations: continue
        d = pd.read_csv(f)
        if "Statistic" not in d.columns or "F8" not in d.columns: continue
        d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["d"] = pd.to_datetime(d.Statistic)
        d["v"] = d[[f"F{i}" for i in range(8, 14)]].apply(pd.to_numeric, errors="coerce").sum(axis=1)
        g = d.groupby("d").v.sum().reset_index(); g["st"] = st; rows.append(g)
    return pd.concat(rows) if rows else pd.DataFrame(columns=["d", "v", "st"])

def run(D, H, B=2000, seed=8903, out=True, tag="pm25"):
    rng = np.random.default_rng(seed); res = []
    Hs = {st: g.set_index("d").v for st, g in H.groupby("st")} if len(H) else {}
    for s in REC:
        col = f"e_{s}"; D[f"r_{s}"] = resid(D, col)
        for est, c in (("raw", col), ("adj", f"r_{s}")):
            C = contrast(D[c].values, D.dow.values, WD, WE); ci, se = boot(D, c, WD, WE, B, rng)
            C2 = contrast(D[c].values, D.dow.values, MID, SUN); ci2, _ = boot(D, c, MID, SUN, max(B // 4, 200), rng)
            row = dict(receptor=s, estimator=est, days=int(D[c].notna().sum()), C=C, lo=ci[0], hi=ci[1], MDI=1.96 * se, C2_tuethu_sun=C2, lo2=ci2[0], hi2=ci2[1])
            for st, hv in Hs.items():
                dd = D.index[D[c].notna()].intersection(hv.index); hv2 = hv.loc[dd]
                if len(hv2) < 28: continue
                wd, we = hv2[hv2.index.dayofweek < 5].mean(), hv2[hv2.index.dayofweek >= 5].mean()
                row[f"rH_{st}"] = we / wd; row[f"b_{st}"] = C / (wd - we) if wd > we else np.nan
            res.append(row)
    R = pd.DataFrame(res)
    rH = R.filter(like="rH_").min(axis=1) if R.filter(like="rH_").shape[1] else pd.Series(np.nan, index=R.index)
    R["verdict"] = np.where(R.lo > 0, np.where(rH <= 0.7, "SUPPORTED", "SUPPORTED-rH-unmet"), np.where(R.hi < 0, "OPPOSITE", "NOT-DETECTED"))
    R.loc[R.estimator == "raw", "verdict"] = "(raw: shown beside, not decisive)"
    tyC = contrast(D.ty.values, D.dow.values, WD, WE)
    if out:
        os.makedirs("met", exist_ok=True); R.to_csv(f"met/weekend_contrast_{tag}_v1.csv", index=False); D.drop(columns="wk").to_csv(f"met/weekend_daily_{tag}_v1.csv")
        pd.set_option("display.width", 220); print(R.round(4).to_string(index=False)); print(f"placebo: Tybee raw weekday-weekend {tyC:+.3f} (regional weekly cycle, removed by e)")
    return R, tyC

def selftest():
    rng = np.random.default_rng(2); idx = pd.date_range("2024-01-01", "2025-12-31 23:00", freq="h"); n = len(idx)
    day = idx.normalize(); dow = idx.dayofweek.values
    reg = np.repeat(rng.normal(8, 2.0, len(day.unique())), 24)[:n] + 1.5 * np.cos(2 * np.pi * idx.dayofyear / 365)
    ws = np.clip(rng.gamma(3, 1.2, n), 0.3, None)
    h = pd.DataFrame({"date_local": day, "pm25_tybee": reg + rng.normal(0, 1, n), "ws_ms": ws, "smoke": False})
    h["pm25_woodville"] = reg + 1.0 + 0.9 * (dow < 5) + rng.normal(0, 1.5, n)
    h["pm25_hudson"] = reg + 0.5 + rng.normal(0, 1.5, n); h["pm25_ogeecheeton"] = reg - 0.2 + rng.normal(0, 1.5, n)
    D = daily(h); dd = pd.date_range("2024-01-01", "2025-12-31")
    H = pd.DataFrame({"d": dd, "v": np.where(dd.dayofweek < 5, 3000, 1200) + rng.normal(0, 150, len(dd)), "st": "510129"})
    R, _ = run(D, H, B=300, out=False); A = R[R.estimator == "adj"].set_index("receptor")
    assert A.loc["woodville", "verdict"] == "SUPPORTED", A
    assert A.loc["ogeecheeton", "verdict"] == "NOT-DETECTED" and A.loc["hudson", "verdict"] == "NOT-DETECTED", A
    assert abs(A.loc["woodville", "C"] - 0.9) < 0.3 and abs(A.loc["woodville", "rH_510129"] - 0.4) < 0.05
    print(f"selftest ok: planted +0.90 weekday excess at wv -> C~ {A.loc['woodville','C']:+.2f} SUPPORTED (r_H {A.loc['woodville','rH_510129']:.2f}); "
          f"hh, og NOT-DETECTED with MDI {A.loc['hudson','MDI']:.2f}, {A.loc['ogeecheeton','MDI']:.2f}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--hourly"); ap.add_argument("--drakewell"); ap.add_argument("--stations", default="510107,510129,510649")
    ap.add_argument("--B", type=int, default=2000); ap.add_argument("--prefix", default="pm25"); ap.add_argument("--minh", type=int, default=18); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest or not a.hourly:
        selftest(); sys.exit()
    h = pd.read_csv(a.hourly, low_memory=False); D = daily(h, a.prefix, a.minh)
    H = heavy(a.drakewell, set(a.stations.split(","))) if a.drakewell else pd.DataFrame(columns=["d", "v", "st"])
    print(f"days {len(D)}; heavy stations {H.st.nunique() if len(H) else 0}", flush=True); run(D, H, a.B, tag=a.prefix)
