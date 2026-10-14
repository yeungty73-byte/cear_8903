r"""hh_osm_network.py v0.1.1 -- 2026-10-13 CEAR v1.0.20
Free data grab: the OpenStreetMap road network around the terminal and the four communities, with every tag a truck-routing
engine reads (highway class, hgv=, maxweight=, maxheight=, access=, lanes, maxspeed, name). Source: Overpass API (no key).
Output: open_data/osm/roads_bbox_v1.geojson and met/osm_roads_v1.csv (one row per way with length and metres inside each SAGIS
polygon when open_data/sagis/savannah_neighborhoods.geojson exists). Prints, per community, the streets carrying an explicit
truck restriction -- the map's side of Kait's hypothesis: no hgv=/maxweight tags on the residential grid means a car router and
an HGV router see the same streets.
v0.1.1: the public server returned 504 on the full box. The server and box are now environment variables, the query carries a
60 s timeout, and on failure the script retries once on the next mirror, then on a half-size box, before giving up.
Usage: python hh_osm_network.py --selftest
       python hh_osm_network.py                                  (default box, mirror cascade)
       set OSM_BBOX=32.08,-81.18,32.15,-81.10 && python hh_osm_network.py     (south,west,north,east; smaller box)
       set OSM_SERVER=https://overpass.kumi.systems/api/interpreter && python hh_osm_network.py
"""
import os, sys, csv, json, math, time, urllib.request, urllib.parse, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_GJ = os.path.join(HERE, "open_data", "osm", "roads_bbox_v1.geojson"); OUT_CSV = os.path.join(HERE, "met", "osm_roads_v1.csv")
GEO = os.path.join(HERE, "open_data", "sagis", "savannah_neighborhoods.geojson")
BBOX = tuple(float(x) for x in os.environ.get("OSM_BBOX", "32.05,-81.22,32.18,-81.08").split(","))
SERVERS = [os.environ["OSM_SERVER"]] if os.environ.get("OSM_SERVER") else [
    "https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter"]
NAMES = {"hh": "Hudson Hill", "wv": "Woodville", "og": "Ogeecheeton", "ws": "West Savannah"}
TAGS = ["name", "highway", "hgv", "maxweight", "maxheight", "maxspeed", "lanes", "oneway", "access", "ref", "surface"]
QUERY = """[out:json][timeout:60];
(way["highway"~"^(motorway|motorway_link|trunk|trunk_link|primary|primary_link|secondary|secondary_link|tertiary|tertiary_link|residential|unclassified|service)$"]({s},{w},{n},{e}););
out body; >; out skel qt;"""

def haversine(a, b):
    R = 6371000.0; la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def point_in_ring(pt, ring):
    x, y = pt; inside = False; n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][:2]; x2, y2 = ring[(i + 1) % n][:2]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-12) + x1: inside = not inside
    return inside

