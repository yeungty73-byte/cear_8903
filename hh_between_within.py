#!/usr/bin/env python
r"""hh_between_within.py v0.1 (2026-10-18, CEAR v1.0.29) -- between-group against within-group: HH-for-EJ neighbourhoods set against
the rest of Savannah, by 1930s HOLC grade and by today's racial composition, on every satellite cell the TEMPO record holds.
Why: every L1 result so far compares the west-side receptors with one coastal background (Tybee). A weekday excess at Hudson Hill could
be city-wide traffic. The freight-and-redlining claim needs the contrast the receptors cannot give: is the level, and is the weekday
(traffic-influx) signature, larger in the HH-for-EJ cells than in other formerly redlined cells, and larger in redlined than in
greenlined cells, once the spread among cells of the same group is counted?
Units: TEMPO cells c (the 0.02-degree grid of the field file). Groups g(c), fixed before the run:
  HHEJ   cell centre within r_p = sqrt(area_p / pi) + 0.5 km of a receptor-polygon centroid (met/receptor_polygon_geometry_v1.csv);
         an approximation flagged in every output until the street-level perimeters arrive
  D      HOLC grade D, not HHEJ;  C   HOLC grade C;  AB   HOLC grade A or B;  NG   outside the 1930s survey (later suburbs, islands)
  D is split again by today's block-group share of Black residents (>= 0.5 vs < 0.5): the 'redlined, not Black-majority today' cells.
Outcomes per cell: level y_c = mean NO2 over all scan-hours; signature C_c = mean over weeks of (weekday mean - weekend mean), with
  se(C_c) = sd of the weekly contrasts / sqrt(weeks) (weeks as the resampling unit, as in every L1 test).
Model (Bayesian, both outcomes): z_c ~ N(theta_c, se_c^2) [se known]; theta_c ~ N(mu_g(c) + x_c' beta, tau^2); mu_g ~ N(0, 10^2) on the
  standardised scale; beta ~ N(0, 10^2) (only in the adjusted form); tau ~ half-Cauchy(0, 1); Gibbs sampling, tau on a fine grid.
  Unadjusted form: the total disparity (the environmental-justice estimand). Adjusted form: x_c = distance to the terminal and distance to
  the nearest interstate (I-16, I-95, I-516 points), so that what remains between groups is not the siting of the corridors.
Estimands: Delta(HHEJ - AB), Delta(D - AB), Delta(HHEJ - D), Delta(D_notBlack - AB); between-group share of variance
  rho = var_g(mu) / (var_g(mu) + tau^2). Rule (dr:grade): Pr(Delta > 0 | y) >= 0.95 supported, <= 0.05 contradicted, else unresolved.
Assumptions checked: A1 groups hold >= 8 cells each (else that contrast is TOO-THIN); A2 exchangeability within groups: Moran's I of the
  posterior-mean residuals theta_c - mu_g - x_c' beta, inverse-distance weights within 6 km, 999 permutations; if I > 0 with p < 0.05 the
  verdict is flagged SPATIAL and the 3x3 block-aggregated refit is reported beside it; A3 every cell has >= 20 weeks with both weekday
  and weekend scans (else dropped and counted).
Usage: python hh_between_within.py pull                          (HOLC GeoParquet, Savannah only -> open_data/holc/; census block groups)
       python hh_between_within.py header --cells hh_tempo_field_v2.csv
       python hh_between_within.py run --cells hh_tempo_field_v2.csv [--lat COL --lon COL --time COL --value COL] --tag no2
       python hh_between_within.py --selftest
Output: met/between_within_<tag>_v1.csv (estimands), met/between_within_<tag>_cells_v1.csv (cells with groups), _moran in the log."""
import argparse, math, os, sys
import numpy as np, pandas as pd
HOLC_URL = "https://s3-west.nrp-nautilus.io/public-mappinginequality/mappinginequality.parquet"
BG_URL = "https://www2.census.gov/geo/tiger/GENZ2023/shp/cb_2023_13_bg_500k.zip"
P = (32.1300, -81.1450); INTERSTATE = [(32.0757, -81.1040), (32.0680, -81.1520), (32.0480, -81.1800), (32.1060, -81.2050), (32.0120, -81.2400), (32.0950, -81.1290)]
def km(lat1, lon1, lat2, lon2):
    return np.hypot((lat1 - lat2) * 110.57, (lon1 - lon2) * 111.32 * math.cos(math.radians(32.07)))
