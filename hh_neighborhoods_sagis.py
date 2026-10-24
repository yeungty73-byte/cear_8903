r"""hh_neighborhoods_sagis.py v0.1 -- 2026-10-12 CEAR v1.0.19
Neighbourhood perimeters for the Harambee House communities from SAGIS (Savannah Area GIS) open data, through the public ArcGIS
Online search and FeatureServer query endpoints -- no key, no browser. Writes
    open_data/sagis/savannah_neighborhoods.geojson      every polygon of the layer, as served
    met/neighborhoods_sagis_v1.csv                      one row per polygon: name, area km2, centroid, bbox
    met/neighborhood_membership_v1.csv                  one row per site in --sites: the polygon it falls in (ray casting), distance to
                                                         the four named communities' centroids
The four target names are matched case-insensitively on substrings (hudson, woodville, ogeecheeton, west savannah); the script prints
every layer name that matched and every target that did not, so a different spelling in the layer is seen rather than silently dropped.
Usage: python hh_neighborhoods_sagis.py --sites met/sites.csv      (columns: site,lat,lon)
       python hh_neighborhoods_sagis.py --item <ArcGIS item id or FeatureServer URL> --sites ...   (skips the search)
"""
import os, sys, json, math, argparse, urllib.request, urllib.parse
import pandas as pd
SEARCH = "https://www.arcgis.com/sharing/rest/search"
TARGETS = {"hh": "hudson", "wv": "woodville", "og": "ogeecheeton", "ws": "west savannah"}

def get(url, params=None):
    if params: url = url + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=120) as r: return json.loads(r.read().decode("utf-8"))

def find_layer():
    for q in ('title:"Savannah Neighborhoods" owner:SAGIS', 'Savannah Neighborhoods SAGIS type:"Feature Service"', 'neighborhoods owner:SAGIS'):
        js = get(SEARCH, {"q": q, "f": "json", "num": 20})
        hits = [r for r in js.get("results", []) if r.get("type") == "Feature Service"]
        if hits:
            for h in hits: print(f"  candidate: {h['title']!r} owner={h.get('owner')} id={h['id']} url={h.get('url')}")
            return hits[0]["url"]
    raise SystemExit("no SAGIS feature service found by search; pass --item with the FeatureServer URL from data-sagis.opendata.arcgis.com")

def fetch_geojson(fs_url):
    base = fs_url if fs_url.rstrip("/").split("/")[-1].isdigit() else fs_url.rstrip("/") + "/0"
    feats, offset = [], 0
    while True:
        js = get(base + "/query", {"where": "1=1", "outFields": "*", "outSR": 4326, "f": "geojson", "resultOffset": offset, "resultRecordCount": 1000})
        feats += js.get("features", [])
        if not js.get("properties", {}).get("exceededTransferLimit") and len(js.get("features", [])) < 1000: break
        offset += 1000
    return {"type": "FeatureCollection", "features": feats}

def rings(geom):
    if geom["type"] == "Polygon": return [geom["coordinates"][0]]
    if geom["type"] == "MultiPolygon": return [p[0] for p in geom["coordinates"]]
    return []

def pip(lon, lat, ring):
    inside = False; n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][:2]; x2, y2 = ring[(i + 1) % n][:2]
        if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / ((y2 - y1) or 1e-12) + x1: inside = not inside
    return inside

def area_km2(ring):
    lat0 = sum(p[1] for p in ring) / len(ring); kx = 111.32 * math.cos(math.radians(lat0)); ky = 110.57
    a = 0.0
    for i in range(len(ring)):
        x1, y1 = ring[i][0] * kx, ring[i][1] * ky; x2, y2 = ring[(i + 1) % len(ring)][0] * kx, ring[(i + 1) % len(ring)][1] * ky
        a += x1 * y2 - x2 * y1
    return abs(a) / 2

def main(a):
    fs = a.item if a.item and a.item.startswith("http") else (get(f"https://www.arcgis.com/sharing/rest/content/items/{a.item}", {"f": "json"})["url"] if a.item else find_layer())
    gj = fetch_geojson(fs); os.makedirs("open_data/sagis", exist_ok=True); os.makedirs("met", exist_ok=True)
    json.dump(gj, open("open_data/sagis/savannah_neighborhoods.geojson", "w"))
    rows = []
    for f in gj["features"]:
        props = f.get("properties", {}); name = next((str(props[k]) for k in props if "name" in k.lower() and props[k]), str(props))
        rs = rings(f["geometry"]) if f.get("geometry") else []
        if not rs: continue
        pts = [p for r in rs for p in r]; cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        rows.append(dict(name=name, n_rings=len(rs), area_km2=round(sum(area_km2(r) for r in rs), 3), centroid_lat=round(cy, 6), centroid_lon=round(cx, 6),
                         lat_min=min(p[1] for p in pts), lat_max=max(p[1] for p in pts), lon_min=min(p[0] for p in pts), lon_max=max(p[0] for p in pts), _rings=rs))
    N = pd.DataFrame(rows); N.drop(columns="_rings").to_csv("met/neighborhoods_sagis_v1.csv", index=False)
    print(f"{len(N)} polygons from {fs}")
    match = {k: N[N.name.str.lower().str.contains(v)] for k, v in TARGETS.items()}
    for k, v in TARGETS.items(): print(f"  {k} ({v}): {list(match[k].name) or 'NO MATCH -- check the name column in met/neighborhoods_sagis_v1.csv'}")
    if a.sites and os.path.exists(a.sites):
        S = pd.read_csv(a.sites); out = []
        for _, srow in S.iterrows():
            inside = [r["name"] for _, r in N.iterrows() if any(pip(srow.lon, srow.lat, ring) for ring in r["_rings"])]
            d = {f"km_to_{k}": (round(math.hypot((srow.lon - m.centroid_lon.iloc[0]) * 111.32 * math.cos(math.radians(srow.lat)), (srow.lat - m.centroid_lat.iloc[0]) * 110.57), 2) if len(m) else None) for k, m in match.items()}
            out.append(dict(site=srow.site, lat=srow.lat, lon=srow.lon, inside=";".join(inside) or "none", **d))
        M = pd.DataFrame(out); M.to_csv("met/neighborhood_membership_v1.csv", index=False); print(M.to_string(index=False))
    print("wrote open_data/sagis/savannah_neighborhoods.geojson, met/neighborhoods_sagis_v1.csv" + (", met/neighborhood_membership_v1.csv" if a.sites else ""))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--item"); ap.add_argument("--sites"); main(ap.parse_args())