def point_in_poly(pt, geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return any(point_in_ring(pt, p[0]) and not any(point_in_ring(pt, h) for h in p[1:]) for p in polys)

def metres_inside(coords, geom, step=25.0):
    tot = 0.0
    for a, b in zip(coords, coords[1:]):
        L = haversine(a, b); k = max(1, int(L // step))
        tot += sum(L / k for j in range(k) if point_in_poly((a[0] + (j + .5) / k * (b[0] - a[0]), a[1] + (j + .5) / k * (b[1] - a[1])), geom))
    return tot

def parse_overpass(data):
    nodes = {el["id"]: (el["lon"], el["lat"]) for el in data["elements"] if el["type"] == "node"}
    ways = []
    for el in data["elements"]:
        if el["type"] != "way": continue
        coords = [nodes[i] for i in el.get("nodes", []) if i in nodes]
        if len(coords) >= 2: ways.append(dict(id=el["id"], coords=coords, tags=el.get("tags", {})))
    return ways

def load_polys():
    if not os.path.exists(GEO): return {}
    out = {}
    for f in json.load(open(GEO, encoding="utf-8"))["features"]:
        nm = " ".join(str(v) for v in f["properties"].values()).lower()
        for k, want in NAMES.items():
            if want.lower() in nm: out[k] = f["geometry"]
    return out

def rows_from(ways, polys):
    rows = []
    for w in ways:
        L = sum(haversine(a, b) for a, b in zip(w["coords"], w["coords"][1:]))
        r = dict(id=w["id"], length_m=round(L)); r.update({t: w["tags"].get(t, "") for t in TAGS})
        for k, g in polys.items(): r[f"m_in_{k}"] = round(metres_inside(w["coords"], g))
        r["truck_restricted"] = bool(w["tags"].get("hgv") in ("no", "destination", "delivery") or w["tags"].get("maxweight") or w["tags"].get("maxheight"))
        rows.append(r)
    return rows

def fetch(bbox):
    s, w_, n, e = bbox
    body = urllib.parse.urlencode({"data": QUERY.format(s=s, w=w_, n=n, e=e)}).encode()
    last = None
    for url in SERVERS:
        try:
            print(f"  query {url} box {bbox} ...")
            with urllib.request.urlopen(urllib.request.Request(url, data=body, headers={"User-Agent": "cear_8903 hh_osm_network.py"}), timeout=90) as r:
                return json.load(r), bbox
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as ex:
            last = ex; print(f"    failed: {ex}"); time.sleep(5)
    s, w_, n, e = bbox; half = (s + (n - s) * 0.25, w_ + (e - w_) * 0.25, n - (n - s) * 0.25, e - (e - w_) * 0.25)
    if half != bbox and (n - s) > 0.04:
        print("  all mirrors failed; retrying on the inner half-size box"); return fetch(half)
    raise SystemExit(f"Overpass unavailable: {last}")

def main():
    data, used = fetch(BBOX)
    ways = parse_overpass(data); polys = load_polys(); rows = rows_from(ways, polys)
    os.makedirs(os.path.dirname(OUT_GJ), exist_ok=True); os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    gj = {"type": "FeatureCollection", "bbox_used": used, "features": [{"type": "Feature", "geometry": {"type": "LineString", "coordinates": w["coords"]},
          "properties": dict(id=w["id"], **w["tags"])} for w in ways]}
    json.dump(gj, open(OUT_GJ, "w", encoding="utf-8"))
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    print(f"{len(ways)} ways, {sum(r['length_m'] for r in rows)/1000:.1f} km in box {used}; {sum(r['truck_restricted'] for r in rows)} with an explicit truck restriction")
    for k in polys:
        inside = [r for r in rows if r.get(f"m_in_{k}", 0) > 0]; res = [r for r in inside if r["truck_restricted"]]
        print(f"  {k}: {len(inside)} ways / {sum(r[f'm_in_{k}'] for r in inside)/1000:.1f} km inside; truck-restricted: {len(res)} "
              + ("(" + ", ".join(sorted({r['name'] for r in res if r['name']})) + ")" if res else "-- none tagged"))
    print(f"wrote {OUT_GJ} and {OUT_CSV}")

def selftest():
    data = {"elements": [{"type": "node", "id": 1, "lon": -81.16, "lat": 32.125}, {"type": "node", "id": 2, "lon": -81.13, "lat": 32.125},
            {"type": "way", "id": 10, "nodes": [1, 2], "tags": {"highway": "residential", "name": "Louisville Rd", "hgv": "no"}},
            {"type": "way", "id": 11, "nodes": [1, 2], "tags": {"highway": "primary", "name": "W Bay St"}}]}
    ways = parse_overpass(data); assert len(ways) == 2
    sq = {"type": "Polygon", "coordinates": [[[-81.15, 32.12], [-81.14, 32.12], [-81.14, 32.13], [-81.15, 32.13], [-81.15, 32.12]]]}
    rows = rows_from(ways, {"hh": sq})
    assert rows[0]["truck_restricted"] and not rows[1]["truck_restricted"]
    assert abs(rows[0]["m_in_hh"] / rows[0]["length_m"] - 1 / 3) < 0.03, rows[0]
    print("selftest passed (parsing, geometry; Overpass not called)")

if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
