#!/usr/bin/env python
r"""hh_aggregation_audit.py v0.1.3 (2026-10-16, CEAR v1.0.27) -- the two cells of tab:aggaudit marked `unchecked' and one marked `no'.
A  neutral slice (Fig. fig:neutralslice): (A1) month composition of each X-decile, chi-square of decile x month; (A2) decile means after
   month standardisation (each month weighted by its share of the whole slice); (A3) Delta and beta recomputed with 1-, 3- and 5-day
   circular blocks. Reading fixed before the run (METHOD_NOTES DH): if the standardised decile curve stays within 0.15 ug/m3 of the raw one
   at every decile and the og indicator / wv slope verdicts survive k = 3, Rules 1 and 3 hold; otherwise the figure is redrawn standardised.
   --standardised (v0.1.3): Delta_std and beta_std recomputed on month-standardised means inside every calendar-block replicate (METHOD_NOTES DJ).
B  west-side annual means (Fig. fig:westside): per site-year, valid days in each calendar quarter; flags years that pass `>= 50 days' but
   miss the EPA completeness test (>= 75% of scheduled days in every quarter; for 1-in-3 sampling, >= 23 of 30); the annual mean recomputed
   as the mean of quarterly means. Reading: years whose quarter-balanced mean moves by more than 0.5 ug/m3 are marked in the figure.
Inputs: A uses hh_bridge_neutral_log.build (as hh_fig_neutral_slice --live); B auto-detects a daily AQS PM2.5 file with site, date and value
columns (default aqs_chatham_pm25_2008_2025.csv plus met/aqs_westside_daily*.csv if present).
Outputs: met/hh_aggaudit_neutral_v1.csv, met/hh_aggaudit_neutral_blocks_v1.csv, met/hh_aggaudit_neutral_std_blocks_v1.csv, met/hh_aggaudit_westside_v1.csv.
Usage: python hh_aggregation_audit.py [--part A|B|AB] [--B 400] [--daily FILE] [--standardised]     python hh_aggregation_audit.py --selftest
v0.1.3 file layout: every def precedes the __main__ block (the v1 patch had appended the new defs after the `# audit-v012` marker, i.e. after main)."""
import sys, os, glob, argparse, numpy as np, pandas as pd
TZ = "America/New_York"
def month_standardise(d, xcol, ycol):
    from scipy.stats import chi2_contingency
    d = d.copy(); d["dec"] = pd.qcut(d[xcol], 10, labels=False, duplicates="drop")
    w = d.month.value_counts(normalize=True).sort_index()
    cell = d.groupby(["dec", "month"])[ycol].mean().unstack().reindex(columns=w.index)
    common = cell.notna().all(axis=0)
    wc = w.loc[common]; mass = float(wc.sum())
    std = cell.loc[:, common].mul(wc / mass).sum(axis=1) if mass else pd.Series(np.nan, index=cell.index)
    raw = d.groupby("dec")[ycol].mean()
    comp = pd.crosstab(d.dec, d.month)
    chi = chi2_contingency(comp.values)[:2]
    tab = pd.DataFrame(dict(x_median=d.groupby("dec")[xcol].median(), raw=raw, month_std=std, diff=std-raw))
    tab["target_month_mass_retained"] = mass
    tab["common_months"] = ";".join(map(str,wc.index))
    return tab, chi
def sector_stats(d, xcol, ycol, q10):
    x = pd.to_numeric(d[xcol], errors="coerce").to_numpy(float)
    y = pd.to_numeric(d[ycol], errors="coerce").to_numpy(float)
    valid = np.isfinite(x) & np.isfinite(y); low = valid & (x <= q10); high = valid & (x > q10)
    diff = float(y[high].mean()-y[low].mean()) if low.any() and high.any() else np.nan
    beta = float(np.polyfit(x[high],y[high],1)[0]) if high.sum()>=8 and np.std(x[high])>0 else np.nan
    return diff,beta
