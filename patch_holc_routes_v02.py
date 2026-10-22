# patch_holc_routes_v02.py -- 2026-10-21 CEAR v1.0.33 (turn 24). hh_holc_routes v0.1 -> v0.2 so that the siting-on test runs on the files the inventory
# already holds (redlining_inputs_t23.txt; D10): units = open_data\census\chatham_bg_2023_v1.geojson (id GEOID); HOLC = open_data\holc\savannah_holc_v1.geojson;
# routes = met\osm_routes_geom_v1.jsonl (ORS gate->I-516 routes, one JSON per line with 'coords') and/or open_data\osm\roads_bbox_v1.geojson filtered to
# designated truck roads (hgv in {designated, yes} or highway in {motorway, trunk, motorway_link, trunk_link}); HH = SAGIS neighbourhood polygons named on
# the command line, a unit being HH when its centroid falls inside one of them. Rules H1-H5 unchanged; H6 (new): the HH assignment by centroid is printed as a
# count per named neighbourhood, and a unit list is written to met\hh_units_v1.txt so the next run can take Kait's perimeters as --hh instead.
# Anchors are exact strings of v0.1; the patch refuses a second run. Test: python hh_holc_routes.py --selftest (unchanged fixture) and the v0.2 fixture.
import sys
p = "hh_holc_routes.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "def read_routes(" in s: raise SystemExit("already at v0.2; nothing to do")
a1 = "def proximity(units, routes, dist):"
b1 = '''def read_routes(path, wkt_col="wkt", hgv_filter=True):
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
        if nm.lower() in [n.lower() for n in names]: polys.append((nm, shape(f["geometry"])))
    found = sorted({nm for nm, _ in polys}); missing = [n for n in names if n.lower() not in [x.lower() for x in found]]
    print(f"HH polygons found: {found}; missing: {missing}")
    ids = []; per = {}
    for r in units.itertuples():
        c = r.geom.centroid
        for nm, pg in polys:
            if pg.contains(c): ids.append(str(r.id)); per[nm] = per.get(nm, 0) + 1; break
    print(f"HH units by centroid: {per} (total {len(ids)})"); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "hh_units_v1.txt"), "w", encoding="utf-8").write(chr(10).join(ids) + chr(10)); return ids
def proximity(units, routes, dist):'''
a2 = '    R = read_polys(a.routes, a.route_wkt); hh = [l.strip() for l in open(a.hh, encoding="utf-8") if l.strip()]'
b2 = '''    R = read_routes(a.routes, a.route_wkt, not a.all_roads)
    hh = hh_from_polys(U, a.hh_polys, [x.strip() for x in a.hh_names.split(";") if x.strip()], a.out) if a.hh_polys else [l.strip() for l in open(a.hh, encoding="utf-8") if l.strip()]'''
a3 = 'ap.add_argument("--hh", required=True)'
b3 = 'ap.add_argument("--hh"); ap.add_argument("--hh-polys", dest="hh_polys"); ap.add_argument("--hh-names", dest="hh_names", default="Hudson Hill;Woodville;West Savannah;Ogeecheeton"); ap.add_argument("--all-roads", dest="all_roads", action="store_true")'
a4 = 'hh_holc_routes.py v0.1 --'
b4 = 'hh_holc_routes.py v0.2 (routes from ORS .jsonl or a filtered roads GeoJSON; HH by centroid in named SAGIS polygons, H6) -- v0.1 --'
for a in (a1, a2, a3, a4):
    if s.count(a) != 1: raise SystemExit(f"anchor count {s.count(a)} (need 1): {a[:60]}")
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace(a3, b3, 1).replace(a4, b4, 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_holc_routes v0.2")
