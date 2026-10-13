r"""hh_osm_routes.py v0.1 -- 2026-10-13 CEAR v1.0.20
Kait's hypothesis, made testable with free routing: drivers who navigate with a consumer app are routed as a CAR, and a car
route from the Garden City gates to the interstates may run through the residential grid (Brampton Rd E of Main, Louisville Rd,
W Bay) where a heavy-goods-vehicle route would not. If the car and HGV routes differ exactly on the legacy streets, the
"app does not know it is a semi" mechanism is at least consistent with the network; if they coincide, it is not the mechanism.
Engine: OpenRouteService (OpenStreetMap data), profiles driving-car and driving-hgv, GeoJSON output, free key from
openrouteservice.org (set ORS_API_KEY). Optional second engine: a Valhalla server (auto vs truck costing) via --valhalla URL.
No Google Cloud Console quota is spent.
For every origin x destination x profile the script writes one row: distance_m, duration_s, metres inside each SAGIS
neighbourhood polygon (open_data/sagis/savannah_neighborhoods.geojson, hh/wv/og/ws), metres on each watched street name
(from the response's segment step names), and the full coordinate list to met/osm_routes_geom_v1.jsonl.
Usage: set ORS_API_KEY=...  then  python hh_osm_routes.py            (writes met/osm_routes_v1.csv)
       python hh_osm_routes.py --selftest                            (geometry and parsing only; no network)
Origins/destinations are the ones Google Routes was run on (met/route_times_v1.csv): gate-side points and the I-516 / I-16 / JDP
entries. Edit OD below if a coordinate is corrected -- GCT gate coordinates are still marked APPROXIMATE in hh_hourly_join.py.
"""
import os, sys, csv, json, math, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(HERE, "open_data", "sagis", "savannah_neighborhoods.geojson")
MET = os.path.join(HERE, "met")
NAMES = {"hh": "Hudson Hill", "wv": "Woodville", "og": "Ogeecheeton", "ws": "West Savannah"}   # substring match on layer names
WATCH = ["Brampton", "Louisville", "Bay St", "Augusta", "Dean Forest", "Main St", "Burnsed", "Foundation"]
OD = {  # name: (lat, lon)   APPROXIMATE gate points -- verify against hh_hourly_join.py / met/route_times_v1.csv before citing
    "gate3_brampton": (32.1329, -81.1485), "gate4_main": (32.1272, -81.1437), "gate8_sr25": (32.1214, -81.1368),
    "i516_wbay": (32.0894, -81.1363), "i16_exit160_sr307": (32.0566, -81.2008), "jdp_i95": (32.1694, -81.2242),
}
PAIRS = [(o, d) for o in ("gate3_brampton", "gate4_main", "gate8_sr25") for d in ("i516_wbay", "i16_exit160_sr307", "jdp_i95")]
PROFILES = ("driving-car", "driving-hgv")

def haversine(a, b):
    R = 6371000.0; la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))   # points are (lon, lat)
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def point_in_ring(pt, ring):
    x, y = pt; inside = False; n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][:2]; x2, y2 = ring[(i + 1) % n][:2]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-12) + x1:
            inside = not inside
    return inside

