import os, re, sys, io, zipfile, time
import requests, pandas as pd

# NOAA HMS smoke polygons -> was each site under analysed smoke on given dates?  (event classification, not deletion)
# Source: NOAA OSPO Hazard Mapping System; daily shapefiles hms_smokeYYYYMMDD.zip with a Density attribute
# (Light/Medium/Heavy). The directory layout under the archive root is discovered by listing, not assumed.
# HMS is analyst-drawn from daytime imagery; smoke aloft may not reach the ground - treat as a flag, not proof.
D = r"C:\Users\TimothyLeung" + "\\"
ROOT = "https://satepsanone.nesdis.noaa.gov/pub/FIRE/web/HMS/Smoke_Polygons/Shapefile/"
SITES = {"ogeecheeton": (32.058014, -81.12940), "hudson": (32.090885, -81.12134), "woodville": (32.088720, -81.14223),
         "tybee": (31.994675, -80.84849)}
DEFAULT_DATES = ["2025-06-01", "2025-06-02", "2025-06-03", "2025-11-20", "2025-12-28", "2026-01-02", "2026-02-03",
                 "2026-03-22", "2026-03-25", "2026-04-23", "2026-04-24", "2026-04-26", "2026-07-31", "2026-08-26",
                 "2026-08-29"]
OUT = D + "events"
_index = {}


def listing(url):
    if url not in _index:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        _index[url] = re.findall(r'href="([^"?/][^"]*)"', r.text)
        time.sleep(0.5)
    return _index[url]


def find_zip(day):
    name = f"hms_smoke{day.strftime('%Y%m%d')}.zip"
    stack = [ROOT + f"{day.year}/"]
    for _ in range(3):  # descend at most 3 levels (e.g. year/month/)
        nxt = []
        for u in stack:
            try:
                items = listing(u)
            except Exception:
                continue
            if name in items:
                return u + name
            nxt += [u + i for i in items if i.endswith("/") and (i.strip("/") in (f"{day.month:02d}", str(day.month)))]
        stack = nxt
    return None


def main():
    import geopandas as gpd
    from shapely.geometry import Point
    dates = sys.argv[1:] or DEFAULT_DATES
    os.makedirs(OUT, exist_ok=True)
    pts = gpd.GeoDataFrame({"site": list(SITES)}, geometry=[Point(lo, la) for la, lo in SITES.values()], crs=4326)
    rows = []
    for ds in dates:
        day = pd.Timestamp(ds)
        url = find_zip(day)
        if not url:
            print(f" {ds}: no HMS smoke file found under {ROOT}{day.year}/")
            rows += [{"date": ds, "site": s, "smoke": "file not found"} for s in SITES]
            continue
        z = requests.get(url, timeout=120)
        z.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(z.content)) as zf:
            zf.extractall(os.path.join(OUT, f"hms_{day:%Y%m%d}"))
        shp = [f for f in os.listdir(os.path.join(OUT, f"hms_{day:%Y%m%d}")) if f.endswith(".shp")]
        g = gpd.read_file(os.path.join(OUT, f"hms_{day:%Y%m%d}", shp[0]))
        g = g.set_crs(4326, allow_override=True) if g.crs is None else g.to_crs(4326)
        dcol = next((c for c in g.columns if c.lower() == "density"), None)
        hit = gpd.sjoin(pts, g, predicate="within", how="left")
        for s, h in hit.groupby("site"):
            dens = sorted(set(h[dcol].dropna().astype(str))) if dcol else (["polygon"] if h.index_right.notna().any() else [])
            rows.append({"date": ds, "site": s, "smoke": ",".join(dens) if dens else "none"})
        print(f" {ds}: " + " | ".join(f"{r['site']}={r['smoke']}" for r in rows[-len(SITES):]))
        time.sleep(0.5)
    T = pd.DataFrame(rows).pivot(index="date", columns="site", values="smoke")
    T.to_csv(os.path.join(OUT, "hms_smoke_flags.csv"))
    print(f"\nwrote {OUT}\\hms_smoke_flags.csv")


if __name__ == "__main__":
    main()
