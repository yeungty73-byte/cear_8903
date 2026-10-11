"""hh_tada_dose.py v0.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.15). Heavy-vehicle dose by month from the Drakewell daily per-direction files.
Question. The air-side record dates a change in Garden City-sector PM at og/la/wv to late autumn 2025 (CHECKPOINT v15) and names ctrl25
(15 Jul-31 Aug 2025) as the anomalous comparator. This script asks what the counted heavy-vehicle dose did over the same months.
Inputs. Drakewell C2 daily exports, one CSV per station (Site ID, Site Name, Direction, Statistic = date, Coverage, 24 hourly totals,
24hr Total, F1..F15, speeds). Rows whose Statistic is not a date (the 'Total Count' summary) are dropped. Weekdays only; Coverage >= 90%.
heavy = F8+F9+F10+F11+F12+F13 (FHWA 8-13), summed over directions per day.
Outputs (met/):
  tada_heavy_monthly_v1.csv   station x year-month: weekdays used, heavy per weekday, total per weekday, heavy share.
  tada_heavy_yoy_v1.csv       the same with the ratio to the same calendar month a year earlier.
  tada_class_share_v1.csv     station x calendar quarter: share of F4..F10 within the truck classes F4..F13 -- the device-event audit (a class that
                              moves by > 0.05 between adjacent quarters while the total does not is a classifier change, not traffic).
  tada_heavy_window_v1.csv    station x window contrast on weekdays, mean heavy per weekday with a 2,000-draw day-bootstrap 95% interval:
                              summer (15 Jul-31 Aug) 2024, 2025, 2026 and their ratios; Nov-Feb 2024-25 vs 2025-26 and its ratio.
Reading rule. A year-on-year ratio is read only at stations whose class shares are stable across the months compared; 051-0138 and 051-9216
fail that test from December 2025 (F8 share 0.11 -> 0.02, F5 up by the same amount) and their heavy series are not read across that date.
Usage: python hh_tada_dose.py [glob]   (default: drakewell/*.csv, then ./0000*.csv)   |   python hh_tada_dose.py selftest
"""
import glob, os, sys, numpy as np, pandas as pd
CORE = ["051-0107", "051-0649", "051-0129", "051-0138", "051-9216", "051-0700", "051-1113", "051-0334", "029-0103", "029-0189", "179-0018"]
def load(pattern):
    rows = []
    for f in sorted(glob.glob(pattern)):
        d = pd.read_csv(f, dtype=str); d.columns = [c.strip() for c in d.columns]
        if "Statistic" not in d: continue
        d = d[d.Statistic.str.match(r"\d{4}-\d{2}-\d{2}", na=False)].copy()
        if not len(d): continue
        d["date"] = pd.to_datetime(d.Statistic); d["site"] = d["Site Name"].str.strip(); d["dir"] = d.Direction.str.strip("[]")
        for c in ["24hr Total"] + [f"F{i}" for i in range(1, 16)]: d[c] = pd.to_numeric(d[c], errors="coerce") if c in d else np.nan
        d["cov"] = pd.to_numeric(d.Coverage.str.rstrip("%"), errors="coerce"); rows.append(d)
    D = pd.concat(rows, ignore_index=True); D["heavy"] = D[[f"F{i}" for i in range(8, 14)]].sum(axis=1, min_count=1)
    D["cls_total"] = D[[f"F{i}" for i in range(1, 16)]].sum(axis=1, min_count=1); D["wd"] = D.date.dt.weekday < 5
    return D
def daily(D):
    W = D[D.wd & (D["cov"] >= 90) & D.cls_total.notna()]
    return W.groupby(["site", "date"]).agg(heavy=("heavy", "sum"), total=("24hr Total", "sum"), **{f"F{i}": (f"F{i}", "sum") for i in range(1, 16)}).reset_index()
