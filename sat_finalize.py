import os, json, re, sys
from pathlib import Path
import numpy as np, pandas as pd

# Finalise existing satellite pixel tables WITHOUT downloading anything and WITHOUT re-reading NetCDF raw files.
# Fixes pandas' mixed ISO timestamp parsing after TROPOMI 2019 and later output were appended to the same CSV.
# Run ONLY from C:\Users\TimothyLeung\cear_8903_repo; raw data remains under C:\Users\TimothyLeung\sat_*\raw.
HOME = Path(r"C:\Users\TimothyLeung")
TZ = "America/New_York"
BOX = (-81.40, 31.85, -80.83, 32.25)
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134),
         "woodville": (32.088720, -81.14223), "tybee": (31.994675, -80.84849)}
MATCH_MIN = 30


def load(product):
    f = HOME / product / "pixels.csv.gz"
    if not f.exists():
        print(f"{product}: pixels.csv.gz missing")
        return None
    d = pd.read_csv(f, compression="gzip")
    # format='mixed' is required because older TROPOMI rows omit fractional seconds while later rows include them.
    d["time_utc"] = pd.to_datetime(d["time_utc"], format="mixed", utc=True, errors="coerce")
    bad = int(d.time_utc.isna().sum())
    if bad:
        print(f"{product}: dropping {bad} rows with unparsable timestamps")
        d = d.dropna(subset=["time_utc"])
    d["time_local"] = d.time_utc.dt.tz_convert(TZ)
    d["date_local"] = d.time_local.dt.date
    d["hour_local"] = d.time_local.dt.hour
    return d


def product_versions(d):
    if "file" not in d:
        return {}
    # captures processing version token in S5P file names, e.g. 03_020800 / 03_020901
    v = d.file.astype(str).str.extract(r"_(\d{2}_\d{6})_")[0]
    return v.value_counts(dropna=False).to_dict()


def check_raw(product, d):
    raw = HOME / product / "raw"
    processed = HOME / product / "processed.json"
    raw_names = {p.name for p in raw.glob("*.nc*")} if raw.exists() else set()
    try:
        done = set(json.load(open(processed)))
    except Exception:
        done = set()
    in_pixels = set(d.file.astype(str).unique()) if "file" in d else set()
    return {"raw_files": len(raw_names), "processed_log": len(done), "pixel_files": len(in_pixels),
            "raw_not_logged": len(raw_names - done), "logged_not_in_pixels": len(done - in_pixels)}


def daily(product, d):
    g = d[d.good.astype(str).str.lower().isin(["true", "1"])].copy()
    x = g.groupby("date_local").agg(n_good=("no2_trop", "size"), mean=("no2_trop", "mean"),
                                      median=("no2_trop", "median"), n_obs=("file", "nunique"))
    x["n_all"] = d.groupby("date_local").size()
    x["good_share"] = x.n_good / x.n_all
    x.to_csv(HOME / product / "daily.csv")
    print(f"\n{product} daily: {len(x)} dates | {x.index.min()} .. {x.index.max()} | median good share {x.good_share.median():.3f}")
    print(x.tail(10).to_string())
    return x


def nearest(grid, x):
    ix = np.searchsorted(grid, x)
    ix = np.clip(ix, 1, len(grid) - 1)
    ix -= np.abs(grid[ix - 1] - x) < np.abs(grid[ix] - x)
    return grid[ix]


def collocate(tempo, tropomi):
    te = tempo[tempo.good.astype(str).str.lower().isin(["true", "1"])].copy()
    tr = tropomi[tropomi.good.astype(str).str.lower().isin(["true", "1"])].copy()
    lats, lons = np.sort(te.lat.unique()), np.sort(te.lon.unique())
    tr["glat"] = nearest(lats, tr.lat.values)
    tr["glon"] = nearest(lons, tr.lon.values)
    te = te.rename(columns={"lat": "glat", "lon": "glon", "no2_trop": "tempo", "time_utc": "t_tempo"})
    m = tr.merge(te[["glat", "glon", "t_tempo", "tempo", "date_local"]], on=["glat", "glon", "date_local"])
    m["dt_min"] = (m.t_tempo - m.time_utc).dt.total_seconds().abs() / 60
    m = m[m.dt_min <= MATCH_MIN].sort_values("dt_min").drop_duplicates(["time_utc", "lat", "lon"])
    if m.empty:
        print("\nNo TEMPO–TROPOMI pairs within the time threshold")
        return
    m["ratio"] = m.tempo / m.no2_trop
    s = m.groupby("date_local").agg(pairs=("tempo", "size"), tropomi=("no2_trop", "mean"), tempo=("tempo", "mean"),
                                    ratio_med=("ratio", "median"))
    m.to_csv(HOME / "sat_collocated.csv.gz", index=False, compression="gzip")
    print(f"\nTEMPO–TROPOMI pairs: {len(m):,} | r={m[['tempo','no2_trop']].corr().iloc[0,1]:.3f} | "
          f"median ratio={m.ratio.median():.2f} | mean diff={(m.tempo-m.no2_trop).mean():.3e}")
    print(s.tail(10).to_string())


def main():
    t, s = load("sat_tempo"), load("sat_tropomi")
    if t is not None:
        print("\nTEMPO integrity:", check_raw("sat_tempo", t))
        print("TEMPO versions:", product_versions(t))
        daily("sat_tempo", t)
    if s is not None:
        print("\nTROPOMI integrity:", check_raw("sat_tropomi", s))
        print("TROPOMI versions:", product_versions(s))
        daily("sat_tropomi", s)
    if t is not None and s is not None:
        collocate(t, s)
    print("\nSatellite summaries rebuilt. Existing raw files were not changed or downloaded.")


if __name__ == "__main__":
    main()
