r"""hh_speed_window.py v0.1 -- 2026-10-14 CEAR v1.0.20. The driver's side from data in hand: posted-limit, mean, median and 85th-percentile
speed on the counted streets by window and direction, from the Drakewell dailies (columns 'Mean Speed MPH', 'Median Speed MPH',
'85%ile Speed MPH', '% > Speed Limit', 'Speed Limit MPH', 'S.Dev MPH' per station x direction x day; layout of record, TL header dump 00:03 CDT).
Why: the carrier panel prices the route by time and the counts so far report only volume; the dailies carry the realised speed every day, which
is the quantity a driver experiences and an app's ETA tries to predict. Weekdays only; windows summer24/ctrl25/pre26/post26 as in
hh_night_grid.py; weekly-block bootstrap 95% intervals (B = 2000); post26 - ctrl25 difference with its interval. No model, no attribution.
Outputs: met/hh_speed_window_v1.csv. Usage: python hh_speed_window.py "<dbx_cear>\drakewell\0000*.csv" [stations...]
       python hh_speed_window.py --selftest
"""
import sys, os, glob
import numpy as np, pandas as pd
try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass
WIN = {"summer24": ("2024-07-15", "2024-10-01"), "ctrl25": ("2025-07-15", "2025-10-01"), "pre26": ("2026-04-27", "2026-07-14"), "post26": ("2026-07-15", "2026-10-01")}
NAMES = {"510107": "Brampton Rd E of Main", "510649": "Louisville Rd", "511113": "Grange Rd", "510700": "Jimmy DeLoach Pkwy", "510129": "I-516 W of SR 25 Conn", "510138": "I-516 S of SR 204"}
SP = {"mean": "Mean Speed MPH", "median": "Median Speed MPH", "p85": "85%ile Speed MPH", "over_limit": "% > Speed Limit", "limit": "Speed Limit MPH", "sd": "S.Dev MPH"}
def load(f):
    d = pd.read_csv(f, dtype=str)
    if any(c not in d.columns for c in ["Site ID", "Direction", "Statistic", "24hr Total"] + list(SP.values())): return None
    d = d[d.Statistic.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)].copy(); d["date"] = pd.to_datetime(d.Statistic)
    for c in list(SP.values()) + ["24hr Total"]: d[c] = pd.to_numeric(d[c], errors="coerce")
    d["station"] = d["Site ID"].str[-6:]; d["dir"] = d.Direction.str.strip("[]")
    d = d[(d.date.dt.dayofweek < 5) & (d["24hr Total"] > 0) & d[SP["mean"]].notna() & (d[SP["mean"]] > 0)]
    d["week"] = d.date.dt.isocalendar().week.astype(int) + 100 * d.date.dt.isocalendar().year.astype(int)
    d["win"] = ""
    for k, (a, b) in WIN.items(): d.loc[(d.date >= a) & (d.date <= b), "win"] = k
    return d[d.win != ""]
def block_boot(x, blocks, B=2000, seed=11):
    rng = np.random.default_rng(seed); ub = np.unique(blocks); out = []
    for _ in range(B):
        pick = rng.choice(ub, size=len(ub), replace=True); out.append(np.concatenate([x[blocks == b] for b in pick]).mean())
    return np.array(out)
