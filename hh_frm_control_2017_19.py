"""hh_frm_control_2017_19.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14)
The historical regulatory control for the summer port-sector contrast. Chatham's west side had three PM2.5 FRM/FEM sites:
0017 Savannah-Market Street (1999-2012), 0091 Savannah-Mercer (1999-2019; the site nearest the terminal gates) and 1002 L&A
(T640 since 2017-11, FRM since 2023). None of them saw the connector, so every summer before 2026 is a placebo summer, and the
Mercer/L&A overlap (2017-11..2019-06) is a two-site control for the spatial gradient. One basis: 24-h daily means (FRM 24 HOUR
or T640 24-HR BLK AVG), KSAV hourly wind (the only wind source that spans 1999-2026), the port-sector label per site as the
share of non-calm hours in the day with |drct - bearing(site -> terminal)| <= 30 deg.
 (1) Per site x summer (15 Jul-31 Aug): n days, mean, port-day mean (share >= 0.5) minus other-day mean with a 4000-draw day
     bootstrap (seed 8905), and the OLS slope of daily mean on port share (ug/m3 per unit share) with HC1 SE.
     The 2026 L&A row is read against its own 2018-2025 rows: that is the placebo envelope for a sector-conditional change.
 (2) Mercer - L&A paired daily difference in the overlap, all months and summer only: mean, r, and the slope of the difference on
     Mercer's port share (does the gates-side site read higher than L&A when the wind comes from the terminal?). Also Market St -
     Mercer 1999-2012 on the same basis.
 (3) Annual summer means for every site-year (the long baseline behind tab:westside).
Inputs:  met/aqs_daily/d_*_88101.csv.gz (hh_store long form: site, poc, param, duration, date_local, mean, ...); met/ksav_hourly.csv (hour, drct, ws_ms)
Outputs: met/frm_summer_port_increment_v1.csv, met/frm_paired_gradient_v1.csv, met/frm_summer_means_v1.csv
Usage:   python hh_frm_control_2017_19.py    |    python hh_frm_control_2017_19.py selftest
Caveats: FRM is 1-in-3-day in most years (n ~ 16 per summer); T640 24-h block averages are 1-in-1. Method bias T640 - FRM ~ +0.3
         (met/aqs_westside_paired_overlap_v1.csv) is not removed here; pairs are same-method where possible and the method is in the row.
"""
import sys, os, numpy as np, pandas as pd
from hh_model import bearing, angdiff, P, HALF
TZ = "America/New_York"
SITE = {"0017": ("Market_St", (32.092957, -81.143990), "FRM 24 HOUR"), "0091": ("Mercer", (32.110679, -81.161823), "FRM 24 HOUR"),
        "1002": ("L&A", (32.090779, -81.130222), "T640 24-HR BLK AVG")}
rng = np.random.default_rng(8905)

def daily_series(d):
    """pick one daily series per site: FRM 24 HOUR (poc 1) for 0017/0091; T640 24-HR BLK AVG poc 3 for 1002, FRM poc 1 kept as 'la_frm'."""
    d = d.copy(); d["date"] = pd.to_datetime(d.date_local); d["site"] = d.site.astype(str).str.zfill(4); d["poc"] = d.poc.astype(int)
    out = {}
    for s in ["0017", "0091"]:
        g = d[(d.site == s) & (d.duration == "24 HOUR") & (d.poc == 1)]
        out[s] = g.groupby("date")["mean"].mean()
    g = d[(d.site == "1002") & (d.duration == "24-HR BLK AVG") & (d.poc == 3)]; out["1002"] = g.groupby("date")["mean"].mean()
    g = d[(d.site == "1002") & (d.duration == "24 HOUR") & (d.poc == 1)]; out["1002_frm"] = g.groupby("date")["mean"].mean()
    return out

