r"""hh_holc_routes.py v0.3.1 (T1b NO-VARIATION; selftest floor; polygon names in ids) -- v0.3 (T1 TOO-THIN floor, T2 HOLC polygons as units, H6b substring names) -- v0.2 (routes from ORS .jsonl or a filtered roads GeoJSON; HH by centroid in named SAGIS polygons, H6) -- v0.1 -- 2026-10-20 CEAR v1.0.32 (turn 9). Redlining grade x HH constituency x truck-route proximity x pollutant, by unit.
Question (Kait, 2026-10-20): the port was built around the HH residents -- is route proximity higher in HOLC-redlined (D) and HH-constituent
areas than elsewhere, and does the pollutant indicator follow? Design (Mohai & Saha 2015 framing, in literature/): HOLC grades (1937) predate
the terminal and the connector roads, so grade -> route proximity is a siting-on test, not a move-in test.
Inputs (all paths explicit; header printed before any join, I1):
  --units   polygons with an id and a WKT geometry column (SAGIS neighbourhoods or ACS block groups); --unit-id, --unit-wkt
  --holc    HOLC polygons, WKT and grade column (Mapping Inequality GeoJSON exported to CSV, or GeoJSON read directly if --holc ends .geojson)
  --routes  truck-route lines, WKT (met/osm_roads_v1.csv filtered to the designated routes, or route_lines_by_station_v2.jsonl converted)
  --hh      text file, one unit id per line, the four HH constituent communities (Kait's perimeters once the street names arrive)
  --indicator optional CSV unit_id,value (EJScreen diesel PM or traffic-proximity percentile per block group; PurpleAir mean per unit)
Rules (fixed before the run).
  H1 projection: all WKT in EPSG:4326 are projected to EPSG:26917 (UTM 17N, metres) before any buffer or area; the buffer distance is metres.
  H2 proximity per unit = area share of the unit within --dist m (default 300, the near-road band of Rowangould 2013 and HEI 2010) of a route.
  H3 HOLC grade per unit = area-weighted majority grade (A, B, C, D) over the intersection; units with < 50 per cent HOLC coverage are 'ungraded'.
  H4 inference: Bayesian bootstrap (Dirichlet(1) over units, 4,000 draws) of the mean proximity (and of the indicator) in D against A+B, and in
     HH against non-HH; Pr(difference > 0) graded by tab:programme (>= 0.95 SUPPORTED, <= 0.05 SUPPORTED_NEG, else UNRESOLVED).
  H5 output: met/holc_routes_units_v1.csv (unit, grade, hh, prox_share, indicator) and met/holc_routes_contrasts_v1.csv.
Assumptions: units are small relative to grade polygons (check: coverage share printed); routes are the designated truck routes, not all roads
(check: total route length printed); the indicator is a percentile or a mean on one scale (check: range printed).
Usage: python hh_holc_routes.py --units met\neighborhoods_sagis_v1.csv --unit-id name --unit-wkt wkt --holc met\holc_savannah_1937.geojson --routes met\truck_routes_v1.csv --hh met\hh_units_v1.txt [--indicator met\ejscreen_bg_chatham_v1.csv] [--dist 300]
       python hh_holc_routes.py --selftest
"""
import os, sys, json, argparse
import numpy as np, pandas as pd
from shapely import wkt as _wkt
from shapely.geometry import shape, Polygon, LineString, box
from shapely.ops import transform, unary_union
PROJ = {"fn": lambda g: g}
def use_utm():
    from pyproj import Transformer; _T = Transformer.from_crs("EPSG:4326", "EPSG:26917", always_xy=True); PROJ["fn"] = lambda g: transform(_T.transform, g)