def main(src, stations, outdir="met"):
    frames = [x for x in (load(f) for f in sorted(glob.glob(src))) if x is not None and len(x)]
    if not frames: raise SystemExit(f"no Drakewell daily files with speed columns match {src!r}")
    D = pd.concat(frames); D = D[D.station.isin(stations)]
    if not len(D): raise SystemExit(f"none of {stations} has weekday speed rows in the design windows")
    rows, draws = [], {}
    for (s, dr, w), g in D.groupby(["station", "dir", "win"]):
        r = dict(station=s, name=NAMES.get(s, s), direction=dr, window=w, days=len(g), weeks=g.week.nunique(), limit_mph=float(g[SP["limit"]].median()))
        for k in ("mean", "median", "p85", "over_limit"):
            bs = block_boot(g[SP[k]].values, g.week.values); draws[(s, dr, w, k)] = bs
            r[k] = round(g[SP[k]].mean(), 2); r[k + "_lo"] = round(float(np.percentile(bs, 2.5)), 2); r[k + "_hi"] = round(float(np.percentile(bs, 97.5)), 2)
        rows.append(r)
    S = pd.DataFrame(rows)
    diff = []
    for (s, dr), g in S.groupby(["station", "direction"]):
        if {"ctrl25", "post26"} <= set(g.window):
            r = dict(station=s, name=NAMES.get(s, s), direction=dr, window="post26-ctrl25", days=int(g.set_index("window").loc["post26", "days"]), weeks=0, limit_mph=float(g.limit_mph.median()))
            for k in ("mean", "median", "p85", "over_limit"):
                a, b = draws[(s, dr, "ctrl25", k)], draws[(s, dr, "post26", k)]; dd = b - a
                r[k] = round(float(dd.mean()), 2); r[k + "_lo"] = round(float(np.percentile(dd, 2.5)), 2); r[k + "_hi"] = round(float(np.percentile(dd, 97.5)), 2)
            diff.append(r)
    S = pd.concat([S, pd.DataFrame(diff)], ignore_index=True)
    os.makedirs(outdir, exist_ok=True); S.to_csv(os.path.join(outdir, "hh_speed_window_v1.csv"), index=False)
    pd.set_option("display.width", 220)
    print(S[S.window.isin(["ctrl25", "post26", "post26-ctrl25"])][["name", "direction", "window", "days", "limit_mph", "mean", "mean_lo", "mean_hi", "p85", "over_limit", "over_limit_lo", "over_limit_hi"]].to_string(index=False))
    return S
def selftest():
    import tempfile
    d = tempfile.mkdtemp(); rng = np.random.default_rng(5)
    cols = ["Site ID", "Site Name", "Direction", "Statistic", "Coverage"] + [f"{h:02d}:00" for h in range(24)] + ["24hr Total", "Invalid"] + [f"F{i}" for i in range(1, 16)] + list(SP.values()) + ["IQR MPH"]
    for sid, m_ctrl, m_post in (("000000510107", 37.0, 33.0), ("000000510649", 36.0, 36.0)):
        rows = []
        for day in pd.date_range("2025-07-01", "2026-10-05", freq="D"):
            m = m_post if day >= pd.Timestamp("2026-07-15") else m_ctrl; mean = rng.normal(m, 1.0)
            rows.append([sid, "x", "[E]", day.strftime("%Y-%m-%d"), "100%"] + [25] * 24 + [600, 0] + [0] * 15 + [round(mean, 1), round(mean + 0.5, 1), round(mean + 8, 1), 60, 60, 35, 8, 11])
        pd.DataFrame(rows, columns=cols).to_csv(os.path.join(d, f"{sid}-051-0107.csv"), index=False)
    S = main(os.path.join(d, "0000*.csv"), ["510107", "510649"], outdir=os.path.join(d, "met"))
    b = S[(S.station == "510107") & (S.window == "post26-ctrl25")].iloc[0]; l = S[(S.station == "510649") & (S.window == "post26-ctrl25")].iloc[0]
    assert b.mean_hi < 0 and abs(b["mean"] + 4) < 0.6, f"Brampton mean speed should fall ~4 mph: {b.to_dict()}"
    assert l.mean_lo < 0 < l.mean_hi, f"Louisville should be null: {l.to_dict()}"
    print("\nselftest passed:", d)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--selftest": selftest(); sys.exit()
    src = a[0] if a else r"C:\Users\TimothyLeung\Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR\drakewell\0000*.csv"
    main(src, a[1:] or ["510107", "510649", "511113", "510700", "510129", "510138"])