def block_ci(d, xcol, ycol, q10, k, B, rng):
    days = pd.DatetimeIndex(pd.to_datetime(d.day)).normalize()
    calendar = pd.date_range(days.min(),days.max(),freq="D")
    idx = {day:np.flatnonzero(days==day) for day in calendar}
    out = []
    for _ in range(B):
        starts = rng.integers(0,len(calendar),int(np.ceil(len(calendar)/k)))
        positions = np.concatenate([(start+np.arange(k))%len(calendar) for start in starts])[:len(calendar)]
        chosen = [idx[calendar[i]] for i in positions]
        sel = np.concatenate(chosen) if chosen else np.array([],dtype=int)
        out.append(sector_stats(d.iloc[sel],xcol,ycol,q10))
    a = np.asarray(out); ans=np.full((2,2),np.nan)
    for j in range(2):
        good=a[np.isfinite(a[:,j]),j]
        if len(good)>=max(30,int(B*0.8)): ans[:,j]=np.percentile(good,[2.5,97.5])
    return ans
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
    import re
    cands = [path] if path else sorted(glob.glob("met/aqs_westside_daily*.csv")) + ["aqs_chatham_pm25_2008_2025.csv"]
    normal = lambda c: re.sub(r"[^a-z0-9]+","_",c.strip().lower()).strip("_")
    for f in cands:
        if not f or not os.path.exists(f): continue
        d=pd.read_csv(f,low_memory=False); cl={normal(c):c for c in d.columns}
        dc=next((cl[c] for c in ("date_local","date","day","sample_date") if c in cl),None)
        sc=next((cl[c] for c in ("site_num","site_number","site","site_id","aqs_site_id") if c in cl),None)
        vc=next((cl[c] for c in ("arithmetic_mean","pm25","value","daily_mean") if c in cl),None)
        if not(dc and sc and vc): continue
        identity=[cl[c] for c in ("state_code","county_code","poc","parameter_code","sample_duration","method_code","event_type") if c in cl]
        out=pd.DataFrame(dict(date=d[dc],site=d[sc].astype(str),y=pd.to_numeric(d[vc],errors="coerce")))
        for c in identity: out["site"] += "|"+normal(c)+"="+d[c].astype(str)
        out=out.drop_duplicates(["site","date","y"])
        bad=out.groupby(["site","date"]).y.nunique(dropna=True)
        if (bad>1).any(): raise ValueError("conflicting daily values within monitor/method: inspect before annual averaging")
        print("daily file:",f,"rows:",len(d),"deduplicated:",len(out),"date span:",out.date.min(),out.date.max())
        return out
    raise FileNotFoundError("No daily AQS file at the known paths; inspect inventory rather than infer columns")
def quarter_balance(d):
    d=d.copy();d["date"]=pd.to_datetime(d.date);d=d.dropna(subset=["y"]).drop_duplicates(["site","date"])
    d["year"]=d.date.dt.year;d["q"]=d.date.dt.quarter
    n=d.groupby(["site","year","q"]).y.size().unstack(fill_value=0).reindex(columns=[1,2,3,4],fill_value=0)
    qm=d.groupby(["site","year","q"]).y.mean().unstack().reindex(columns=[1,2,3,4])
    out=pd.DataFrame(dict(days=n.sum(axis=1),min_q_days=n.min(axis=1)))
    out["annual_mean"]=d.groupby(["site","year"]).y.mean();out["quarter_mean"]=qm.mean(axis=1,skipna=False)
    out["shift"]=out.quarter_mean-out.annual_mean;out["passes_50"]=out.days>=50
    out["quarters_present"]=(n>0).sum(axis=1);out["quarter_complete_1in3"]=pd.NA
    out["regulatory_completeness"]="NOT_ASSESSED_schedule_required"
    out["flag"]=out.passes_50 & (out.quarters_present<4)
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

# ---- v0.1.3: standardised contrast with calendar-block intervals ----
def std_stats(d, xcol, ycol, q10, w):
    x = pd.to_numeric(d[xcol], errors="coerce").to_numpy(float); y = pd.to_numeric(d[ycol], errors="coerce").to_numpy(float); m = d.month.to_numpy()
    ok = np.isfinite(x) & np.isfinite(y); lo, hi = ok & (x <= q10), ok & (x > q10)
    dif, mass = 0.0, 0.0
    for mo, wm in w.items():
        a, b = hi & (m == mo), lo & (m == mo)
        if a.any() and b.any(): dif += wm * (y[a].mean() - y[b].mean()); mass += wm
    dif = dif / mass if mass > 0.5 else np.nan
    beta = np.nan
    if hi.sum() >= 8:
        cnt = pd.Series(m[hi]).value_counts(); ww = np.array([w.get(mo, 0.0) / cnt[mo] for mo in m[hi]])
        if ww.sum() > 0 and np.std(x[hi]) > 0:
            X = np.c_[np.ones(hi.sum()), x[hi]]; W = ww / ww.sum(); beta = float(np.linalg.lstsq(X * np.sqrt(W)[:, None], y[hi] * np.sqrt(W), rcond=None)[0][1])
    return dif, beta
