#!/usr/bin/env python
r"""hh_between_within_pw.py v0.2 (2026-10-18, CEAR v1.0.29) -- the between-group design restated in the estimands of Lane et al. (2022),
run beside v0.1 (hh_between_within.py, whose model, groups and checks it imports unchanged).
Reading (graph red86a on Lane et al. 2022, ES&T Letters 9:345-350): the seeds 'population-weighted' and 'intraurban' carry the paper
(lift 4.45, 4.39); its results are population-weighted means (PWM) by HOLC grade, and its adjusted statistic is each grade's PWM minus
the PWM of all HOLC-mapped areas of the same city, which removes the city-wide level and leaves only the within-city disparity; NO2
'exhibits spatially sharp' urban gradients, so the exposure surface must resolve neighbourhoods; and 'most of the disparities ... are
within grade rather than between grade'. Upgrades, each implemented here:
  U1 population weights: w_c = residents per km2 of the block group under the cell centre (ACS B01003 or B03002_001 over land area);
     every group mean is a PWM, computed draw by draw from the posterior of the cell means theta_c.
  U2 intraurban statistic: I_g = PWM_g - PWM(all HOLC-mapped cells, HHEJ included where graded), the Lane adjusted form.
  U3 grade E (Mapping Inequality's extra code in the Savannah file; 3 polygons) is kept apart from D and from the ungraded cells and is
     not used in any contrast.
  U4 inputs: TEMPO pixels (sat_tempo/pixels.csv.gz, one row per pixel per scan) are preferred; hh_tempo_field_v2.csv holds per-window
     summaries only (cid, mean_other, mean_down, size_*), so with it the level is the size-weighted mean over windows (source P rows)
     and the weekday signature is not available.
  U5 census fallback: when www2.census.gov does not resolve, block groups come from the TIGERweb REST service (GeoJSON).
Rule (dr:grade) on every contrast: Pr(Delta > 0 | y) >= 0.95 supported, <= 0.05 contradicted, else unresolved; >= 8 cells per side;
Moran's I of residuals flagged as in v0.1. Contrasts (PWM): HHEJ-AB, D-AB, HHEJ-D, D_notBlack-AB; intraurban I_D, I_AB, I_HHEJ.
Also: between-grade share of population-weighted variance (Lane: most disparity within grade).
Usage: python hh_between_within_pw.py pull-bg            (TIGERweb fallback for Chatham block groups)
       python hh_between_within_pw.py run --cells sat_tempo\pixels.csv.gz [--lat --lon --time --value] --tag no2
       python hh_between_within_pw.py run --cells hh_tempo_field_v2.csv --tag no2field
       python hh_between_within_pw.py --selftest
Output: met/between_within_pw_<tag>_v1.csv, met/between_within_pw_<tag>_cells_v1.csv."""
import argparse, math, os, sys
import numpy as np, pandas as pd
import hh_between_within as bw
TIGER = ("https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_ACS2023/MapServer/10/query"
         "?where=STATE%3D%2713%27+AND+COUNTY%3D%27051%27&outFields=GEOID,AREALAND&outSR=4326&f=geojson")
def pull_bg():
    import requests, geopandas as gpd
    os.makedirs("open_data/census", exist_ok=True); r = requests.get(TIGER, timeout=120); r.raise_for_status()
    open("open_data/census/chatham_bg_2023_v1.geojson", "w", encoding="utf-8").write(r.text); B = gpd.read_file("open_data/census/chatham_bg_2023_v1.geojson"); print("Chatham block groups (TIGERweb):", len(B))
def field_cells(df):
    d = df.copy()
    if "source" in d: d = d[d.source.astype(str) == "P"]
    d["n"] = d.size_other + d.size_down; d["lev"] = (d.mean_other * d.size_other + d.mean_down * d.size_down) / d.n
    g = d.groupby(["lat", "lon"])[["lev", "n"]].apply(lambda x: pd.Series(dict(level=np.average(x.lev, weights=x.n), level_se=x.lev.std(ddof=1) / math.sqrt(len(x)) if len(x) > 1 else np.nan, windows=len(x))))
    g = g.reset_index(); g["level_se"] = g.level_se.fillna(g.level_se.median()); g["C"] = np.nan; g["C_se"] = np.nan; return g