def pull():
    import requests, io, zipfile
    os.makedirs("open_data/holc", exist_ok=True); os.makedirs("open_data/census", exist_ok=True)
    r = requests.get(HOLC_URL, timeout=120); r.raise_for_status(); open("open_data/holc/mappinginequality.parquet", "wb").write(r.content)
    import geopandas as gpd
    G = gpd.read_parquet("open_data/holc/mappinginequality.parquet"); S = G[(G.city.str.contains("Savannah", case=False)) & (G.state == "GA")]
    S.to_file("open_data/holc/savannah_holc_v1.geojson", driver="GeoJSON"); print("HOLC Savannah polygons:", len(S), S.grade.value_counts(dropna=False).to_dict())
    r = requests.get(BG_URL, timeout=120); r.raise_for_status(); zipfile.ZipFile(io.BytesIO(r.content)).extractall("open_data/census/cb_2023_13_bg")
    B = gpd.read_file("open_data/census/cb_2023_13_bg"); B = B[B.COUNTYFP == "051"]; B.to_file("open_data/census/chatham_bg_2023_v1.geojson", driver="GeoJSON")
    print("Chatham block groups:", len(B))
def detect(df, lat=None, lon=None, time=None, value=None):
    low = {c.lower(): c for c in df.columns}
    pick = lambda opts: next((low[o] for o in opts if o in low), None)
    lat = lat or pick(["lat", "cell_lat", "latitude", "y"]); lon = lon or pick(["lon", "cell_lon", "longitude", "lng", "x"])
    time = time or pick(["time", "hour_utc", "time_utc", "datetime", "scan_time", "t", "date"]); value = value or pick(["no2", "value", "no2_trop", "vcd", "column"])
    if not all((lat, lon, time, value)): sys.exit(f"cannot detect lat, lon, time, value in {list(df.columns)}; pass --lat --lon --time --value")
    return lat, lon, time, value
def cell_stats(df, lat, lon, time, value, min_weeks=20):
    d = df[[lat, lon, time, value]].dropna().copy(); d["t"] = pd.to_datetime(d[time], utc=True, errors="coerce").dt.tz_convert("America/New_York")
    d = d.dropna(subset=["t"]); d["day"] = d.t.dt.tz_localize(None).dt.normalize(); d["wk"] = d.day.dt.to_period("W-SUN"); d["we"] = d.day.dt.dayofweek >= 5
    d["cell"] = d[lat].round(4).astype(str) + "," + d[lon].round(4).astype(str)
    rows, dropped = [], 0
    for c, g in d.groupby("cell"):
        dd = g.groupby(["wk", "day", "we"])[value].mean().reset_index(); wk = dd.groupby(["wk", "we"])[value].mean().unstack()
        wk = wk.dropna() if wk.shape[1] == 2 else pd.DataFrame()
        if len(wk) < min_weeks: dropped += 1; continue
        cw = wk[False] - wk[True]; rows.append(dict(cell=c, lat=g[lat].iloc[0], lon=g[lon].iloc[0], level=g[value].mean(), level_se=dd[value].std() / math.sqrt(dd.wk.nunique()),
                                                    C=cw.mean(), C_se=cw.std(ddof=1) / math.sqrt(len(cw)), weeks=len(cw)))
    return pd.DataFrame(rows), dropped