def monthly(S):
    S = S.assign(ym=S.date.dt.to_period("M").astype(str))
    m = S.groupby(["site", "ym"]).agg(weekdays=("date", "nunique"), heavy=("heavy", "sum"), total=("total", "sum")).reset_index()
    m["heavy_per_weekday"] = m.heavy / m.weekdays; m["total_per_weekday"] = m.total / m.weekdays; m["heavy_share"] = m.heavy / m.total
    m["prev"] = (pd.PeriodIndex(m.ym, freq="M") - 12).astype(str)
    y = m.merge(m[["site", "ym", "heavy_per_weekday", "weekdays"]].rename(columns={"ym": "prev", "heavy_per_weekday": "heavy_prev", "weekdays": "weekdays_prev"}), on=["site", "prev"], how="left")
    y["yoy_ratio"] = y.heavy_per_weekday / y.heavy_prev
    return m.drop(columns="prev"), y.drop(columns="prev")
def class_share(S):
    S = S.assign(q=S.date.dt.to_period("Q").astype(str)); g = S.groupby(["site", "q"])[[f"F{i}" for i in range(1, 16)]].sum()
    trk = g[[f"F{i}" for i in range(4, 14)]]; sh = trk.div(trk.sum(axis=1), axis=0)[[f"F{i}" for i in range(4, 11)]].round(4)
    sh["truck_per_weekday"] = trk.sum(axis=1) / S.groupby(["site", "q"]).date.nunique(); sh["n_weekdays"] = S.groupby(["site", "q"]).date.nunique()
    sh = sh.reset_index(); flag = []
    for s, d in sh.groupby("site"):
        d = d.sort_values("q"); jump = (d[[f"F{i}" for i in range(4, 11)]].diff().abs() > 0.05).any(axis=1); flag.extend(zip(d.index, jump))
    sh["class_jump_vs_prev_quarter"] = pd.Series(dict(flag)).reindex(sh.index).fillna(False).values
    return sh
def boot_mean(x, B=2000, seed=8905):
    x = np.asarray(x, float); r = np.random.default_rng(seed)
    if len(x) < 5: return (np.nan, np.nan)
    bm = r.choice(x, (B, len(x))).mean(axis=1); return (float(np.quantile(bm, .025)), float(np.quantile(bm, .975)))
def windows(S):
    def win(s, a, b): return S[(S.site == s) & (S.date >= a) & (S.date <= b)].heavy
    out = []
    for s in sorted(S.site.unique()):
        row = dict(site=s)
        for yr in (2024, 2025, 2026):
            x = win(s, f"{yr}-07-15", f"{yr}-08-31"); lo, hi = boot_mean(x); row.update({f"summer{yr}_n": len(x), f"summer{yr}_mean": x.mean() if len(x) else np.nan, f"summer{yr}_lo": lo, f"summer{yr}_hi": hi})
        for lab, a, b in (("nf2425", "2024-11-01", "2025-02-28"), ("nf2526", "2025-11-01", "2026-02-28")):
            x = win(s, a, b); lo, hi = boot_mean(x); row.update({f"{lab}_n": len(x), f"{lab}_mean": x.mean() if len(x) else np.nan, f"{lab}_lo": lo, f"{lab}_hi": hi})
        row["ratio_summer25_24"] = row["summer2025_mean"] / row["summer2024_mean"]; row["ratio_summer26_25"] = row["summer2026_mean"] / row["summer2025_mean"]
        row["ratio_summer26_24"] = row["summer2026_mean"] / row["summer2024_mean"]; row["ratio_nf2526_2425"] = row["nf2526_mean"] / row["nf2425_mean"]; out.append(row)
    return pd.DataFrame(out)
