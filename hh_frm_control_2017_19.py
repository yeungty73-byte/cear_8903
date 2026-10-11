"""hh_frm_control_2017_19.py v0.2 -- CEAR CS 8903, 2026-10-11 (chat v1.0.14)
The historical regulatory control for the summer port-sector contrast. Chatham's west side had three PM2.5 FRM/FEM sites:
0017 Savannah-Market Street (1999-2012), 0091 Savannah-Mercer (1999-2019; the site nearest the terminal gates) and 1002 L&A
(T640 since 2017-11, FRM since 2023). None of them saw the connector, so every summer before 2026 is a placebo summer, and the
Mercer/L&A overlap (2017-11..2019-06) is a two-site control for the spatial gradient. One basis: 24-h daily means (FRM 24 HOUR
or T640 24-HR BLK AVG), KSAV hourly wind (the only wind source spanning 2008-2026; met/ksav_hourly.csv starts 2008), the
port-sector label per site as the share of non-calm hours in the day with |drct - bearing(site -> terminal)| <= 30 deg.
v0.1 result: share >= 0.5 gave 0-2 port days in most summers (mean daily port share 0.06-0.20), so the bootstrap columns were
empty and the 2026 envelope line degenerate; the slope column was the readable one (L&A 2025 +5.2 +- 1.9, 2026 -9.9 +- 5.2;
Mercer mostly negative; Mercer - L&A widens to -2.57 on Mercer-port days, slope -1.39 +- 0.27).
v0.2: port day = top tercile of that summer's daily port share (and share > 0), other = the rest; the 2026 L&A row is ranked by
SLOPE within 2018-2025; the paired table adds the SECOND site's port share (for Mercer - L&A: does the gap change when the wind
blows from the terminal toward L&A, bearing 342, rather than toward Mercer, bearing 35 -- a NE-flow day is a clean-sector day for
both sites, so the first-site slope alone conflates sector climatology with a terminal non-effect).
Inputs:  met/aqs_daily/d_*_88101.csv.gz; met/ksav_hourly.csv (hour, drct, ws_ms)
Outputs: met/frm_summer_port_increment_v2.csv, met/frm_paired_gradient_v2.csv, met/frm_summer_means_v1.csv
Usage:   python hh_frm_control_2017_19.py    |    python hh_frm_control_2017_19.py selftest
Caveats: FRM is 1-in-3-day in most years (n ~ 14-16 per summer before 2014); T640 24-h block averages are 1-in-1. Method bias
         T640 - FRM ~ +0.3 (met/aqs_westside_paired_overlap_v1.csv) is not removed; the method is in the row.
"""
import sys, os, numpy as np, pandas as pd
from hh_model import bearing, angdiff, P, HALF
TZ = "America/New_York"
SITE = {"0017": ("Market_St", (32.092957, -81.143990), "FRM 24 HOUR"), "0091": ("Mercer", (32.110679, -81.161823), "FRM 24 HOUR"),
        "1002": ("L&A", (32.090779, -81.130222), "T640 24-HR BLK AVG")}
rng = np.random.default_rng(8905)

def daily_series(d):
    d = d.copy(); d["date"] = pd.to_datetime(d.date_local); d["site"] = d.site.astype(str).str.zfill(4); d["poc"] = d.poc.astype(int)
    out = {}
    for s in ["0017", "0091"]:
        g = d[(d.site == s) & (d.duration == "24 HOUR") & (d.poc == 1)]; out[s] = g.groupby("date")["mean"].mean()
    g = d[(d.site == "1002") & (d.duration == "24-HR BLK AVG") & (d.poc == 3)]; out["1002"] = g.groupby("date")["mean"].mean()
    g = d[(d.site == "1002") & (d.duration == "24 HOUR") & (d.poc == 1)]; out["1002_frm"] = g.groupby("date")["mean"].mean()
    return out

def port_share(k):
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

def tercile_split(sh):
    """port day = share > 0 and share >= the summer's 67th percentile; returns boolean mask."""
    q = sh.quantile(2 / 3)
    return (sh >= q) & (sh > 0)

def increments(series, ps):
    rows, means = [], []
    for s, (nm, _, meth) in SITE.items():
        y = series[s].rename("pm").to_frame().join(ps, how="inner").dropna(subset=[f"share_{s}", "pm"])
        ys = y[summer(y.index)]
        for yr, g in ys.groupby(ys.index.year):
            if len(g) < 8: continue
            sh = g[f"share_{s}"]; top = tercile_split(sh); pd_, od = g.pm[top], g.pm[~top]; r = boot(pd_, od); sl, se = ols_hc1(sh.values, g.pm.values)
            rows.append(dict(site=nm, aqs=s, method=meth, year=yr, n_days=len(g), mean=g.pm.mean(), n_port_days=int(top.sum()), port_share_cut=sh.quantile(2 / 3),
                             port_day_mean=pd_.mean() if len(pd_) else np.nan, other_day_mean=od.mean() if len(od) else np.nan, port_minus_other=r[0], lo=r[1], hi=r[2], p_lt0=r[3],
                             slope_per_unit_share=sl, slope_se=se, mean_port_share=sh.mean(), max_port_share=sh.max(),
                             basis="15 Jul-31 Aug; KSAV wind; port day = top tercile of the summer's daily port share (share > 0), within 30 deg of bearing site->terminal"))
        for yr, g in y.groupby(y.index.year):
            gs = g[summer(g.index)]
            means.append(dict(site=nm, aqs=s, method=meth, year=yr, n_days_year=len(g), mean_year=g.pm.mean(), n_days_summer=len(gs), mean_summer=gs.pm.mean() if len(gs) else np.nan))
    R = pd.DataFrame(rows)
    if len(R):
        la = R[(R.aqs == "1002") & (R.year.between(2018, 2025))]
        for col in ["slope_per_unit_share", "port_minus_other"]:
            if (R.year == 2026).any() and len(la):
                e = la[col].dropna(); x = R.loc[(R.aqs == "1002") & (R.year == 2026), col]
                if len(e) and len(x) and pd.notna(x.iloc[0]):
                    R.loc[(R.aqs == "1002") & (R.year == 2026), f"rank_2026_{col}"] = f"{int((e < x.iloc[0]).sum())} of {len(e)} summers 2018-2025 lower; range [{e.min():.2f}, {e.max():.2f}]"
    return R, pd.DataFrame(means)