def proj(g): return PROJ["fn"](g)  # H1: identity in the metric selftest, UTM 17N for real WGS84 inputs (use_utm() in main)
def read_polys(path, wkt_col=None, id_col=None, grade_col=None):
    if path.lower().endswith(".geojson") or path.lower().endswith(".json"):
        gj = json.load(open(path, encoding="utf-8")); rows = []
        for i, f in enumerate(gj["features"]):
            p = f.get("properties", {}); rows.append(dict(id=p.get(id_col, i) if id_col else p.get("name", p.get("label", p.get("holc_id", i))), grade=p.get(grade_col or "grade", p.get("holc_grade")), geom=shape(f["geometry"])))
        return pd.DataFrame(rows)
    D = pd.read_csv(path); print(f"{os.path.basename(path)} header: {list(D.columns)}")
    return pd.DataFrame(dict(id=D[id_col] if id_col else range(len(D)), grade=D[grade_col] if grade_col else None, geom=D[wkt_col].map(_wkt.loads)))
def read_routes(path, wkt_col="wkt", hgv_filter=True):
    # v0.2: routes from a WKT CSV (v0.1), from an ORS .jsonl (one route per line, 'coords' = [[lon, lat], ...]), or from a roads GeoJSON filtered to designated truck roads
    low = path.lower()
    if low.endswith(".jsonl"):
        rows = []
        for line in open(path, encoding="utf-8"):
            if line.strip():
                j = json.loads(line); c = j.get("coords") or j.get("geometry", {}).get("coordinates")
                if c and len(c) >= 2: rows.append(dict(id=f"{j.get('origin','?')}->{j.get('dest','?')}", geom=LineString(c)))
        print(f"{os.path.basename(path)}: {len(rows)} routes read"); return pd.DataFrame(rows)
    if low.endswith(".geojson") or low.endswith(".json"):
        gj = json.load(open(path, encoding="utf-8")); rows = []; kept = {}
        for i, f in enumerate(gj["features"]):
            pr = f.get("properties", {}); hw = str(pr.get("highway", "")); hgv = str(pr.get("hgv", ""))
            ok = (not hgv_filter) or hgv in ("designated", "yes") or hw in ("motorway", "trunk", "motorway_link", "trunk_link")
            if ok and f.get("geometry", {}).get("type") in ("LineString", "MultiLineString"):
                rows.append(dict(id=pr.get("name", pr.get("id", i)), geom=shape(f["geometry"]))); kept[hw] = kept.get(hw, 0) + 1
        print(f"{os.path.basename(path)}: {len(rows)} designated truck ways kept by highway class {kept}"); return pd.DataFrame(rows)
    return read_polys(path, wkt_col)
def hh_from_polys(units, hh_polys_path, names, out):
    # H6: a unit is HH when its centroid lies inside a named neighbourhood polygon; counts printed, unit list written for the next run
    gj = json.load(open(hh_polys_path, encoding="utf-8")); polys = []
    for f in gj["features"]:
        pr = f.get("properties", {}); nm = next((str(pr[k]) for k in ("name", "NAME", "Name", "neighborhood") if k in pr), "")
        if any(n.lower() in nm.lower() for n in names): polys.append((nm, shape(f["geometry"])))  # H6b substring match
    found = sorted({nm for nm, _ in polys}); missing = [n for n in names if not any(n.lower() in x.lower() for x in found)]
    print(f"HH polygons found: {found}; missing: {missing}")
    ids = []; per = {}
    for r in units.itertuples():
        c = r.geom.centroid
        for nm, pg in polys:
            if pg.contains(c): ids.append(str(r.id)); per[nm] = per.get(nm, 0) + 1; break
    print(f"HH units by centroid: {per} (total {len(ids)})"); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "hh_units_v1.txt"), "w", encoding="utf-8").write(chr(10).join(ids) + chr(10)); return ids
def proximity(units, routes, dist):
    R = unary_union([proj(g) for g in routes.geom]).buffer(dist); out = []
    for r in units.itertuples():
        g = proj(r.geom); out.append(g.intersection(R).area / g.area if g.area > 0 else np.nan)
    print(f"route length {sum(proj(g).length for g in routes.geom)/1000:.1f} km, buffer {dist} m"); return np.array(out)