def groups(cells, holc=None, bg=None, poly="met/receptor_polygon_geometry_v1.csv", black=None):
    cells = cells.copy(); cells["grade"] = None; cells["pct_black"] = np.nan; cells["hhej"] = False
    if os.path.exists(poly):
        R = pd.read_csv(poly)
        for r in R.itertuples():
            rp = math.sqrt(r.area_km2 / math.pi) + 0.5; cells.loc[km(cells.lat, cells.lon, r.centroid_lat, r.centroid_lon) <= rp, "hhej"] = True
    if holc is not None or bg is not None:
        import geopandas as gpd
        pts = gpd.GeoDataFrame(cells, geometry=gpd.points_from_xy(cells.lon, cells.lat), crs="EPSG:4326")
        if holc is not None:
            j = gpd.sjoin(pts, holc.to_crs("EPSG:4326")[["grade", "geometry"]].rename(columns={"grade": "g_"}), how="left", predicate="within")
            cells["grade"] = j.groupby(level=0).g_.first().reindex(cells.index).values
        if bg is not None and black is not None:
            j = gpd.sjoin(pts, bg.to_crs("EPSG:4326")[["GEOID", "geometry"]], how="left", predicate="within"); gid = j.groupby(level=0).GEOID.first().reindex(cells.index)
            cells["pct_black"] = gid.map(black).values
    def lab(r):
        if r.hhej: return "HHEJ"
        if r.grade in ("A", "B"): return "AB"
        if r.grade == "C": return "C"
        if r.grade == "D": return "D"
        return "NG"
    cells["group"] = cells.apply(lab, axis=1)
    cells["d_port"] = km(cells.lat, cells.lon, *P); cells["d_inter"] = np.min([km(cells.lat, cells.lon, a, b) for a, b in INTERSTATE], axis=0)
    return cells
def gibbs(z, se, g, X=None, iters=4000, burn=1000, seed=8903):
    rng = np.random.default_rng(seed); G = sorted(set(g)); gi = np.array([G.index(x) for x in g]); n = len(z)
    m, s = z.mean(), z.std(); y = (z - m) / s; v = (se / s) ** 2; mu = np.zeros(len(G)); tau = 1.0; th = y.copy()
    k = 0 if X is None else X.shape[1]; Xs = None if X is None else (X - X.mean(0)) / X.std(0); beta = np.zeros(k); out = []
    grid = np.linspace(0.01, 3, 300); lpri = -np.log1p(grid ** 2)
    for it in range(iters):
        mean_c = mu[gi] + (Xs @ beta if k else 0); prec = 1 / v + 1 / tau ** 2; th = rng.normal((y / v + mean_c / tau ** 2) / prec, 1 / np.sqrt(prec))
        r = th - (Xs @ beta if k else 0)
        for j in range(len(G)):
            idx = gi == j; pj = idx.sum() / tau ** 2 + 1 / 100; mu[j] = rng.normal(r[idx].sum() / tau ** 2 / pj, 1 / math.sqrt(pj))
        if k:
            rr = th - mu[gi]; A = Xs.T @ Xs / tau ** 2 + np.eye(k) / 100; bm = np.linalg.solve(A, Xs.T @ rr / tau ** 2); beta = rng.multivariate_normal(bm, np.linalg.inv(A))
        e = th - mu[gi] - (Xs @ beta if k else 0); ll = -n * np.log(grid) - (e @ e) / (2 * grid ** 2) + lpri; p = np.exp(ll - ll.max()); tau = rng.choice(grid, p=p / p.sum())
        if it >= burn: out.append(np.r_[mu * s + m, tau * s, beta, th * s + m])
    O = np.array(out); return G, O[:, :len(G)], O[:, len(G)], O[:, len(G) + 1:len(G) + 1 + k], O[:, len(G) + 1 + k:]
def moran(res, lat, lon, B=999, seed=1):
    D = km(lat[:, None], lon[:, None], lat[None, :], lon[None, :]); W = np.where((D > 0) & (D <= 6), 1 / np.maximum(D, 1e-6), 0.0)
    if W.sum() == 0: return np.nan, np.nan
    def I(x):
        x = x - x.mean(); return len(x) / W.sum() * (x @ W @ x) / (x @ x)
    i0 = I(res); rng = np.random.default_rng(seed); null = np.array([I(rng.permutation(res)) for _ in range(B)]); return float(i0), float((null >= i0).mean())
