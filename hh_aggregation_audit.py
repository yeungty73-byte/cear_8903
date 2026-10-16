#!/usr/bin/env python
r"""hh_aggregation_audit.py v0.1 (2026-10-16, CEAR v1.0.25) -- the two cells of tab:aggaudit marked `unchecked' and one marked `no'.
A  neutral slice (Fig. fig:neutralslice): (A1) month composition of each X-decile, chi-square of decile x month; (A2) decile means after
   month standardisation (each month weighted by its share of the whole slice); (A3) Delta and beta recomputed with 1-, 3- and 5-day
   circular blocks. Reading fixed before the run (METHOD_NOTES DH): if the standardised decile curve stays within 0.15 ug/m3 of the raw one
   at every decile and the og indicator / wv slope verdicts survive k = 3, Rules 1 and 3 hold; otherwise the figure is redrawn standardised.
B  west-side annual means (Fig. fig:westside): per site-year, valid days in each calendar quarter; flags years that pass `>= 50 days' but
   miss the EPA completeness test (>= 75% of scheduled days in every quarter; for 1-in-3 sampling, >= 23 of 30); the annual mean recomputed
   as the mean of quarterly means. Reading: years whose quarter-balanced mean moves by more than 0.5 ug/m3 are marked in the figure.
Inputs: A uses hh_bridge_neutral_log.build (as hh_fig_neutral_slice --live); B auto-detects a daily AQS PM2.5 file with site, date and value
columns (default aqs_chatham_pm25_2008_2025.csv plus met/aqs_westside_daily*.csv if present).
Outputs: met/hh_aggaudit_neutral_v1.csv, met/hh_aggaudit_neutral_blocks_v1.csv, met/hh_aggaudit_westside_v1.csv.
Usage: python hh_aggregation_audit.py [--part A|B|AB] [--B 400] [--daily FILE]     python hh_aggregation_audit.py --selftest"""
import sys, os, glob, argparse, numpy as np, pandas as pd
TZ = "America/New_York"
def month_standardise(d, xcol, ycol):
    d = d.copy(); d["dec"] = pd.qcut(d[xcol], 10, labels=False, duplicates="drop"); w = d.month.value_counts(normalize=True)
    raw = d.groupby("dec")[ycol].mean(); cell = d.groupby(["dec", "month"])[ycol].mean().unstack()
    std = (cell * w.reindex(cell.columns).values).sum(axis=1) / (cell.notna() * w.reindex(cell.columns).values).sum(axis=1)
    comp = pd.crosstab(d.dec, d.month); from scipy.stats import chi2_contingency
    chi = chi2_contingency(comp.values)[:2]
    return pd.DataFrame(dict(x_median=d.groupby("dec")[xcol].median(), raw=raw, month_std=std, diff=std - raw)), chi
def sector_stats(d, xcol, ycol, q10):
    lo = d[xcol] <= q10; diff = d.loc[~lo, ycol].mean() - d.loc[lo, ycol].mean()
    e = d.loc[~lo]; lx = np.log10(e[xcol].clip(lower=1e-12)); beta = np.polyfit(lx, e[ycol], 1)[0] if lx.std() > 0 else np.nan
    return diff, beta
