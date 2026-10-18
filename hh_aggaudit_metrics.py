#!/usr/bin/env python
r"""hh_aggaudit_metrics.py v0.1 (2026-10-18, CEAR v1.0.30) -- beside hh_aggregation_audit.py (PM2.5 parts A and B).
Purpose: the admissibility screen the PM2.5 record received (distribution, seasonality, site x season non-separability, quarter-complete
annual means) applied to the two metrics the TeX left undiagnosed: SO2 (AQS 42401, sites 0021 and 1002, met/so2_monthly_0021_1002_v1.csv)
and heavy-vehicle counts (TADA, met/tada_heavy_monthly_v1.csv).
Rules fixed before the run (dr:grade): Pr >= 0.95 supported, <= 0.05 contradicted, else unresolved. A site-year is ANNUAL-ADMISSIBLE only
when each quarter holds >= 2 months (M4). Months with < 15 counted weekdays are excluded from every traffic fit (M6; the analogue of the
50-day rule). Posteriors are flat-prior normal posteriors (Student-t for a mean, Behrens-Fisher by draws for a contrast, conjugate for a
slope); 4000 draws, seed 11.
M1 distribution: skew, excess kurtosis, Shapiro-Wilk on raw and on log(y - min + 0.1); the family with the larger p is reported.
M2 seasonality: cool (Oct-Mar) minus warm (Apr-Sep) monthly mean, Pr(cool > warm).
M3 non-separability: the M2 contrast at one site minus the contrast at another; supported or contradicted in either direction means the
   site x season interaction is present and the series cannot be pooled across sites before seasons are removed.
M4 aggregation admissibility: annual mean against the mean of quarter means; shift; quarter completeness.
M5 SO2 baseline-shift screen: a month is BASELINE-SHIFT when p50 exceeds the site's 90th percentile of p50 and p99 / p50 < 8 (a raised
   floor without episodes is an instrument offset, not a source signal); runs of >= 3 such months are reported.
M6 traffic trend: heavy share on years since 2024-01, Pr(slope > 0). M7 common factor: PC1 share of standardised heavy counts per weekday
   across sites on complete months (Descriptive, no posterior).
Usage: python hh_aggaudit_metrics.py --so2 met/so2_monthly_0021_1002_v1.csv --tada met/tada_heavy_monthly_v1.csv | --selftest
"""
import argparse, os, sys, numpy as np, pandas as pd
from scipy import stats
RNG = np.random.default_rng(11); ND = 4000
def grade(p): return "supported" if p >= .95 else ("contradicted" if p <= .05 else "unresolved")
def tdraws(y):
    y = np.asarray(y, float); n = len(y)
    return None if n < 3 else y.mean() + y.std(ddof=1) / np.sqrt(n) * RNG.standard_t(n - 1, ND)
def m1(y):
    y = np.asarray(y, float); out = dict(n=len(y), skew=stats.skew(y), exkurt=stats.kurtosis(y))
    if len(y) >= 8:
        out["sw_p_raw"] = stats.shapiro(y).pvalue; out["sw_p_log"] = stats.shapiro(np.log(y - y.min() + 0.1)).pvalue
        out["family"] = "log-normal" if out["sw_p_log"] > out["sw_p_raw"] else "normal"
    return out
def season(ym): m = pd.to_datetime(ym).dt.month; return np.where(m.isin([10, 11, 12, 1, 2, 3]), "cool", "warm")
def m2(D, col):
    rows = {}
    for s, g in D.groupby("site"):
        se = season(g.ym); c, w = tdraws(g[col][se == "cool"]), tdraws(g[col][se == "warm"])
        if c is None or w is None: continue
        d = c - w; p = (d > 0).mean()
        rows[s] = dict(site=s, cool_mean=g[col][se == "cool"].mean(), warm_mean=g[col][se == "warm"].mean(), contrast=np.median(d), lo=np.quantile(d, .025), hi=np.quantile(d, .975), Pr_cool_gt_warm=p, verdict=grade(p), _d=d)
    return rows
def m3(rows):
    out = []; ks = list(rows)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            d = rows[ks[i]]["_d"] - rows[ks[j]]["_d"]; p = (d > 0).mean(); v = grade(p)
            out.append(dict(site_a=ks[i], site_b=ks[j], interaction=np.median(d), lo=np.quantile(d, .025), hi=np.quantile(d, .975), Pr_pos=p, nonseparable=v != "unresolved", verdict="INTERACTION-PRESENT" if v != "unresolved" else "no interaction resolved"))
    return pd.DataFrame(out)