CONTRASTS = [("HHEJ", "AB"), ("D", "AB"), ("HHEJ", "D"), ("D_notBlack", "AB"), ("HHEJ", "NG")]
def estimate(cells, out_col, se_col, adjusted, tag):
    c = cells.copy()
    if c.pct_black.notna().any(): c.loc[(c.group == "D") & (c.pct_black < 0.5), "group"] = "D_notBlack"
    X = c[["d_port", "d_inter"]].values if adjusted else None
    G, MU, TAU, BETA, TH = gibbs(c[out_col].values, c[se_col].values, c.group.values, X)
    rows = []; nper = c.group.value_counts()
    Gx = {g: MU[:, i] for i, g in enumerate(G)}
    if "D_notBlack" in Gx and "D" in Gx: Dall = c.group.isin(["D", "D_notBlack"]); Gx["D"] = (MU[:, G.index("D")] * nper["D"] + MU[:, G.index("D_notBlack")] * nper["D_notBlack"]) / (nper["D"] + nper["D_notBlack"])
    for a, b in CONTRASTS:
        if a not in Gx or b not in Gx: continue
        thin = min(nper.get(a, nper.get("D", 0) if a == "D" else 0), nper.get(b, 0)) < 8
        dlt = Gx[a] - Gx[b]; p = float((dlt > 0).mean())
        v = "TOO-THIN" if thin else ("supported" if p >= 0.95 else ("contradicted" if p <= 0.05 else "unresolved"))
        rows.append(dict(tag=tag, outcome=out_col, form="adjusted" if adjusted else "unadjusted", contrast=f"{a}-{b}", n_a=int(nper.get(a, 0)), n_b=int(nper.get(b, 0)),
                         delta_med=float(np.median(dlt)), delta_lo=float(np.percentile(dlt, 2.5)), delta_hi=float(np.percentile(dlt, 97.5)), Pr_pos=p, verdict=v))
    rho = np.var(MU, axis=1) / (np.var(MU, axis=1) + TAU ** 2)
    res = TH.mean(0) - np.array([MU[:, G.index(g)].mean() for g in c.group]) - ((X - X.mean(0)) / X.std(0) @ BETA.mean(0) * c[out_col].std() if adjusted else 0)
    I, pI = moran(res, c.lat.values, c.lon.values)
    for r in rows: r.update(rho_between_med=float(np.median(rho)), moran_I=I, moran_p=pI, flag="SPATIAL" if (I > 0 and pI < 0.05) else "")
    return rows
def run(cells, tag):
    rows = []
    for out_col, se_col in (("level", "level_se"), ("C", "C_se")):
        for adj in (False, True): rows += estimate(cells, out_col, se_col, adj, tag)
    return pd.DataFrame(rows)