def main(pattern):
    D = load(pattern); S = daily(D); m, y = monthly(S); cs = class_share(S); w = windows(S); os.makedirs("met", exist_ok=True)
    m.round(4).to_csv("met/tada_heavy_monthly_v1.csv", index=False); y.round(4).to_csv("met/tada_heavy_yoy_v1.csv", index=False)
    cs.to_csv("met/tada_class_share_v1.csv", index=False); w.round(3).to_csv("met/tada_heavy_window_v1.csv", index=False)
    pd.set_option("display.width", 240); pd.set_option("display.max_columns", 40)
    print("stations", S.site.nunique(), "| station-weekdays", len(S), "| span", S.date.min().date(), "..", S.date.max().date())
    core = [c for c in CORE if c in set(y.site)]
    print("\n== HEAVY PER WEEKDAY, year-on-year ratio (core stations)"); print(y[y.site.isin(core)].pivot(index="ym", columns="site", values="yoy_ratio").loc["2025-06":].round(2).to_string())
    print("\n== CLASS-SHARE JUMPS (> 0.05 between adjacent quarters)"); print(cs[cs.class_jump_vs_prev_quarter & (cs.n_weekdays >= 20)][["site", "q", "F4", "F5", "F6", "F8", "F9", "truck_per_weekday"]].to_string(index=False))
    print("\n== WINDOWS (core)"); print(w[w.site.isin(core)][["site", "summer2024_mean", "summer2025_mean", "summer2026_mean", "ratio_summer25_24", "ratio_summer26_25", "nf2425_mean", "nf2526_mean", "ratio_nf2526_2425"]].round(2).to_string(index=False))
def selftest():
    import tempfile; td = tempfile.mkdtemp(); r = np.random.default_rng(1); dates = pd.date_range("2024-01-01", "2026-10-05", freq="D")
    for sid, name, base, step in (("000000510107", "051-0107", 120, 0.8), ("000000510138", "051-0138", 300, 1.0)):
        rows = []
        for dr in ("E", "W"):
            for dt in dates:
                h = base * (0.5 if dt.weekday() >= 5 else 1) * (step if dt >= pd.Timestamp("2025-11-01") else 1)
                f = {f"F{i}": 0 for i in range(1, 16)}; f["F2"] = int(r.poisson(h * 6)); f["F3"] = int(r.poisson(h * 2)); f["F9"] = int(r.poisson(h)); f["F8"] = int(r.poisson(h * 0.8))
                if name == "051-0138" and dt >= pd.Timestamp("2025-12-01"): f["F5"] += f["F8"]; f["F8"] = 0
                tot = sum(f.values()); rows.append(dict(**{"Site ID": sid, "Site Name": name, "Direction": f"[{dr}]", "Statistic": dt.strftime("%Y-%m-%d"), "Coverage": "100%", "24hr Total": tot}, **f))
        pd.DataFrame(rows).to_csv(os.path.join(td, f"{sid}-{name}.csv"), index=False)
    D = load(os.path.join(td, "*.csv")); S = daily(D); m, y = monthly(S); cs = class_share(S); w = windows(S)
    r107 = y[(y.site == "051-0107") & (y.ym >= "2025-11") & (y.ym <= "2026-02")].yoy_ratio; assert (abs(r107 - 0.8) < 0.08).all(), r107.tolist()
    assert cs[(cs.site == "051-0138") & (cs.q == "2025Q4")].class_jump_vs_prev_quarter.iloc[0] or cs[(cs.site == "051-0138") & (cs.q == "2026Q1")].class_jump_vs_prev_quarter.iloc[0]
    assert not cs[cs.site == "051-0107"].class_jump_vs_prev_quarter.any()
    w107 = w[w.site == "051-0107"].iloc[0]; assert abs(w107.ratio_nf2526_2425 - 0.8) < 0.06, w107.ratio_nf2526_2425
    print("selftest ok", len(m), len(cs), len(w), "| 0107 nf ratio", round(w107.ratio_nf2526_2425, 3), "| 0138 jump flagged")
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest": selftest()
    else:
        pat = sys.argv[1] if len(sys.argv) > 1 else ("drakewell/*.csv" if glob.glob("drakewell/*.csv") else "0000*.csv"); main(pat)