def m4(D, col):
    out = []
    for (s, yr), g in D.assign(year=D.ym.str[:4], q=pd.to_datetime(D.ym).dt.quarter).groupby(["site", "year"]):
        qc = g.groupby("q")[col].agg(["mean", "size"]).reindex([1, 2, 3, 4]); ok = bool((qc["size"].fillna(0) >= 2).all())
        out.append(dict(site=s, year=yr, months=len(g), annual_mean=g[col].mean(), quarter_balanced=qc["mean"].mean(), shift=g[col].mean() - qc["mean"].mean(), min_q_months=int(qc["size"].fillna(0).min()), flag="ANNUAL-ADMISSIBLE" if ok else "QUARTER-INCOMPLETE"))
    return pd.DataFrame(out)
def m5(D):
    out = []
    for s, g in D.groupby("site"):
        g = g.sort_values("ym"); thr = g.p50.quantile(.9); ratio = g.p99 / g.p50.where(g.p50 > 0.05, np.nan); hit = ((g.p50 > thr) & (ratio < 8)).values; run = 0
        for k, h in enumerate(hit):
            run = run + 1 if h else 0
            if run >= 3: out.append(dict(site=s, ym=g.ym.iloc[k], p50=g.p50.iloc[k], p99_over_p50=ratio.iloc[k], share_ge_mdl=g.share_ge_mdl.iloc[k], flag="BASELINE-SHIFT"))
    return pd.DataFrame(out)
def m6(D):
    out = []
    for s, g in D.groupby("site"):
        g = g[g.weekdays >= 15]; t = (pd.to_datetime(g.ym) - pd.Timestamp("2024-01-01")).dt.days.values / 365.25; y = g.heavy_share.values
        if len(g) < 12: out.append(dict(site=s, n=len(g), verdict="TOO-THIN")); continue
        X = np.c_[np.ones_like(t), t]; b = np.linalg.lstsq(X, y, rcond=None)[0]; r = y - X @ b; V = (r @ r / (len(y) - 2)) * np.linalg.inv(X.T @ X)
        sl = b[1] + np.sqrt(V[1, 1]) * RNG.standard_t(len(y) - 2, ND); p = (sl > 0).mean()
        out.append(dict(site=s, n=len(g), share_mean=y.mean(), slope_per_year=b[1], lo=np.quantile(sl, .025), hi=np.quantile(sl, .975), Pr_slope_pos=p, verdict=grade(p) + (" (share rising)" if p >= .95 else " (share falling)" if p <= .05 else "")))
    return pd.DataFrame(out)
def m7(D):
    P = D[D.weekdays >= 15].pivot(index="ym", columns="site", values="heavy_per_weekday").dropna()
    if P.shape[0] < 6: return dict(months=int(P.shape[0]), label="TOO-THIN")
    Z = (P - P.mean()) / P.std(ddof=1); ev = np.linalg.eigvalsh(np.cov(Z.values.T))[::-1]; C = Z.corr().values
    return dict(months=int(P.shape[0]), sites=int(P.shape[1]), pc1_share=ev[0] / ev.sum(), mean_pairwise_corr=C[np.triu_indices_from(C, 1)].mean(), label="Descriptive")
def strip(rows): return pd.DataFrame([{k: v for k, v in r.items() if k != "_d"} for r in rows.values()])
def run(so2=None, tada=None, tag="v1", quiet=False):
    pd.set_option("display.width", 220); res = {}; os.makedirs("met", exist_ok=True)
    if so2 is not None:
        D = pd.read_csv(so2, dtype={"site": str}); D["site"] = D.site.str[-4:]
        if "n" in D: D = D[D.n >= 500]
        M1 = pd.DataFrame([dict(site=s, **m1(g["mean"])) for s, g in D.groupby("site")]); R = m2(D, "mean")
        res["so2"] = dict(M1=M1, M2=strip(R), M3=m3(R), M4=m4(D, "mean"), M5=m5(D)); o = res["so2"]
        if not quiet:
            print("SO2 monthly means --", so2, len(D), "site-months"); print("M1 distribution\n" + o["M1"].round(3).to_string(index=False)); print("M2 cool - warm\n" + o["M2"].round(3).to_string(index=False))
            print("M3 site x season\n" + o["M3"].round(3).to_string(index=False)); adm = o["M4"].flag == "ANNUAL-ADMISSIBLE"
            print("M4 site-years %d, ANNUAL-ADMISSIBLE %d, QUARTER-INCOMPLETE %d; max |shift| among admissible %.3f" % (len(o["M4"]), adm.sum(), (~adm).sum(), o["M4"][adm]["shift"].abs().max()))
            print(o["M4"][~adm].round(3).to_string(index=False)); print("M5 baseline shift\n" + (o["M5"].round(3).to_string(index=False) if len(o["M5"]) else "none"))
        for k, v in o.items(): v.to_csv(f"met/hh_aggaudit_so2_{k}_{tag}.csv", index=False)
    if tada is not None:
        D = pd.read_csv(tada, dtype={"site": str}); F = D[D.weekdays >= 15]
        M1 = pd.DataFrame([dict(site=s, **m1(g.heavy_per_weekday)) for s, g in F.groupby("site")]); R = m2(F, "heavy_per_weekday"); M7 = m7(D)
        res["tada"] = dict(M1=M1, M2=strip(R), M3=m3(R), M4=m4(F, "heavy_per_weekday"), M6=m6(D), M7=pd.DataFrame([M7])); o = res["tada"]
        if not quiet:
            print("\nTADA heavy per weekday --", tada, len(D), "site-months,", int((D.weekdays < 15).sum()), "excluded (< 15 weekdays)")
            print("M1 distribution\n" + o["M1"].round(3).to_string(index=False)); print("M2 cool - warm\n" + o["M2"].round(3).to_string(index=False))
            print("M3 site x season: %d pairs, INTERACTION-PRESENT %d" % (len(o["M3"]), int(o["M3"].nonseparable.sum()))); print(o["M3"][o["M3"].nonseparable].round(3).to_string(index=False))
            print("M4 site-years %d, ANNUAL-ADMISSIBLE %d" % (len(o["M4"]), int((o["M4"].flag == "ANNUAL-ADMISSIBLE").sum()))); print("M6 heavy-share trend\n" + o["M6"].round(4).to_string(index=False)); print("M7 common factor\n" + o["M7"].round(3).to_string(index=False))
        for k, v in o.items(): v.to_csv(f"met/hh_aggaudit_tada_{k}_{tag}.csv", index=False)
    return res