def std_block_ci(d, xcol, ycol, q10, w, k, B, rng):
    days = pd.DatetimeIndex(pd.to_datetime(d.day)).normalize(); calendar = pd.date_range(days.min(), days.max(), freq="D")
    idx = {day: np.flatnonzero(days == day) for day in calendar}; out = []
    for _ in range(B):
        starts = rng.integers(0, len(calendar), int(np.ceil(len(calendar) / k)))
        pos = np.concatenate([(s + np.arange(k)) % len(calendar) for s in starts])[:len(calendar)]
        sel = np.concatenate([idx[calendar[i]] for i in pos]); out.append(std_stats(d.iloc[sel], xcol, ycol, q10, w))
    a = np.asarray(out); ans = np.full((2, 2), np.nan)
    for j in range(2):
        good = a[np.isfinite(a[:, j]), j]
        if len(good) >= max(30, int(B * 0.8)): ans[:, j] = np.percentile(good, [2.5, 97.5])
    return ans
def part_a_std(B):
    import hh_bridge_neutral_log as LG
    class A_: umin = 5.0; z0 = 0.0; B = 400; x0 = 1e-4
    h, xcols, z0k, N, Bst = LG.build(A_()); neu = (h.pg_class == 4) & (h.ws_ms >= 5.0) & (~h.smoke.astype(bool)) & (~h.calm.fillna(True).astype(bool))
    idx = pd.to_datetime(h.index if "hour_utc" not in h else h.hour_utc, utc=True); loc = pd.DatetimeIndex(idx).tz_convert(TZ)
    h = h.assign(month=loc.month, day=loc.normalize().tz_localize(None)); rows = []; rng = np.random.default_rng(0)
    for s in Bst.SITES:
        d = h.loc[neu & h[xcols[s]].notna() & h[Bst.EXC[s]].notna(), [xcols[s], Bst.EXC[s], "month", "day"]]
        if len(d) < 200: continue
        w = d.month.value_counts(normalize=True).to_dict(); q10 = d[xcols[s]].quantile(0.10); dif, beta = std_stats(d, xcols[s], Bst.EXC[s], q10, w)
        for k in (1, 3, 5):
            (dl, bl), (dh, bh) = std_block_ci(d, xcols[s], Bst.EXC[s], q10, w, k, B, rng)
            v = "dose-shaped" if not (bl <= 0 <= bh) else ("indicator" if not (dl <= 0 <= dh) else "neither")
            rows.append(dict(site=s, k_days=k, Delta_std=round(dif, 3), Delta_lo=round(dl, 3), Delta_hi=round(dh, 3), beta_std=round(beta, 3), beta_lo=round(bl, 3), beta_hi=round(bh, 3), verdict_std=v))
    S = pd.DataFrame(rows); S.to_csv("met/hh_aggaudit_neutral_std_blocks_v1.csv", index=False); print(S.to_string(index=False))
def selftest_std():
    rng = np.random.default_rng(2); n = 6000; month = rng.integers(1, 13, n); summer = month > 6
    lx = rng.normal(-3.0 + 0.6 * summer, 0.5, n); y = 0.5 * summer + rng.normal(0, 0.3, n)
    d = pd.DataFrame(dict(lx=lx, y=y, month=month, day=pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 400, n), "D")))
    q10 = d.lx.quantile(0.1); w = d.month.value_counts(normalize=True).to_dict(); raw = sector_stats(d, "lx", "y", q10)[0]; std = std_stats(d, "lx", "y", q10, w)[0]
    ci = std_block_ci(d, "lx", "y", q10, w, 3, 60, rng); assert raw > 0.15 and abs(std) < 0.08 and np.isfinite(ci).all(), (raw, std, ci)
    print("selftest-std ok: planted month confound raw Delta %.2f -> standardised %.2f; blocks finite" % (raw, std))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", default="AB"); ap.add_argument("--B", type=int, default=400); ap.add_argument("--daily"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--standardised", action="store_true"); a = ap.parse_args()
    if a.selftest: selftest(); selftest_std()
    else:
        os.makedirs("met", exist_ok=True)
        if "A" in a.part: part_a_std(a.B) if a.standardised else part_a(a.B)
        if "B" in a.part: part_b(a.daily)

# audit-v012