def block_ci(d, xcol, ycol, q10, k, B, rng):
    days = d.day.values; ud = np.unique(days); idx = {u: np.where(days == u)[0] for u in ud}; out = []
    for _ in range(B):
        sel = np.concatenate([idx[ud[(s + j) % len(ud)]] for s in rng.integers(0, len(ud), -(-len(ud) // k)) for j in range(k)])
        out.append(sector_stats(d.iloc[sel], xcol, ycol, q10))
    a = np.array(out); return np.nanpercentile(a, [2.5, 97.5], axis=0)
def part_a(B):
    import hh_bridge_neutral_log as LG
    class A_: umin = 5.0; z0 = 0.0; B = 400; x0 = 1e-4
    h, xcols, z0k, N, Bst = LG.build(A_()); neu = (h.pg_class == 4) & (h.ws_ms >= 5.0) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    idx = pd.to_datetime(h.index if "hour_utc" not in h else h.hour_utc, utc=True); loc = pd.DatetimeIndex(idx).tz_convert(TZ)
    h = h.assign(month=loc.month, day=loc.normalize().tz_localize(None)); rows, brows = [], []; rng = np.random.default_rng(0)
    for s in Bst.SITES:
        d = h.loc[neu & h[xcols[s]].notna() & h[Bst.EXC[s]].notna(), [xcols[s], Bst.EXC[s], "month", "day"]]
        if len(d) < 200: continue
        tab, (chi2, p) = month_standardise(d, xcols[s], Bst.EXC[s]); tab["site"] = s; tab["chi2_dec_x_month"] = round(chi2, 1); tab["p"] = p; rows.append(tab.reset_index())
        q10 = d[xcols[s]].quantile(0.10); dif, beta = sector_stats(d, xcols[s], Bst.EXC[s], q10)
        for k in (1, 3, 5):
            (dl, bl), (dh, bh) = block_ci(d, xcols[s], Bst.EXC[s], q10, k, B, rng)
            brows.append(dict(site=s, k_days=k, Delta=round(dif, 3), Delta_lo=round(dl, 3), Delta_hi=round(dh, 3), beta=round(beta, 3), beta_lo=round(bl, 3), beta_hi=round(bh, 3)))
    T = pd.concat(rows, ignore_index=True); Bk = pd.DataFrame(brows); T.round(4).to_csv("met/hh_aggaudit_neutral_v1.csv", index=False); Bk.to_csv("met/hh_aggaudit_neutral_blocks_v1.csv", index=False)
    print(T.groupby("site").agg(max_abs_diff=("diff", lambda x: float(np.nanmax(np.abs(x)))), chi2=("chi2_dec_x_month", "first"), p=("p", "first")).round(4).to_string()); print(Bk.to_string(index=False))
def find_daily(path):
    cands = [path] if path else sorted(glob.glob("met/aqs_westside_daily*.csv")) + ["aqs_chatham_pm25_2008_2025.csv"]
    for f in cands:
        if f and os.path.exists(f):
            d = pd.read_csv(f, low_memory=False); cl = {c.lower(): c for c in d.columns}
            dc = next((cl[c] for c in ("date_local", "date", "day", "sample_date") if c in cl), None)
            sc = next((cl[c] for c in ("site_number", "site", "site_id", "aqs_site_id", "local_site_name") if c in cl), None)
            vc = next((cl[c] for c in ("arithmetic_mean", "pm25", "value", "sample_measurement", "daily_mean") if c in cl), None)
            if dc and sc and vc: print("daily file:", f, "columns", dc, sc, vc); return d.rename(columns={dc: "date", sc: "site", vc: "y"})[["date", "site", "y"]]
            print(f, "lacks date/site/value columns:", list(d.columns)[:30])
    sys.exit("no daily PM2.5 file with date, site and value columns; pass --daily FILE")
def quarter_balance(d):
    d = d.copy(); d["date"] = pd.to_datetime(d.date); d = d.dropna(subset=["y"]).groupby(["site", "date"], as_index=False).y.mean()
    d["year"] = d.date.dt.year; d["q"] = d.date.dt.quarter; n = d.groupby(["site", "year", "q"]).y.size().unstack(fill_value=0)
    qm = d.groupby(["site", "year", "q"]).y.mean().unstack(); out = pd.DataFrame(dict(days=n.sum(axis=1), min_q_days=n.min(axis=1)))
    out["annual_mean"] = d.groupby(["site", "year"]).y.mean(); out["quarter_mean"] = qm.mean(axis=1, skipna=False); out["shift"] = out.quarter_mean - out.annual_mean
    out["passes_50"] = out.days >= 50; out["quarter_complete_1in3"] = out.min_q_days >= 23; out["flag"] = out.passes_50 & ~out.quarter_complete_1in3
    return out.reset_index()
def part_b(path):
    Q = quarter_balance(find_daily(path)); Q.round(3).to_csv("met/hh_aggaudit_westside_v1.csv", index=False)
    print(Q[Q.flag | (Q["shift"].abs() > 0.5)].round(3).to_string(index=False)); print("site-years passing 50 days:", int(Q.passes_50.sum()), "of which quarter-incomplete:", int(Q.flag.sum()))
def selftest():
    rng = np.random.default_rng(1); n = 4000; month = rng.integers(1, 13, n); x = np.exp(rng.normal(-6 + 0.3 * (month > 6), 1, n))
    y = 0.5 * (month > 6) + rng.normal(0, 0.3, n); d = pd.DataFrame(dict(x=x, y=y, month=month, day=rng.integers(0, 300, n)))
    tab, (chi2, p) = month_standardise(d, "x", "y"); assert p < 0.01 and tab["diff"].abs().max() > 0.02, tab
    dd = pd.DataFrame(dict(date=pd.date_range("2018-01-01", periods=365 * 2, freq="D").repeat(1), site="a", y=1.0)); dd.loc[dd.date.dt.quarter == 3, "y"] = np.nan; dd.loc[(dd.date.dt.year == 2018) & (dd.date.dt.month == 1), "y"] = 5.0
    Q = quarter_balance(dd); assert Q.flag.all() and Q.quarter_mean.isna().all(), Q
    print("selftest ok: composition confound detected (chi2 %.0f); quarter-incomplete years flagged" % chi2)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", default="AB"); ap.add_argument("--B", type=int, default=400); ap.add_argument("--daily"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest: selftest()
    else:
        os.makedirs("met", exist_ok=True)
        if "A" in a.part: part_a(a.B)
        if "B" in a.part: part_b(a.daily)
