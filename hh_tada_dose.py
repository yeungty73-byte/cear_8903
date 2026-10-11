"""hh_tada_dose.py v0.1.1 -- CEAR CS 8903, 2026-10-11 (chat v1.0.15). Heavy-vehicle dose by month from the Drakewell daily per-direction files.
Question. The air-side record dates a change in Garden City-sector PM at og/la/wv to late autumn 2025 (CHECKPOINT v15) and names ctrl25
(15 Jul-31 Aug 2025) as the anomalous comparator. This script asks what the counted heavy-vehicle dose did over the same months.
Inputs. A folder (or glob) of Drakewell C2 exports. Two file kinds are told apart by their header: station daily files (Site ID, Site Name,
Direction, Statistic = date, Coverage, 24 hourly totals, 24hr Total, F1..F15, speeds) and the site coordinate file (a 'TimsRequest : Sites' title
line, then Site ID, Site Name, Description, Speed Limit, Orientation, Latitude, Longitude). Rows whose Statistic is not a date (the 'Total Count'
summary) are dropped. Weekdays only; Coverage >= 90%. heavy = F8+F9+F10+F11+F12+F13 (FHWA 8-13), summed over directions per day.
Outputs (met/):
  tada_heavy_monthly_v1.csv   station x year-month: weekdays used, heavy per weekday, total per weekday, heavy share.
  tada_heavy_yoy_v1.csv       the same with the ratio to the same calendar month a year earlier.
  tada_class_share_v1.csv     station x calendar quarter: share of F4..F10 within the truck classes F4..F13 -- the device-event audit (a class that
                              moves by > 0.05 between adjacent quarters while the total does not is a classifier change, not traffic).
  tada_heavy_window_v1.csv    station x window contrast on weekdays, mean heavy per weekday with a 2,000-draw day-bootstrap 95% interval:
                              summer (15 Jul-31 Aug) 2024, 2025, 2026 and their ratios; Nov-Feb 2024-25 vs 2025-26 and its ratio.
  tada_station_coords_v1.csv  (when the coordinate file is present) site, description, speed limit, orientation, lat, lon, distance and bearing
                              from the Garden City Terminal point P and from each receptor, and whether the station lies inside that receptor's
                              60-degree Garden City wedge.
Reading rule. A year-on-year ratio is read only at stations whose within-truck class shares are stable across the months compared; 051-0138 and
051-9216 (both camera sites) lose their F8 share (0.13 -> 0.02) from 2025Q4/2026Q1 and their heavy series are not read across that date.
Usage: python hh_tada_dose.py [folder-or-glob]   (default: drakewell/, then .)   |   python hh_tada_dose.py selftest
"""
import glob, os, sys, numpy as np, pandas as pd
CORE = ["051-0107", "051-0649", "051-0129", "051-0138", "051-9216", "051-0700", "051-1113", "051-0334", "029-0103", "029-0189", "179-0018"]
P = (32.1300, -81.1450); HALF = 30.0
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223), "la": (32.090779, -81.130222)}
def bearing(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1]))
    x = np.sin(lo2 - lo1) * np.cos(la2); y = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return (np.degrees(np.arctan2(x, y)) + 360) % 360
def dist_km(a, b):
    la1, lo1, la2, lo2 = map(np.radians, (a[0], a[1], b[0], b[1])); h = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 6371.0 * 2 * np.arcsin(np.sqrt(h))
def angdiff(a, b): return abs((a - b + 180) % 360 - 180)
def expand(arg):
    if os.path.isdir(arg): return sorted(glob.glob(os.path.join(arg, "*.csv")))
    return sorted(glob.glob(arg))
def classify(path):
    with open(path, encoding="utf-8", errors="replace") as fh: head = fh.read(600)
    if "Latitude" in head and "Longitude" in head: return "coords"
    if "Statistic" in head and "Coverage" in head: return "station"
    return "other"
def load_coords(path):
    with open(path, encoding="utf-8", errors="replace") as fh: lines = fh.read().splitlines()
    k = next(i for i, l in enumerate(lines) if l.startswith("Site ID")); import io
    c = pd.read_csv(io.StringIO("\n".join(lines[k:])), dtype=str); c.columns = [x.strip() for x in c.columns]
    c["lat"] = pd.to_numeric(c.Latitude, errors="coerce"); c["lon"] = pd.to_numeric(c.Longitude, errors="coerce"); c = c.dropna(subset=["lat", "lon"])
    out = c[["Site ID", "Site Name", "Description", "Speed Limit", "Orientation", "lat", "lon"]].rename(columns={"Site ID": "site_id", "Site Name": "site", "Description": "description", "Speed Limit": "speed_limit", "Orientation": "orientation"})
    out["dist_P_km"] = [dist_km((a, b), P) for a, b in zip(out.lat, out.lon)]; out["bearing_from_P"] = [bearing(P, (a, b)) for a, b in zip(out.lat, out.lon)]
    for s, xy in SITES.items():
        out[f"dist_{s}_km"] = [dist_km(xy, (a, b)) for a, b in zip(out.lat, out.lon)]; brg = [bearing(xy, (a, b)) for a, b in zip(out.lat, out.lon)]
        out[f"bearing_from_{s}"] = brg; out[f"in_gct_wedge_{s}"] = [angdiff(b_, bearing(xy, P)) <= HALF for b_ in brg]
    return out