def grades(units, holc):
    H = [(str(g), proj(geom)) for g, geom in zip(holc.grade, holc.geom)]; out = []; cov = []
    for r in units.itertuples():
        g = proj(r.geom); a = {}
        for gr, hg in H:
            x = g.intersection(hg).area
            if x > 0: a[gr] = a.get(gr, 0) + x
        c = sum(a.values()) / g.area if g.area > 0 else 0; cov.append(c); out.append(max(a, key=a.get) if c >= 0.5 else "ungraded")
    print(f"HOLC coverage of units: median {np.median(cov):.2f}, {sum(c >= 0.5 for c in cov)} of {len(cov)} graded"); return out, cov
MINN = [8]  # T1 floor, set from --minn
def bb_contrast(y, mask_a, mask_b, draws=4000, seed=86):
    rng = np.random.default_rng(seed); y = np.asarray(y, float); ok = ~np.isnan(y); d = []
    if (mask_a & ok).sum() < MINN[0] or (mask_b & ok).sum() < MINN[0]:
        return dict(median=np.nan, lo=np.nan, hi=np.nan, Pr_pos=np.nan, verdict="TOO-THIN", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))
    if np.ptp(y[(mask_a | mask_b) & ok]) == 0:  # T1b
        return dict(median=0.0, lo=0.0, hi=0.0, Pr_pos=np.nan, verdict="NO-VARIATION", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))
    for _ in range(draws):
        w = rng.dirichlet(np.ones(ok.sum())); ya, yb = (mask_a & ok), (mask_b & ok)
        if w[ya[ok]].sum() == 0 or w[yb[ok]].sum() == 0: continue
        d.append(np.average(y[ya], weights=w[ya[ok]]) - np.average(y[yb], weights=w[yb[ok]]))
    d = np.array(d); pr = (d > 0).mean(); return dict(median=np.median(d), lo=np.percentile(d, 2.5), hi=np.percentile(d, 97.5), Pr_pos=pr, verdict="SUPPORTED" if pr >= 0.95 else ("SUPPORTED_NEG" if pr <= 0.05 else "UNRESOLVED"))
def run(units, holc, routes, hh_ids, indicator, dist, out):
    units = units.copy(); units["prox_share"] = proximity(units, routes, dist); units["grade"], units["holc_cov"] = grades(units, holc)
    units["hh"] = units.id.astype(str).isin(set(map(str, hh_ids)))
    units["indicator"] = units.id.astype(str).map(indicator) if indicator is not None else np.nan
    if indicator is not None: print(f"indicator range {units.indicator.min():.2f} .. {units.indicator.max():.2f}, {units.indicator.notna().sum()} units")
    g = units.grade.values; rows = []
    for var in ["prox_share", "indicator"]:
        if units[var].notna().sum() < 4: continue
        rows.append(dict(variable=var, contrast="HOLC D minus A+B", **bb_contrast(units[var], g == "D", np.isin(g, ["A", "B"]))))
        rows.append(dict(variable=var, contrast="HH minus non-HH", **bb_contrast(units[var], units.hh.values, ~units.hh.values)))
        rows.append(dict(variable=var, contrast="HOLC D minus C", **bb_contrast(units[var], g == "D", g == "C")))
    C = pd.DataFrame(rows); os.makedirs(out, exist_ok=True)
    units.drop(columns="geom").to_csv(os.path.join(out, "holc_routes_units_v1.csv"), index=False); C.round(4).to_csv(os.path.join(out, "holc_routes_contrasts_v1.csv"), index=False)
    print(units.groupby("grade").agg(n=("id", "size"), prox=("prox_share", "mean"), hh=("hh", "sum")).round(3).to_string()); print(C.round(3).to_string(index=False)); return units, C