def paired(series, ps):
    rows = []
    for a, b, lab, sb in [("0091", "1002", "Mercer_minus_LA_T640", "1002"), ("0091", "1002_frm", "Mercer_minus_LA_FRM", "1002"), ("0017", "0091", "MarketSt_minus_Mercer", "0091")]:
        j = pd.concat([series[a].rename("a"), series[b].rename("b")], axis=1).dropna().join(ps, how="left")
        if len(j) < 20: continue
        for scope, g in [("all_months", j), ("summer_jul15aug31", j[summer(j.index)])]:
            if len(g) < 10: continue
            d = g.a - g.b; out = dict(pair=lab, scope=scope, first=str(g.index.min().date()), last=str(g.index.max().date()), n_days=len(g), mean_diff=d.mean(), sd_diff=d.std(), r=g.a.corr(g.b))
            for tag, key in [("first", a), ("second", sb)]:
                sh = g[f"share_{key}"]; ok = sh.notna()
                if ok.sum() <= 10: continue
                top = tercile_split(sh[ok]); dd = d[ok]; r_ = boot(dd[top], dd[~top]); sl, se = ols_hc1(sh[ok].values, dd.values)
                out.update({f"{tag}_site": SITE[key][0], f"{tag}_bearing": round(bearing(SITE[key][1], P), 1), f"{tag}_n_port_days": int(top.sum()),
                            f"{tag}_diff_port_days": dd[top].mean() if top.sum() else np.nan, f"{tag}_diff_other": dd[~top].mean(), f"{tag}_port_minus_other": r_[0], f"{tag}_lo": r_[1], f"{tag}_hi": r_[2], f"{tag}_p_lt0": r_[3],
                            f"{tag}_slope": sl, f"{tag}_slope_se": se})
            out["basis"] = "daily 24-h means; port day = top tercile of daily port share toward the named site's bearing; KSAV wind"
            rows.append(out)
    return pd.DataFrame(rows)

def main():
    from hh_store import read_gz_glob
    d = read_gz_glob("met/aqs_daily/d_*_88101.csv.gz", dtype={"site": str, "param": str})
    k = pd.read_csv("met/ksav_hourly.csv", usecols=["hour", "drct", "ws_ms"])
    series = daily_series(d); ps = port_share(k)
    R, Mn = increments(series, ps); Pp = paired(series, ps)
    R.round(4).to_csv("met/frm_summer_port_increment_v2.csv", index=False); Mn.round(4).to_csv("met/frm_summer_means_v1.csv", index=False); Pp.round(4).to_csv("met/frm_paired_gradient_v2.csv", index=False)
    pd.set_option("display.width", 300)
    print("bearings site->terminal:", {nm: round(bearing(ll, P), 1) for s, (nm, ll, _) in SITE.items()})
    print("\n== SUMMER PORT INCREMENT (top-tercile port days)"); print(R.drop(columns="basis").round(2).to_string(index=False))
    print("\n== PAIRED GRADIENT (first = toward the first site, second = toward the second site)"); print(Pp.drop(columns="basis").round(2).T.to_string())

def selftest():
    r = np.random.default_rng(2); hrs = pd.date_range("2017-01-01", "2019-12-31 23:00", freq="h", tz="UTC")
    k = pd.DataFrame(dict(hour=hrs, drct=r.uniform(0, 360, len(hrs)), ws_ms=r.gamma(2, 1.5, len(hrs))))
    days = pd.date_range("2017-01-01", "2019-12-31", freq="D"); rows = []
    for s, poc, dur in [("0091", 1, "24 HOUR"), ("1002", 3, "24-HR BLK AVG"), ("1002", 1, "24 HOUR"), ("0017", 1, "24 HOUR")]:
        sel = days[::3] if dur == "24 HOUR" else days
        rows.append(pd.DataFrame(dict(site=s, poc=poc, param="88101", duration=dur, date_local=sel.strftime("%Y-%m-%d"), mean=r.gamma(6, 1.4, len(sel)))))
    series = daily_series(pd.concat(rows, ignore_index=True)); ps = port_share(k)
    R, Mn = increments(series, ps); Pp = paired(series, ps)
    assert len(R) >= 4 and R.n_port_days.min() >= 2 and R.port_minus_other.notna().all()
    assert len(Pp) >= 2 and "second_slope" in Pp and Pp.second_slope.notna().any(); print("selftest ok", len(R), len(Pp), len(Mn))

if __name__ == "__main__":
    selftest() if (len(sys.argv) > 1 and sys.argv[1] == "selftest") else main()
