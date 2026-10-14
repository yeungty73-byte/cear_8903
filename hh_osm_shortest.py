r"""hh_osm_shortest.py v0.1 -- 2026-10-13 CEAR v1.0.20
The analysis behind any sentence about navigation profiles: shortest paths on the OpenStreetMap graph we hold
(open_data/osm/roads_bbox_v1.geojson from hh_osm_network.py), under a CAR cost and an HGV cost, from three gate-side points to two
interstate entries, with the metres each path spends on the streets the residents name. No key, no network: the graph is the file.
  car  : time at a class speed (motorway 100 ... residential 30, service 15 km/h); access=no/private excluded.
  hgv  : the same, except hgv=no/destination/delivery, maxweight, maxheight excluded; residential/service/unclassified at 0.6 x speed;
         hgv=designated at 1.3 x speed. (A caricature of a truck profile, but it moves in the direction every truck profile moves.)
Also reports whether the Brampton Road Connector exists in the graph at all (name or ref match), because a router cannot use a road
the map does not have. Writes met/osm_shortest_paths_v1.csv. Usage: python hh_osm_shortest.py [--selftest]
"""
import os, sys, json, math, heapq, csv, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
GJ = os.path.join(HERE, "open_data", "osm", "roads_bbox_v1.geojson"); OUT = os.path.join(HERE, "met", "osm_shortest_paths_v1.csv")
SPEED = {"motorway": 100, "motorway_link": 60, "trunk": 80, "trunk_link": 50, "primary": 60, "primary_link": 45, "secondary": 50,
         "secondary_link": 40, "tertiary": 40, "tertiary_link": 35, "residential": 30, "unclassified": 40, "service": 15}
OD = {"gate3_brampton": (-81.1485, 32.1329), "gate4_main": (-81.1437, 32.1272), "gate8_sr25": (-81.1368, 32.1214)}   # APPROXIMATE, as in hh_osm_routes.py
DEST = {"i516_wbay": (-81.1363, 32.0894), "i16_sr307": (-81.2008, 32.0566)}
WATCH = ["Louisville", "Brampton", "Main Street", "Bay Street", "Augusta", "Dean Forest", "Burnsed", "Lathrop"]

def hav(a, b):
    R = 6371000.0; la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def build(features):
    key = lambda c: (round(c[0], 6), round(c[1], 6))
    E = {"car": collections.defaultdict(list), "hgv": collections.defaultdict(list)}; N = {}
    for f in features:
        p = f["properties"]; hw = p.get("highway"); cs = f["geometry"]["coordinates"]
        if hw not in SPEED: continue
        oneway = p.get("oneway") in ("yes", "1", "true") or hw in ("motorway", "motorway_link")
        hgv = p.get("hgv", ""); name = p.get("name", "") or ""
        car_ok = p.get("access") not in ("no", "private")
        hgv_ok = car_ok and hgv not in ("no", "destination", "delivery") and not p.get("maxweight") and not p.get("maxheight")
        sp_h = SPEED[hw] * (1.3 if hgv == "designated" else 1.0) * (0.6 if hw in ("residential", "service", "unclassified") and hgv != "designated" else 1.0)
        for a, b in zip(cs, cs[1:]):
            ka, kb = key(a), key(b); N[ka] = a; N[kb] = b; L = hav(a, b)
            for u, v in ([(ka, kb)] if oneway else [(ka, kb), (kb, ka)]):
                if car_ok: E["car"][u].append((v, L / (SPEED[hw] / 3.6), L, name, hw))
                if hgv_ok: E["hgv"][u].append((v, L / (sp_h / 3.6), L, name, hw))
    return E, N

def nearest(E, N, prof, pt):
    return min(((hav(N[k], pt), k) for k in E[prof]), default=None)

def dijkstra(E, src, dst, prof):
    dist = {src: 0.0}; prev = {}; pq = [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == dst: break
        if d > dist.get(u, 1e18): continue
        for v, t, L, nm, hw in E[prof][u]:
            if d + t < dist.get(v, 1e18): dist[v] = d + t; prev[v] = (u, L, nm, hw); heapq.heappush(pq, (d + t, v))
    if dst not in dist: return None
    path, v = [], dst
    while v != src:
        u, L, nm, hw = prev[v]; path.append((nm, hw, L)); v = u
    return dist[dst], path[::-1]

def connector_present(features):
    hits = [(f["properties"].get("name"), f["properties"].get("ref"), f["properties"].get("highway")) for f in features
            if re.search(r"brampton.*connector|connector.*brampton", ((f["properties"].get("name") or "") + " " + (f["properties"].get("ref") or "")).lower())]
    legacy = collections.Counter((f["properties"].get("name"), f["properties"].get("ref"), f["properties"].get("highway")) for f in features
                                 if "brampton" in (f["properties"].get("name") or "").lower())
    return hits, legacy

def run(features, od=OD, dest=DEST):
    E, N = build(features); rows = []
    for o, op in od.items():
        for d, dp in dest.items():
            for prof in ("car", "hgv"):
                so, sd = nearest(E, N, prof, op), nearest(E, N, prof, dp); r = dijkstra(E, so[1], sd[1], prof)
                if not r: rows.append(dict(origin=o, dest=d, profile=prof, note="no path")); continue
                t, path = r; L = sum(x[2] for x in path)
                row = dict(origin=o, dest=d, profile=prof, snap_o_m=round(so[0]), snap_d_m=round(sd[0]), length_m=round(L), time_min=round(t / 60, 1),
                           residential_m=round(sum(x[2] for x in path if x[1] == "residential")))
                for w in WATCH: row["m_" + w.split()[0]] = round(sum(x[2] for x in path if w.lower() in x[0].lower()))
                rows.append(row)
    return rows

def main():
    gj = json.load(open(GJ, encoding="utf-8")); feats = gj["features"]
    hits, legacy = connector_present(feats)
    print(f"Brampton Road Connector in OSM graph: {'YES ' + str(hits) if hits else 'ABSENT'}; legacy Brampton Road ways: {dict(legacy)}")
    rows = run(feats); os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}, key=lambda k: (k not in ("origin", "dest", "profile"), k))); w.writeheader(); w.writerows(rows)
    for r in rows: print("  ", {k: v for k, v in r.items() if not (isinstance(v, int) and v == 0 and k.startswith("m_"))})
    same = all(a["length_m"] == b["length_m"] and a.get("m_Louisville") == b.get("m_Louisville") for a, b in zip(rows[::2], rows[1::2]) if "length_m" in a and "length_m" in b)
    print(f"car and hgv paths identical in length and Louisville metres on every pair: {same}; wrote {OUT}")

def selftest():
    # a 3-node graph: direct residential street tagged hgv=no vs a longer primary detour
    feats = [{"geometry": {"coordinates": [[-81.15, 32.10], [-81.14, 32.10]]}, "properties": {"highway": "residential", "name": "Louisville Road", "hgv": "no"}},
             {"geometry": {"coordinates": [[-81.15, 32.10], [-81.15, 32.11], [-81.14, 32.11], [-81.14, 32.10]]}, "properties": {"highway": "primary", "name": "Main Street"}}]
    rows = run(feats, od={"a": (-81.15, 32.10)}, dest={"b": (-81.14, 32.10)})
    car, hgv = rows
    assert car["m_Louisville"] > 0 and hgv["m_Louisville"] == 0 and hgv["m_Main"] > 0, rows
    print("selftest passed (hgv=no excluded for trucks, used by cars)")

if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