def pop_density(cells, bg, acs):
    if bg is None or acs is None: cells["w"] = 1.0; cells["w_note"] = "unweighted (no block groups or ACS)"; return cells
    import geopandas as gpd
    cols = {c.lower(): c for c in acs.columns}; gid = cols.get("geoid") or next((c for c in acs.columns if "geo" in c.lower()), None)
    pc = cols.get("b01003_001e") or cols.get("b03002_001e")
    if not (gid and pc): cells["w"] = 1.0; cells["w_note"] = "unweighted (no population column)"; return cells
    pop = pd.to_numeric(acs[pc], errors="coerce").set_axis(acs[gid].astype(str).str[-12:])
    b = bg.to_crs("EPSG:4326").copy(); b["GEOID"] = b.GEOID.astype(str).str[-12:]; b["km2"] = b.to_crs(3857).area / 1e6 * math.cos(math.radians(32.07)) ** 2
    b["dens"] = b.GEOID.map(pop) / b.km2
    pts = gpd.GeoDataFrame(cells, geometry=gpd.points_from_xy(cells.lon, cells.lat), crs="EPSG:4326")
    j = gpd.sjoin(pts, b[["dens", "geometry"]], how="left", predicate="within"); cells["w"] = j.groupby(level=0).dens.first().reindex(cells.index).fillna(0).values
    cells["w_note"] = "residents per km2 of the block group"; return cells
def pwm(TH, w, idx):
    ww = w[idx]; return (TH[:, idx] * ww).sum(1) / ww.sum() if ww.sum() > 0 else np.full(TH.shape[0], np.nan)
def grade(p): return "supported" if p >= 0.95 else ("contradicted" if p <= 0.05 else "unresolved")
def estimate(cells, out_col, se_col, adjusted, tag):
    c = cells[cells[out_col].notna()].copy()
    if c.pct_black.notna().any(): c.loc[(c.group == "D") & (c.pct_black < 0.5), "group"] = "D_notBlack"
    X = c[["d_port", "d_inter"]].values if adjusted else None
    G, MU, TAU, BETA, TH = bw.gibbs(c[out_col].values, c[se_col].values, c.group.values, X)
    w = c.w.values.astype(float); grp = c.group.values; rows = []
    sets = {"HHEJ": grp == "HHEJ", "AB": grp == "AB", "C": grp == "C", "D": np.isin(grp, ["D", "D_notBlack"]), "D_notBlack": grp == "D_notBlack"}
    mapped = np.isin(c.grade.astype(str).values, ["A", "B", "C", "D"]); P_ = {k: pwm(TH, w, v) for k, v in sets.items() if v.sum()}
    over = pwm(TH, w, mapped) if mapped.sum() else None
    def add(name, dlt, na, nb):
        thin = min(na, nb) < 8; p = float((dlt > 0).mean())
        rows.append(dict(tag=tag, outcome=out_col, form="adjusted" if adjusted else "unadjusted", contrast=name, n_a=int(na), n_b=int(nb), delta_med=float(np.median(dlt)),
                         delta_lo=float(np.percentile(dlt, 2.5)), delta_hi=float(np.percentile(dlt, 97.5)), Pr_pos=p, verdict="TOO-THIN" if thin else grade(p), weights=c.w_note.iloc[0]))
    for a, b in (("HHEJ", "AB"), ("D", "AB"), ("HHEJ", "D"), ("D_notBlack", "AB")):
        if a in P_ and b in P_: add(f"PWM {a}-{b}", P_[a] - P_[b], sets[a].sum(), sets[b].sum())
    if over is not None:
        for a in ("D", "AB", "HHEJ"):
            if a in P_: add(f"intraurban I_{a}", P_[a] - over, sets[a].sum(), mapped.sum())
    keep = np.isin(grp, ["AB", "C", "D", "D_notBlack", "HHEJ"])
    if keep.sum() > 2:
        gm = {g: pwm(TH, w, (grp == g) & keep) for g in set(grp[keep])}; tot = pwm(TH, w, keep); ww = w[keep] / w[keep].sum()
        between = sum(((gm[g] - tot) ** 2) * ww[grp[keep] == g].sum() for g in gm); totv = ((TH[:, keep] - tot[:, None]) ** 2 * ww).sum(1)
        for r in rows: r["share_between_pw_med"] = float(np.median(between / totv))
    res = TH.mean(0) - np.array([MU[:, G.index(g)].mean() for g in c.group])
    I, pI = bw.moran(res, c.lat.values, c.lon.values)
    for r in rows: r.update(moran_I=I, moran_p=pI, flag="SPATIAL" if (I > 0 and pI < 0.05) else "")
    return rows
def run(cells, tag):
    rows = []
    for out_col, se_col in (("level", "level_se"), ("C", "C_se")):
        if cells[out_col].notna().sum() < 10: continue
        for adj in (False, True): rows += estimate(cells, out_col, se_col, adj, tag)
    return pd.DataFrame(rows)