def port_share(k):
    """KSAV hourly -> daily (local date) share of non-calm hours in each site's port sector, and daily mean wind speed."""
    k = k.dropna(subset=["drct", "ws_ms"]).copy(); t = pd.to_datetime(k.hour, utc=True).dt.tz_convert(TZ); k["date"] = t.dt.tz_localize(None).dt.normalize()
    nc = k.ws_ms >= 0.5; out = pd.DataFrame({"ws_mean": k.groupby("date").ws_ms.mean(), "n_h": k.groupby("date").size()})
    for s, (nm, ll, _) in SITE.items():
        inport = nc & (angdiff(k.drct, bearing(ll, P)) <= HALF)
        out[f"share_{s}"] = inport.groupby(k.date).sum() / nc.groupby(k.date).sum().replace(0, np.nan)
    return out

def summer(dates): return (dates.month == 7) & (dates.day >= 15) | (dates.month == 8)

def boot(sa, sb):
    if len(sa) < 4 or len(sb) < 4: return (np.nan,) * 4
    bs = np.array([rng.choice(sa.values, len(sa)).mean() - rng.choice(sb.values, len(sb)).mean() for _ in range(4000)])
    return sa.mean() - sb.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), (bs < 0).mean()

def ols_hc1(x, y):
    X = np.column_stack([np.ones(len(x)), x]); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b
    XtXi = np.linalg.pinv(X.T @ X); V = XtXi @ (X.T * e ** 2) @ X @ XtXi * len(x) / max(len(x) - 2, 1)
    return b[1], float(np.sqrt(V[1, 1]))

def increments(series, ps):
    rows, means = [], []
    for s, (nm, _, meth) in SITE.items():
        y = series[s].rename("pm").to_frame().join(ps, how="inner").dropna(subset=[f"share_{s}", "pm"])
        for yr, g in y[summer(y.index)].groupby(y[summer(y.index)].index.year):
            if len(g) < 8: continue
            sh = g[f"share_{s}"]; pd_ = g.pm[sh >= 0.5]; od = g.pm[sh < 0.5]; r = boot(pd_, od); sl, se = ols_hc1(sh.values, g.pm.values)
            rows.append(dict(site=nm, aqs=s, method=meth, year=yr, n_days=len(g), mean=g.pm.mean(), n_port_days=len(pd_), port_day_mean=pd_.mean() if len(pd_) else np.nan,
                             other_day_mean=od.mean() if len(od) else np.nan, port_minus_other=r[0], lo=r[1], hi=r[2], p_lt0=r[3], slope_per_unit_share=sl, slope_se=se,
                             mean_port_share=sh.mean(), basis="15 Jul-31 Aug; KSAV wind; port day = share >= 0.5 of non-calm hours within 30 deg of bearing site->terminal"))
        for yr, g in y.groupby(y.index.year):
            gs = g[summer(g.index)]
            means.append(dict(site=nm, aqs=s, method=meth, year=yr, n_days_year=len(g), mean_year=g.pm.mean(), n_days_summer=len(gs), mean_summer=gs.pm.mean() if len(gs) else np.nan))
    R = pd.DataFrame(rows)
    if len(R):
        la = R[(R.aqs == "1002") & (R.year < 2026)]
        if len(la) and (R.year == 2026).any():
            e = la.port_minus_other.dropna(); x = R[(R.aqs == "1002") & (R.year == 2026)].port_minus_other.iloc[0]
            R.loc[(R.aqs == "1002") & (R.year == 2026), "rank_in_2018_2025_envelope"] = f"{int((e < x).sum())} of {len(e)} earlier summers lower; range [{e.min():.2f}, {e.max():.2f}]"
    return R, pd.DataFrame(means)