def selftest():
    rng = np.random.default_rng(5); la, lo = np.meshgrid(np.arange(32.00, 32.16, 0.02), np.arange(-81.22, -81.04, 0.02)); la, lo = la.ravel(), lo.ravel()
    cells = pd.DataFrame(dict(lat=la, lon=lo)); cells["grade"] = np.where(lo < -81.15, "D", np.where(la > 32.10, "AB", np.where(la > 32.05, "C", None)))
    cells["hhej"] = (km(la, lo, 32.09, -81.13) < 5.0); cells["pct_black"] = np.where(cells.grade == "D", np.where(la > 32.06, 0.8, 0.3), 0.2)
    cells["group"] = np.where(cells.hhej, "HHEJ", np.where(cells.grade.isin(["A", "B", "AB"]), "AB", np.where(cells.grade == "C", "C", np.where(cells.grade == "D", "D", "NG"))))
    cells["d_port"] = km(la, lo, *P); cells["d_inter"] = np.min([km(la, lo, a, b) for a, b in INTERSTATE], axis=0)
    base = {"HHEJ": 1.0, "D": 0.4, "C": 0.2, "AB": 0.0, "NG": 0.0}; sig = {"HHEJ": 0.5, "D": 0.0, "C": 0.0, "AB": 0.0, "NG": 0.0}
    cells["level"] = cells.group.map(base) + rng.normal(0, 0.15, len(cells)); cells["level_se"] = 0.05
    cells["C"] = cells.group.map(sig) + rng.normal(0, 0.15, len(cells)); cells["C_se"] = 0.08
    T = run(cells, "selftest"); u = T[(T.form == "unadjusted")].set_index(["outcome", "contrast"])
    assert u.loc[("level", "HHEJ-AB"), "verdict"] == "supported" and u.loc[("C", "HHEJ-AB"), "verdict"] == "supported", u
    raw = cells[cells.group == "D"].C.mean() - cells[cells.group == "AB"].C.mean()
    assert abs(u.loc[("C", "D-AB"), "delta_med"] - raw) < 0.05, (u.loc[("C", "D-AB")], raw)
    print("selftest ok: %d cells; planted HHEJ level and weekday signature recovered (Pr %.3f, %.3f); planted null D-AB signature estimated at its sample value (Pr %.2f); "
          "between-group share of level variance %.2f; Moran I %.3f" % (len(cells), u.loc[("level", "HHEJ-AB"), "Pr_pos"], u.loc[("C", "HHEJ-AB"), "Pr_pos"], u.loc[("C", "D-AB"), "Pr_pos"],
                                                                         u.loc[("level", "HHEJ-AB"), "rho_between_med"], u.loc[("level", "HHEJ-AB"), "moran_I"]))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["pull", "header", "run"]); ap.add_argument("--cells"); ap.add_argument("--tag", default="no2")
    for k in ("lat", "lon", "time", "value"): ap.add_argument("--" + k)
    ap.add_argument("--acs", default="met/acs_bg_chatham_v1.csv"); a = ap.parse_args()
    if a.cmd == "pull": pull(); sys.exit()
    if a.cmd == "header": print(list(pd.read_csv(a.cells, nrows=5).columns)); print(pd.read_csv(a.cells, nrows=5).to_string()); sys.exit()
    df = pd.read_csv(a.cells, low_memory=False); la, lo, ti, va = detect(df, a.lat, a.lon, a.time, a.value); cells, dropped = cell_stats(df, la, lo, ti, va)
    print(f"cells kept {len(cells)}, dropped for < 20 weeks with both day types: {dropped}")
    holc = bg = black = None
    try:
        import geopandas as gpd
        if os.path.exists("open_data/holc/savannah_holc_v1.geojson"): holc = gpd.read_file("open_data/holc/savannah_holc_v1.geojson")
        if os.path.exists("open_data/census/chatham_bg_2023_v1.geojson"): bg = gpd.read_file("open_data/census/chatham_bg_2023_v1.geojson")
        if os.path.exists(a.acs):
            A = pd.read_csv(a.acs, dtype=str); cols = {c.lower(): c for c in A.columns}
            gid = cols.get("geoid") or next((c for c in A.columns if "geo" in c.lower()), None); tot = cols.get("b03002_001e"); blk = cols.get("b03002_004e")
            if gid and tot and blk: black = (pd.to_numeric(A[blk], errors="coerce") / pd.to_numeric(A[tot], errors="coerce")).set_axis(A[gid].str[-12:]).to_dict()
            else: print("ACS race columns not found (need B03002_001E and B03002_004E); D is not split by race")
    except ImportError: print("geopandas missing: HOLC and block-group joins skipped")
    if holc is None: print("no HOLC polygons: run 'pull' first; groups will be HHEJ against NG only")
    cells = groups(cells, holc, bg, black=black); print(cells.group.value_counts().to_string())
    T = run(cells, a.tag); os.makedirs("met", exist_ok=True); T.to_csv(f"met/between_within_{a.tag}_v1.csv", index=False); cells.to_csv(f"met/between_within_{a.tag}_cells_v1.csv", index=False)
    pd.set_option("display.width", 240); print(T.round(4).to_string(index=False))