def selftest():
    rng = np.random.default_rng(4); units = []; k = 0
    for i in range(6):
        for j in range(6): units.append(dict(id=f"u{k}", grade=None, geom=box(i * 500, j * 500, (i + 1) * 500, (j + 1) * 500))); k += 1
    U = pd.DataFrame(units)
    H = pd.DataFrame(dict(id=[0, 1, 2], grade=["D", "C", "A"], geom=[box(0, 0, 3000, 1000), box(0, 1000, 3000, 2000), box(0, 2000, 3000, 3000)]))
    Rt = pd.DataFrame(dict(id=[0], geom=[LineString([(0, 250), (3000, 250)])]))   # route runs through the D band
    hh = [f"u{k}" for k in range(0, 36) if (k % 6) == 0]                            # HH = the bottom row (y 0-500), inside D
    ind = pd.Series({f"u{k}": (90 if (k % 6) == 0 else 40) + rng.normal(0, 3) for k in range(36)})
    import tempfile; out = tempfile.mkdtemp(); keep = MINN[0]; MINN[0] = 6; units_out, C = run(U, H, Rt, hh, ind, 300, out); MINN[0] = keep  # fixture has 6 HH units
    assert (units_out.grade.value_counts()[["D", "C", "A"]] == 12).all(), units_out.grade.value_counts()
    d = C.set_index(["variable", "contrast"])
    assert d.loc[("prox_share", "HOLC D minus A+B"), "verdict"] == "SUPPORTED" and d.loc[("prox_share", "HH minus non-HH"), "verdict"] == "SUPPORTED"
    assert d.loc[("indicator", "HH minus non-HH"), "verdict"] == "SUPPORTED"
    print("selftest ok: area-weighted grades, 300 m route share, BB contrasts D vs A+B and HH vs non-HH recover the planted siting pattern (metric fixture, no projection)")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--units"); ap.add_argument("--units-from-holc", dest="units_from_holc", action="store_true"); ap.add_argument("--minn", type=int, default=8); ap.add_argument("--unit-id", default="GEOID"); ap.add_argument("--unit-wkt", default="wkt")
    ap.add_argument("--holc", required=True); ap.add_argument("--holc-grade", default="grade"); ap.add_argument("--routes", required=True); ap.add_argument("--route-wkt", default="wkt")
    ap.add_argument("--hh"); ap.add_argument("--hh-polys", dest="hh_polys"); ap.add_argument("--hh-names", dest="hh_names", default="Hudson Hill;Woodville;West Savannah;Ogeecheeton"); ap.add_argument("--all-roads", dest="all_roads", action="store_true"); ap.add_argument("--indicator"); ap.add_argument("--dist", type=float, default=300); ap.add_argument("--out", default="met"); ap.add_argument("--metric", action="store_true", help="inputs already in metres; skip the UTM projection"); a = ap.parse_args()
    if not a.metric: use_utm()
    MINN[0] = a.minn
    H = read_polys(a.holc, grade_col=a.holc_grade) if a.holc.lower().endswith((".geojson", ".json")) else read_polys(a.holc, a.unit_wkt, None, a.holc_grade)
    U = pd.DataFrame(dict(id=[f"holc_{g}_{i}_{hid}" for i, (g, hid) in enumerate(zip(H.grade, H.id))], grade=None, geom=list(H.geom))) if a.units_from_holc else read_polys(a.units, a.unit_wkt, a.unit_id)  # T2, polygon name kept
    if a.units_from_holc: print(f"T2: {len(U)} HOLC polygons are the units")
    R = read_routes(a.routes, a.route_wkt, not a.all_roads)
    hh = hh_from_polys(U, a.hh_polys, [x.strip() for x in a.hh_names.split(";") if x.strip()], a.out) if a.hh_polys else [l.strip() for l in open(a.hh, encoding="utf-8") if l.strip()]
    ind = None
    if a.indicator: I = pd.read_csv(a.indicator); print(f"indicator header: {list(I.columns)}"); ind = pd.Series(I.iloc[:, 1].values, index=I.iloc[:, 0].astype(str))
    run(U, H, R, hh, ind, a.dist, a.out)