def paired(series, ps):
    rows = []
    for a, b, lab in [("0091", "1002", "Mercer_minus_LA_T640"), ("0091", "1002_frm", "Mercer_minus_LA_FRM"), ("0017", "0091", "MarketSt_minus_Mercer")]:
        j = pd.concat([series[a].rename("a"), series[b].rename("b")], axis=1).dropna().join(ps, how="left")
        if len(j) < 20: continue
        for scope, g in [("all_months", j), ("summer_jul15aug31", j[summer(j.index)])]:
            if len(g) < 10: continue
            d = g.a - g.b; sh = g[f"share_{a}"] if f"share_{a}" in g else pd.Series(np.nan, index=g.index); ok = sh.notna()
            sl, se = ols_hc1(sh[ok].values, d[ok].values) if ok.sum() > 10 else (np.nan, np.nan)
            pdm = d[sh >= 0.5]; odm = d[sh < 0.5]; r = boot(pdm, odm)
            rows.append(dict(pair=lab, scope=scope, first=str(g.index.min().date()), last=str(g.index.max().date()), n_days=len(g), mean_diff=d.mean(), sd_diff=d.std(), r=g.a.corr(g.b),
                             diff_on_port_days=pdm.mean() if len(pdm) else np.nan, diff_on_other_days=odm.mean() if len(odm) else np.nan, port_minus_other=r[0], lo=r[1], hi=r[2], p_lt0=r[3],
                             slope_diff_on_share=sl, slope_se=se, basis="daily 24-h means; port share of the FIRST site's sector from KSAV"))
    return pd.DataFrame(rows)

def main():
    from hh_store import read_gz_glob
    d = read_gz_glob("met/aqs_daily/d_*_88101.csv.gz", dtype={"site": str, "param": str})
    k = pd.read_csv("met/ksav_hourly.csv", usecols=["hour", "drct", "ws_ms"])
    series = daily_series(d); ps = port_share(k)
    R, Mn = increments(series, ps); Pp = paired(series, ps)
    R.round(4).to_csv("met/frm_summer_port_increment_v1.csv", index=False); Mn.round(4).to_csv("met/frm_summer_means_v1.csv", index=False); Pp.round(4).to_csv("met/frm_paired_gradient_v1.csv", index=False)
    pd.set_option("display.width", 250)
    print("bearings site->terminal:", {nm: round(bearing(ll, P), 1) for s, (nm, ll, _) in SITE.items()})
    print("\n== SUMMER PORT INCREMENT"); print(R.drop(columns="basis").round(2).to_string(index=False))
    print("\n== PAIRED GRADIENT"); print(Pp.drop(columns="basis").round(2).to_string(index=False))
    print("\n== SUMMER MEANS"); print(Mn.pivot(index="year", columns="site", values="mean_summer").round(2).to_string())

def selftest():
    r = np.random.default_rng(2); hrs = pd.date_range("2017-01-01", "2019-12-31 23:00", freq="h", tz="UTC")
    k = pd.DataFrame(dict(hour=hrs, drct=r.uniform(0, 360, len(hrs)), ws_ms=r.gamma(2, 1.5, len(hrs))))
    days = pd.date_range("2017-01-01", "2019-12-31", freq="D")
    rows = []
    for s, poc, dur in [("0091", 1, "24 HOUR"), ("1002", 3, "24-HR BLK AVG"), ("1002", 1, "24 HOUR"), ("0017", 1, "24 HOUR")]:
        sel = days[::3] if dur == "24 HOUR" else days
        rows.append(pd.DataFrame(dict(site=s, poc=poc, param="88101", duration=dur, date_local=sel.strftime("%Y-%m-%d"), mean=r.gamma(6, 1.4, len(sel)))))
    series = daily_series(pd.concat(rows, ignore_index=True)); ps = port_share(k)
    assert ps.share_0091.between(0, 1).all() and len(series["1002"]) == len(days)
    R, Mn = increments(series, ps); Pp = paired(series, ps)
    assert len(R) >= 4 and len(Pp) >= 2 and len(Mn) >= 6; print("selftest ok", len(R), len(Pp), len(Mn))

if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