def load(files):
    rows, coords = [], None
    for f in files:
        kind = classify(f)
        if kind == "coords": coords = load_coords(f); continue
        if kind != "station": continue
        d = pd.read_csv(f, dtype=str); d.columns = [c.strip() for c in d.columns]
        d = d[d.Statistic.str.match(r"\d{4}-\d{2}-\d{2}", na=False)].copy()
        if not len(d): continue
        d["date"] = pd.to_datetime(d.Statistic); d["site"] = d["Site Name"].str.strip(); d["dir"] = d.Direction.str.strip("[]")
        for c in ["24hr Total"] + [f"F{i}" for i in range(1, 16)]: d[c] = pd.to_numeric(d[c], errors="coerce") if c in d else np.nan
        d["cov"] = pd.to_numeric(d.Coverage.str.rstrip("%"), errors="coerce"); rows.append(d)
    if not rows: sys.exit(f"no Drakewell station daily files among {len(files)} csv(s); check the folder or glob")
    D = pd.concat(rows, ignore_index=True); D["heavy"] = D[[f"F{i}" for i in range(8, 14)]].sum(axis=1, min_count=1)
    D["cls_total"] = D[[f"F{i}" for i in range(1, 16)]].sum(axis=1, min_count=1); D["wd"] = D.date.dt.weekday < 5
    return D, coords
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
def main(arg):
    files = expand(arg); D, coords = load(files); S = daily(D); m, y = monthly(S); cs = class_share(S); w = windows(S); os.makedirs("met", exist_ok=True)
    m.round(4).to_csv("met/tada_heavy_monthly_v1.csv", index=False); y.round(4).to_csv("met/tada_heavy_yoy_v1.csv", index=False)
    cs.to_csv("met/tada_class_share_v1.csv", index=False); w.round(3).to_csv("met/tada_heavy_window_v1.csv", index=False)
    pd.set_option("display.width", 240); pd.set_option("display.max_columns", 40)
    print("files", len(files), "| stations", S.site.nunique(), "| station-weekdays", len(S), "| span", S.date.min().date(), "..", S.date.max().date(), "| coords:", "yes" if coords is not None else "no")
    if coords is not None:
        coords.round(4).to_csv("met/tada_station_coords_v1.csv", index=False)
        print("\n== STATIONS INSIDE A RECEPTOR'S GARDEN CITY WEDGE"); cols = ["site", "description", "dist_P_km"] + [c for c in coords.columns if c.startswith("in_gct_wedge_")]
        print(coords[coords[[c for c in coords.columns if c.startswith("in_gct_wedge_")]].any(axis=1)][cols].round(1).to_string(index=False))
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
    open(os.path.join(td, "sites_GPS_Coord.csv"), "w").write("TimsRequest : Sites,,,,,,\nSite ID,Site Name,Description,Speed Limit,Orientation,Latitude,Longitude\n510107,051-0107,\"Brampton Rd E of Main St\",35.0mph,NE,32.11303,-81.13841\n510138,051-0138,\"I-516 W of SR204 (camera)\",55.0mph,NW,32.033222,-81.127631\n")
    D, coords = load(expand(td)); S = daily(D); m, y = monthly(S); cs = class_share(S); w = windows(S)
    assert coords is not None and len(coords) == 2 and bool(coords.set_index("site").loc["051-0107", "in_gct_wedge_la"]) and not bool(coords.set_index("site").loc["051-0138", "in_gct_wedge_la"]), coords
    r107 = y[(y.site == "051-0107") & (y.ym >= "2025-11") & (y.ym <= "2026-02")].yoy_ratio; assert (abs(r107 - 0.8) < 0.08).all(), r107.tolist()
    assert cs[(cs.site == "051-0138") & (cs.q == "2025Q4")].class_jump_vs_prev_quarter.iloc[0] or cs[(cs.site == "051-0138") & (cs.q == "2026Q1")].class_jump_vs_prev_quarter.iloc[0]
    assert not cs[cs.site == "051-0107"].class_jump_vs_prev_quarter.any()
    w107 = w[w.site == "051-0107"].iloc[0]; assert abs(w107.ratio_nf2526_2425 - 0.8) < 0.06, w107.ratio_nf2526_2425
    print("selftest ok", len(m), len(cs), len(w), "| 0107 nf ratio", round(w107.ratio_nf2526_2425, 3), "| 0138 jump flagged | coords parsed, Brampton inside L&A wedge, 0138 outside")
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest": selftest()
    else: main(sys.argv[1] if len(sys.argv) > 1 else ("drakewell" if os.path.isdir("drakewell") else "."))
