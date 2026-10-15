r"""hh_tada_season.py v0.2 (ar1 interval columns) -- 2026-10-12 CEAR v1.0.18. Weekday FHWA 8-13 heavy count per day by comparison season at every Drakewell
station, from the daily per-direction files (000000<station>-<county>-<site>[-n].csv). The raw layer is not in the repository; its folder
of record is  Dropbox\Tim L's audio-textbooks!\COMP\data science\research\CS8903_CEAR\drakewell  and is passed as the argument.
Seasons: summer24 / ctrl25 / post26 = 15 Jul..31 Aug of 2024/2025/2026; win2425 / win2526 = Dec..Feb. Weekly-block bootstrap (2000 reps,
seed 8905) for ctrl25 and post26; ratios to summer 2024 and winter-to-winter; description and all-four-receptor Garden City wedge flag
joined from met/tada_station_coords_v1.csv. Reproduces hh_tada_dose.py (510649 233/355/293; 510107 289/218/268).
Output met/tada_heavy_season_v1.csv (feeds tab:heavydose).  (Docstring is a raw string: Windows paths carry backslashes.)
"""
import sys, os, glob, numpy as np, pandas as pd
from hh_ar1_interval import ar1_ci  # v0.2: interval of record beside the weekly-block one
W = {"summer24": ("2024-07-15", "2024-08-31"), "ctrl25": ("2025-07-15", "2025-08-31"), "post26": ("2026-07-15", "2026-08-31"),
     "win2425": ("2024-12-01", "2025-02-28"), "win2526": ("2025-12-01", "2026-02-28")}
def load_daily(f):
    d = pd.read_csv(f)
    if "F1" not in d.columns or "Statistic" not in d.columns: return None
    d = d[d.Statistic.astype(str).str.match(r"\d{4}-\d{2}-\d{2}")].copy(); d["date"] = pd.to_datetime(d.Statistic)
    for c in [f"F{i}" for i in range(8, 14)]: d[c] = pd.to_numeric(d[c], errors="coerce")
    d["heavy"] = d[[f"F{i}" for i in range(8, 14)]].sum(1); g = d.groupby("date").heavy.sum(); return g[g.index.dayofweek < 5]
def boot(x, rng, B=2000):
    if len(x) < 5: return (np.nan, np.nan)
    blocks = [np.array(v) for v in pd.Series(x.values, index=x.index).groupby(x.index.to_period("W")).apply(list)]
    ms = [np.concatenate([blocks[i] for i in rng.integers(0, len(blocks), len(blocks))]).mean() for _ in range(B)]
    return tuple(np.percentile(ms, [2.5, 97.5]).round(0))
def main(folder):
    files = sorted(glob.glob(os.path.join(folder, "0000*.csv")))
    if not files: sys.exit(f"no Drakewell daily files (0000*.csv) under {folder!r}")
    rng = np.random.default_rng(8905); rows = []
    for f in files:
        g = load_daily(f)
        if g is None or len(g) < 10: continue
        r = {"station": os.path.basename(f)[6:12]}
        for w, (a, b) in W.items():
            x = g.loc[a:b]; r[w] = round(x.mean(), 0) if len(x) >= 5 else np.nan; r[w + "_n"] = len(x)
            if w in ("ctrl25", "post26"): r[w + "_lo"], r[w + "_hi"] = boot(x, rng); r[w + "_ar1lo"], r[w + "_ar1hi"] = (tuple(round(v, 0) for v in ar1_ci(x.values)) if len(x) >= 5 else (np.nan, np.nan))
        r["ctrl25_over_24"] = round(r["ctrl25"] / r["summer24"], 2) if r.get("summer24") else np.nan
        r["post26_over_24"] = round(r["post26"] / r["summer24"], 2) if r.get("summer24") else np.nan
        r["win2526_over_2425"] = round(r["win2526"] / r["win2425"], 2) if r.get("win2425") else np.nan
        rows.append(r)
    out = pd.DataFrame(rows).sort_values("station"); cp = "met/tada_station_coords_v1.csv"
    if os.path.exists(cp):
        c = pd.read_csv(cp, comment="#"); c["site_id"] = c.site_id.astype(str).str.zfill(6)
        c["in_gct_wedge_all4"] = c[[k for k in c.columns if k.startswith("in_gct_wedge_")]].all(axis=1)
        out = out.merge(c[["site_id", "description", "in_gct_wedge_all4"]].rename(columns={"site_id": "station"}), on="station", how="left")
    os.makedirs("met", exist_ok=True); out.to_csv("met/tada_heavy_season_v1.csv", index=False)
    print(out[["station", "summer24", "ctrl25", "post26", "ctrl25_over_24", "post26_over_24", "win2526_over_2425", "post26_n"]].to_string(index=False))
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tada_raw")