def selftest():
    rng = np.random.default_rng(9); la, lo = np.meshgrid(np.arange(32.00, 32.16, 0.02), np.arange(-81.22, -81.04, 0.02)); la, lo = la.ravel(), lo.ravel()
    c = pd.DataFrame(dict(lat=la, lon=lo)); c["grade"] = np.where(lo < -81.15, "D", np.where(la > 32.10, "A", np.where(la > 32.05, "C", "E")))
    c.loc[(la < 32.03) & (lo > -81.10), "grade"] = None
    c["hhej"] = bw.km(la, lo, 32.09, -81.13) < 5.0; c["pct_black"] = np.where(c.grade == "D", np.where(la > 32.06, 0.8, 0.3), 0.2)
    c["group"] = np.where(c.hhej, "HHEJ", np.where(c.grade.isin(["A", "B"]), "AB", np.where(c.grade == "C", "C", np.where(c.grade == "D", "D", np.where(c.grade == "E", "E", "NG")))))
    c["d_port"] = bw.km(la, lo, *bw.P); c["d_inter"] = np.min([bw.km(la, lo, a, b) for a, b in bw.INTERSTATE], axis=0)
    c["w"] = np.where(c.group == "HHEJ", 3000, 1000) * rng.uniform(0.5, 1.5, len(c)); c["w_note"] = "fixture"
    base = {"HHEJ": 1.0, "D": 0.4, "C": 0.2, "AB": 0.0, "NG": 0.0, "E": 0.6}
    c["level"] = c.group.map(base) + rng.normal(0, 0.15, len(c)); c["level_se"] = 0.05; c["C"] = np.nan; c["C_se"] = np.nan
    T = run(c, "selftest").set_index(["form", "contrast"]); u = T.loc["unadjusted"]
    assert u.loc["PWM HHEJ-AB", "verdict"] == "supported" and u.loc["intraurban I_AB", "verdict"] == "contradicted", u
    assert not any(x.endswith("-E") or " E-" in x or x.endswith("I_E") for x in u.index) and len(T) == 14, T.index.tolist()
    f = pd.DataFrame(dict(cid=[1, 1, 2, 2], lat=[32.0, 32.0, 32.02, 32.02], lon=[-81.1] * 4, mean_other=[1.0, 1.2, 2.0, 2.2], mean_down=[1.5, 1.7, 2.5, 2.7], size_other=[100] * 4, size_down=[100] * 4))
    fc = field_cells(f); assert np.allclose(fc.level.values, [1.35, 2.35]) and fc.C.isna().all()
    print("selftest ok: PWM HHEJ-AB supported (Pr %.3f); intraurban I_AB below the mapped-area PWM (Pr %.3f); grade E kept out of every contrast; field summaries give level only"
          % (u.loc["PWM HHEJ-AB", "Pr_pos"], u.loc["intraurban I_AB", "Pr_pos"]))
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["pull-bg", "run"]); ap.add_argument("--cells"); ap.add_argument("--tag", default="no2")
    for k in ("lat", "lon", "time", "value"): ap.add_argument("--" + k)
    ap.add_argument("--acs", default="met/acs_bg_chatham_v1.csv"); a = ap.parse_args()
    if a.cmd == "pull-bg": pull_bg(); sys.exit()
    df = pd.read_csv(a.cells, low_memory=False)
    if {"mean_other", "mean_down", "size_other", "size_down"} <= set(df.columns): cells = field_cells(df); print("field summaries: level only, no weekday signature")
    else:
        la, lo, ti, va = bw.detect(df, a.lat, a.lon, a.time, a.value); cells, dropped = bw.cell_stats(df, la, lo, ti, va); print(f"cells kept {len(cells)}, dropped {dropped}")
    holc = bgg = acs = black = None
    import geopandas as gpd
    if os.path.exists("open_data/holc/savannah_holc_v1.geojson"): holc = gpd.read_file("open_data/holc/savannah_holc_v1.geojson")
    if os.path.exists("open_data/census/chatham_bg_2023_v1.geojson"): bgg = gpd.read_file("open_data/census/chatham_bg_2023_v1.geojson")
    if os.path.exists(a.acs):
        acs = pd.read_csv(a.acs, dtype=str); cl = {c.lower(): c for c in acs.columns}; gid = cl.get("geoid") or next((c for c in acs.columns if "geo" in c.lower()), None)
        if gid and cl.get("b03002_001e") and cl.get("b03002_004e"):
            black = (pd.to_numeric(acs[cl["b03002_004e"]], errors="coerce") / pd.to_numeric(acs[cl["b03002_001e"]], errors="coerce")).set_axis(acs[gid].astype(str).str[-12:]).to_dict()
    cells = bw.groups(cells, holc, bgg, black=black); cells.loc[(cells.grade == "E") & (~cells.hhej), "group"] = "E"
    cells = pop_density(cells, bgg, acs); print(cells.group.value_counts().to_string()); print("weights:", cells.w_note.iloc[0])
    T = run(cells, a.tag); os.makedirs("met", exist_ok=True); T.to_csv(f"met/between_within_pw_{a.tag}_v1.csv", index=False); cells.to_csv(f"met/between_within_pw_{a.tag}_cells_v1.csv", index=False)
    pd.set_option("display.width", 240); print(T.round(4).to_string(index=False))