def selftest():
    import tempfile; d = tempfile.mkdtemp(); cwd = os.getcwd(); os.chdir(d)
    rng = np.random.default_rng(3); ym = pd.period_range("2017-01", "2020-12", freq="M").astype(str); m = pd.to_datetime(ym).month; cool = np.isin(m, [10, 11, 12, 1, 2, 3]).astype(float)
    a = 1 + 1.5 * cool + rng.normal(0, .3, len(ym)); b = 1 + rng.normal(0, .3, len(ym)); p50a = np.where((ym >= "2019-06") & (ym <= "2019-10"), 2.5, 0.5)
    S = pd.concat([pd.DataFrame(dict(site="0001", ym=ym, n=720, mean=a, p50=p50a, p99=p50a * 4, share_ge_mdl=.1)), pd.DataFrame(dict(site="0002", ym=ym, n=720, mean=b, p50=.5, p99=10, share_ge_mdl=.1))])
    S = S[~((S.site == "0002") & (S.ym.str[:4] == "2020") & (S.ym.str[5:] >= "07"))]; S.to_csv("s.csv", index=False)
    ym2 = pd.period_range("2024-01", "2026-09", freq="M").astype(str); t = np.arange(len(ym2)) / 12
    T = pd.concat([pd.DataFrame(dict(site="X", ym=ym2, weekdays=22, heavy_per_weekday=1000 + rng.normal(0, 30, len(ym2)), heavy_share=.2 + .03 * t + rng.normal(0, .004, len(ym2)))),
                   pd.DataFrame(dict(site="Y", ym=ym2, weekdays=np.where(np.arange(len(ym2)) % 9 == 0, 5, 22), heavy_per_weekday=500 + rng.normal(0, 20, len(ym2)), heavy_share=.1 + rng.normal(0, .004, len(ym2))))]); T.to_csv("t.csv", index=False)
    r = run("s.csv", "t.csv", quiet=True); so, ta = r["so2"], r["tada"]; v = so["M2"].set_index("site").verdict
    assert v["0001"] == "supported" and v["0002"] == "unresolved"; assert so["M3"].nonseparable.all()
    assert (so["M4"].query("site=='0002' and year=='2020'").flag == "QUARTER-INCOMPLETE").all() and so["M4"].query("site=='0001'").flag.eq("ANNUAL-ADMISSIBLE").all()
    assert set(so["M5"].site) == {"0001"} and so["M5"].ym.min() == "2019-08"
    M6 = ta["M6"].set_index("site"); assert M6.loc["X", "verdict"].startswith("supported") and M6.loc["Y", "verdict"] == "unresolved" and M6.loc["Y", "n"] == len(ym2) - 4
    os.chdir(cwd); print("selftest ok: planted cool-season excess supported, flat site unresolved, interaction present, quarter-incomplete year flagged, planted offset run flagged from its third month, planted share trend supported, thin months excluded")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--so2"); ap.add_argument("--tada"); ap.add_argument("--tag", default="v1"); a = ap.parse_args(); run(a.so2, a.tada, a.tag)
