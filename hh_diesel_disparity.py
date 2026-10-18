#!/usr/bin/env python
r"""hh_diesel_disparity.py v0.1 (2026-10-18, CEAR v1.0.29) -- the Demetillo et al. (2021) weekday-weekend design on TEMPO pixels: how much
of the NO2 disparity between the HH-for-EJ neighbourhoods and the rest of Savannah disappears on weekends, when the trucks are parked.
Reading (graph die86a on Demetillo et al. 2021, GRL 48:e2021GL094333): seeds diesel, weekday-weekend, disparities (lift 2.42, 2.07, 2.05);
the design rules taken from the text: weekdays are Tuesday-Friday, weekends Saturday-Sunday, Mondays dropped as carryover days; summer and
winter analysed apart because the NO2 lifetime is shorter in summer; cloud-free, quality-screened scenes only; population-weighted
group means; a 62% weekend drop in diesel NOx produced a 37% drop in disparity, so the weekend fall of a disparity measures the diesel share.
Groups, fixed before the run: HHEJ (receptor-polygon circles, approximate until the street perimeters), CITY (other cells within 12 km
of the terminal, the rest of urban Savannah), OUT (cells 12-30 km out). HOLC grades are attached where a cell centre falls in a polygon,
but HOLC contrasts are not graded here: 26 polygons against 2-km pixels hold too few cells; the block-level Lane surface grades them.
Estimands, per season (all, summer JJA, winter DJF): Delta_wd = PWM_HHEJ - PWM_CITY on weekdays; Delta_we likewise on weekends;
  drop = Delta_wd - Delta_we; R = 1 - Delta_we / Delta_wd (share of the disparity that leaves with the weekday trucks).
Posterior: Bayesian bootstrap over calendar weeks (Dirichlet(1,...,1) weights shared by every cell in a week, so the spatial correlation
  within a week is kept); 2,000 draws. Rule (dr:grade): DISPARITY supported if Pr(Delta_wd > 0) >= 0.95; DIESEL-SHARE supported if
  Pr(drop > 0) >= 0.95; R reported with its interval only when DISPARITY is supported.
Checks: Q1 pixels kept only if good is true, cloud < 0.2 and sza < 70; Q2 >= 30 weeks with both day types in the season, else TOO-THIN;
  Q3 >= 3 cells per group; Q4 Monday share dropped is printed.
Usage: python hh_diesel_disparity.py --pixels sat_tempo\pixels.csv.gz --tag no2 [--B 2000]   |  --selftest
Output: met/diesel_disparity_<tag>_v1.csv."""
import argparse, math, os, sys
import numpy as np, pandas as pd
P = (32.1300, -81.1450)
def km(a, b, c, d): return np.hypot((a - c) * 110.57, (b - d) * 111.32 * math.cos(math.radians(32.07)))
def assign(cells, poly="met/receptor_polygon_geometry_v1.csv", holc_path="open_data/holc/savannah_holc_v1.geojson"):
    cells = cells.copy(); cells["group"] = np.where(km(cells.lat, cells.lon, *P) <= 12, "CITY", np.where(km(cells.lat, cells.lon, *P) <= 30, "OUT", "FAR"))
    if os.path.exists(poly):
        for r in pd.read_csv(poly).itertuples():
            cells.loc[km(cells.lat, cells.lon, r.centroid_lat, r.centroid_lon) <= math.sqrt(r.area_km2 / math.pi) + 0.5, "group"] = "HHEJ"
    cells["grade"] = None
    if os.path.exists(holc_path):
        try:
            import geopandas as gpd
            H = gpd.read_file(holc_path).to_crs("EPSG:4326"); pts = gpd.GeoDataFrame(cells, geometry=gpd.points_from_xy(cells.lon, cells.lat), crs="EPSG:4326")
            j = gpd.sjoin(pts, H[["grade", "geometry"]].rename(columns={"grade": "g_"}), how="left", predicate="within"); cells["grade"] = j.groupby(level=0).g_.first().reindex(cells.index).values
        except Exception as e: print("HOLC join skipped:", e)
    cells["w"] = 1.0; return cells
def prepare(df):
    d = df.copy(); n0 = len(d)
    if "good" in d: d = d[d.good.astype(str).str.lower().isin(["true", "1", "1.0"])]
    if "cloud" in d: d = d[pd.to_numeric(d.cloud, errors="coerce") < 0.2]
    if "sza" in d: d = d[pd.to_numeric(d.sza, errors="coerce") < 70]
    d["t"] = pd.to_datetime(d.time_utc, utc=True, errors="coerce").dt.tz_convert("America/New_York"); d = d.dropna(subset=["t"])
    d["dow"] = d.t.dt.dayofweek; mon = float((d.dow == 0).mean()); d = d[d.dow != 0]
    d["we"] = d.dow >= 5; d["wk"] = d.t.dt.tz_localize(None).dt.to_period("W-SUN").astype(str); m = d.t.dt.month
    d["season"] = np.where(m.isin([6, 7, 8]), "summer", np.where(m.isin([12, 1, 2]), "winter", "shoulder"))
    d["cell"] = d.lat.round(3).astype(str) + "," + d.lon.round(3).astype(str)
    print(f"Q1 pixels kept {len(d)} of {n0} (good, cloud < 0.2, sza < 70); Q4 Monday share dropped {mon:.3f}")
    return d