def point_in_poly(pt, geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for p in polys:
        if point_in_ring(pt, p[0]) and not any(point_in_ring(pt, hole) for hole in p[1:]): return True
    return False

def metres_inside(coords, geom, step=25.0):
    """Walk the line in `step`-metre samples; sum the sampled length whose midpoint lies inside geom."""
    tot = 0.0
    for a, b in zip(coords, coords[1:]):
        L = haversine(a, b); n = max(1, int(L // step))
        for k in range(n):
            f = (k + 0.5) / n
            if point_in_poly((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])), geom): tot += L / n
    return tot

def load_polys():
    if not os.path.exists(GEO): return {}
    gj = json.load(open(GEO, encoding="utf-8")); out = {}
    for f in gj["features"]:
        nm = " ".join(str(v) for v in f["properties"].values())
        for k, want in NAMES.items():
            if want.lower() in nm.lower(): out[k] = f["geometry"]
    return out

def ors(profile, o, d, key):
    url = f"https://api.openrouteservice.org/v2/directions/{profile}/geojson"
    body = json.dumps({"coordinates": [[o[1], o[0]], [d[1], d[0]]], "instructions": True}).encode()
    req = urllib.request.Request(url, data=body, headers={"Authorization": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)

def parse_ors(gj):
    f = gj["features"][0]; coords = f["geometry"]["coordinates"]; s = f["properties"]["summary"]
    steps = [st for seg in f["properties"].get("segments", []) for st in seg.get("steps", [])]
    return coords, s["distance"], s["duration"], steps

def street_metres(steps):
    out = {w: 0.0 for w in WATCH}
    for st in steps:
        nm = st.get("name", "") or ""
        for w in WATCH:
            if w.lower() in nm.lower(): out[w] += float(st.get("distance", 0.0))
    return out

def main():
    key = os.environ.get("ORS_API_KEY")
    if not key: sys.exit("set ORS_API_KEY first (free key at openrouteservice.org)")
    os.makedirs(MET, exist_ok=True); polys = load_polys()
    if not polys: print("WARNING: no SAGIS polygons matched; polygon columns will be blank")
    rows = []; gout = open(os.path.join(MET, "osm_routes_geom_v1.jsonl"), "w", encoding="utf-8")
    for o, d in PAIRS:
        for prof in PROFILES:
            try:
                gj = ors(prof, OD[o], OD[d], key)
            except urllib.error.HTTPError as e:
                print(f"  {o}->{d} {prof}: HTTP {e.code} {e.read()[:200]}"); continue
            coords, dist, dur, steps = parse_ors(gj)
            row = dict(origin=o, dest=d, profile=prof, distance_m=round(dist), duration_s=round(dur), n_points=len(coords))
            for k, g in polys.items(): row[f"m_in_{k}"] = round(metres_inside(coords, g))
            for w, m in street_metres(steps).items(): row[f"m_on_{w.replace(' ', '_')}"] = round(m)
            rows.append(row); gout.write(json.dumps({"origin": o, "dest": d, "profile": prof, "coords": coords}) + "\n")
            print(f"  {o:18s}->{d:18s} {prof:12s} {dist/1000:6.1f} km {dur/60:5.1f} min  "
                  + " ".join(f"{k}={row.get(f'm_in_{k}', '')}m" for k in polys))
            time.sleep(1.6)   # free tier: 40 requests/min
    gout.close()
    if rows:
        keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("origin", "dest", "profile"), k))
        with open(os.path.join(MET, "osm_routes_v1.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
        print(f"wrote met/osm_routes_v1.csv ({len(rows)} rows) and met/osm_routes_geom_v1.jsonl")
    # the test of the hypothesis, printed plainly
    by = {}
    for r in rows: by.setdefault((r["origin"], r["dest"]), {})[r["profile"]] = r
    for (o, d), pr in by.items():
        if len(pr) == 2:
            c, h = pr["driving-car"], pr["driving-hgv"]
            diff = {k: c[k] - h[k] for k in c if k.startswith("m_in_") or k.startswith("m_on_")}
            print(f"  {o}->{d}: car-hgv metres inside polygons/streets: " + ", ".join(f"{k[5:]}:{v:+d}" for k, v in diff.items() if v))

def selftest():
    sq = {"type": "Polygon", "coordinates": [[[-81.15, 32.12], [-81.14, 32.12], [-81.14, 32.13], [-81.15, 32.13], [-81.15, 32.12]]]}
    assert point_in_poly((-81.145, 32.125), sq) and not point_in_poly((-81.16, 32.125), sq)
    line = [[-81.16, 32.125], [-81.13, 32.125]]            # 2.83 km west-east, 1/3 of it inside the square
    L = haversine(line[0], line[1]); m = metres_inside(line, sq, step=10.0)
    assert abs(m / L - 1 / 3) < 0.02, (m, L)
    fake = {"features": [{"geometry": {"coordinates": line}, "properties": {"summary": {"distance": L, "duration": 300},
            "segments": [{"steps": [{"name": "Brampton Rd", "distance": 500}, {"name": "W Bay St", "distance": 700}, {"name": "I 516", "distance": 1600}]}]}}]}
    coords, dist, dur, steps = parse_ors(fake); sm = street_metres(steps)
    assert dist == L and dur == 300 and sm["Brampton"] == 500 and sm["Bay St"] == 700 and sm["Augusta"] == 0
    print("selftest passed (geometry, parsing; network not exercised)")

if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