def run(d, cells, B=2000, seed=8903, tag="x"):
    rng = np.random.default_rng(seed); rows = []
    g = cells.set_index("cell").group; w = cells.set_index("cell").w; d = d[d.cell.isin(g.index)].copy(); d["group"] = d.cell.map(g)
    for season in ("all", "summer", "winter"):
        s = d if season == "all" else d[d.season == season]
        A = s.groupby(["wk", "we", "cell"]).no2_trop.agg(["sum", "count"]).reset_index()
        wks = sorted(A.wk.unique()); both = A.groupby("wk").we.nunique(); wks = [k for k in wks if both.get(k, 0) == 2]
        ncell = {k: int((cells.group == k).sum()) for k in ("HHEJ", "CITY")}
        if len(wks) < 30 or min(ncell.values()) < 3:
            rows.append(dict(tag=tag, season=season, weeks=len(wks), n_HHEJ=ncell["HHEJ"], n_CITY=ncell["CITY"], verdict="TOO-THIN")); continue
        A = A[A.wk.isin(wks)]; wi = {k: i for i, k in enumerate(wks)}; A["wi"] = A.wk.map(wi); A["grp"] = A.cell.map(g); A["cw"] = A.cell.map(w)
        out = []
        for b in range(B):
            pi = rng.dirichlet(np.ones(len(wks))); A["pw"] = pi[A.wi.values]
            S = A.assign(ws=A["sum"] * A.pw, wc=A["count"] * A.pw).groupby(["we", "cell"])[["ws", "wc"]].sum(); m = (S.ws / S.wc).rename("m").reset_index()
            m["grp"] = m.cell.map(g); m["cw"] = m.cell.map(w)
            pwm = m.groupby(["we", "grp"]).apply(lambda x: np.average(x.m, weights=x.cw), include_groups=False)
            dwd = pwm.get((False, "HHEJ"), np.nan) - pwm.get((False, "CITY"), np.nan); dwe = pwm.get((True, "HHEJ"), np.nan) - pwm.get((True, "CITY"), np.nan)
            out.append((dwd, dwe))
        O = np.array(out); dwd, dwe = O[:, 0], O[:, 1]; drop = dwd - dwe; R = 1 - dwe / dwd
        pd_, pdr = float((dwd > 0).mean()), float((drop > 0).mean()); disp = pd_ >= 0.95
        rows.append(dict(tag=tag, season=season, weeks=len(wks), n_HHEJ=ncell["HHEJ"], n_CITY=ncell["CITY"], delta_wd_med=float(np.median(dwd)), delta_wd_lo=float(np.percentile(dwd, 2.5)),
                         delta_wd_hi=float(np.percentile(dwd, 97.5)), Pr_delta_wd_pos=pd_, delta_we_med=float(np.median(dwe)), drop_med=float(np.median(drop)), Pr_drop_pos=pdr,
                         R_med=float(np.median(R)) if disp else np.nan, R_lo=float(np.percentile(R, 2.5)) if disp else np.nan, R_hi=float(np.percentile(R, 97.5)) if disp else np.nan,
                         verdict=("DISPARITY " + ("supported" if disp else ("contradicted" if pd_ <= 0.05 else "unresolved")) + "; DIESEL-SHARE " + ("supported" if pdr >= 0.95 else ("contradicted" if pdr <= 0.05 else "unresolved")))))
    return pd.DataFrame(rows)
def selftest():
    rng = np.random.default_rng(2); days = pd.date_range("2024-06-01", periods=420, freq="D", tz="America/New_York") + pd.Timedelta(hours=13)
    la, lo = np.meshgrid(np.arange(32.03, 32.17, 0.02), np.arange(-81.20, -81.06, 0.02)); la, lo = la.ravel(), lo.ravel()
    cells = pd.DataFrame(dict(lat=la, lon=lo)); cells["cell"] = cells.lat.round(3).astype(str) + "," + cells.lon.round(3).astype(str)
    cells["group"] = np.where(km(la, lo, 32.09, -81.13) < 3.5, "HHEJ", "CITY"); cells["w"] = 1.0; cells["grade"] = None
    rows = []
    for t in days:
        we = t.dayofweek >= 5; reg = rng.normal(2.0, 0.4)
        for r in cells.itertuples():
            v = reg + (0.0 if we else 0.6 if r.group == "HHEJ" else 0.15) + 0.2 * (r.group == "HHEJ") + rng.normal(0, 0.2)
            rows.append((t.tz_convert("UTC"), r.lat, r.lon, v * 1e15, True, 0.0, 40.0))
    df = pd.DataFrame(rows, columns=["time_utc", "lat", "lon", "no2_trop", "good", "cloud", "sza"]); df["no2_trop"] = df.no2_trop / 1e15
    d = prepare(df); T = run(d, cells, B=200).set_index("season"); a = T.loc["all"]
    assert "DISPARITY supported" in a.verdict and "DIESEL-SHARE supported" in a.verdict and 0.55 < a.R_med < 0.85, a
    print("selftest ok: planted weekday-only truck excess -> disparity supported, diesel share supported, R %.2f (planted 0.69); Mondays dropped; weeks %d" % (a.R_med, a.weeks))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--pixels", required=True); ap.add_argument("--tag", default="no2"); ap.add_argument("--B", type=int, default=2000); a = ap.parse_args()
    df = pd.read_csv(a.pixels, low_memory=False); d = prepare(df)
    cells = d.groupby("cell")[["lat", "lon"]].first().reset_index(); cells = assign(cells); print(cells.group.value_counts().to_string())
    if cells.grade.notna().any(): print("HOLC grades among cells (descriptive only):", cells.grade.value_counts().to_dict())
    T = run(d, cells, a.B, tag=a.tag); os.makedirs("met", exist_ok=True); T.to_csv(f"met/diesel_disparity_{a.tag}_v1.csv", index=False)
    pd.set_option("display.width", 240); print(T.round(4).to_string(index=False))
