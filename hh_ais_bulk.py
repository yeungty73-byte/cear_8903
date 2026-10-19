r"""hh_ais_bulk.py v0.1 -- 2026-10-19 CEAR v1.0.31. NOAA/BOEM/USCG AIS for the Savannah frame without AccessAIS.
Why (rule before run, METHOD_NOTES FO): the third AccessAIS screenshot gives 852 sq mi x 2020-2025 = 15.28 GB, i.e. about 2.55 GB
per calendar year, above the 2 GB per-order cap, one active order per address, 14 days or five downloads per order (AccessAIS help).
Three routes, indexed before any byte is mirrored (directive 21):
  R-A  AccessAIS half-year orders: about 12 sequential orders; manual; the clip is theirs, the schedule is ours.
  R-B  bulk daily national files (coast.noaa.gov/htdata/CMSP/AISDataHandler/<year>/, CSV.zst since 2015; 2024 = 366 files, 83.7 GB
       compressed, 2025 = 365 files, 81.5 GB): stream one day, keep rows inside the frame, aggregate to hour x vessel class, delete.
       Kept share about 15.28 GB over ~500 GB streamed = 3 per cent; disk never holds more than one day.
  R-C  annual transit-count GeoTIFF (ais-transit-count-<year>.tif, 100 m cells, Azure blob): six files, windowed read of the frame only.
Order of execution: index -> transit (cheap, annual, spatial covariate for the heavy-dose and vessel-SO2 contrasts) -> clip (hourly,
the daily link). Nothing here runs without --go; without it every subcommand prints its plan and byte budget.
Frame (FN): top-left -81.25, 32.25; bottom-right -80.55, 31.85.  Classes (VesselType, AIS codes): cargo 70-79, tanker 80-89,
tug/tow 31,32,52, passenger 60-69, other.
Usage: python hh_ais_bulk.py index --years 2020 2025 [--go]
       python hh_ais_bulk.py transit --years 2020 2025 [--go]
       python hh_ais_bulk.py clip --year 2024 [--days 2024-01-01 2024-01-31] [--go]
       python hh_ais_bulk.py --selftest
stdlib + pandas + numpy; zstandard (pip) or the zstd CLI for R-B; rasterio for R-C (optional).
"""
import os, re, io, sys, csv, json, argparse, datetime as dt, subprocess, tempfile, urllib.request
import numpy as np, pandas as pd
FRAME = dict(lon_min=-81.25, lon_max=-80.55, lat_min=31.85, lat_max=32.25)
BASE = "https://coast.noaa.gov/htdata/CMSP/AISDataHandler/{y}/"
TIF = "https://ocmgeodatastor1.blob.core.windows.net/marinecadastre/ais/aistransit/ais-transit-count-{y}.tif"
OUT = "met"
def vclass(code):
    try: c = int(float(code))
    except Exception: return "other"
    if 70 <= c <= 79: return "cargo"
    if 80 <= c <= 89: return "tanker"
    if c in (31, 32, 52): return "tugtow"
    if 60 <= c <= 69: return "passenger"
    return "other"
def in_frame(lat, lon, f=FRAME):
    return (lat >= f["lat_min"]) & (lat <= f["lat_max"]) & (lon >= f["lon_min"]) & (lon <= f["lon_max"])
def parse_listing(html, year):
    rows = []
    for m in re.finditer(r'href="([^"]*AIS_%d_\d\d_\d\d\.(?:zip|csv\.zst|csv\.zip|zst))"' % year, html):
        rows.append(dict(year=year, file=os.path.basename(m.group(1)), url=m.group(1) if m.group(1).startswith("http") else BASE.format(y=year) + m.group(1)))
    tot = re.search(r"total size[^0-9]*([\d.]+)\s*GB", html, re.I)
    return pd.DataFrame(rows), (float(tot.group(1)) if tot else np.nan)
def cmd_index(a):
    recs = []; frames = []
    for y in range(a.years[0], a.years[1] + 1):
        if not a.go: print(f"[plan] GET {BASE.format(y=y)} (listing HTML only, no data bytes)"); continue
        html = urllib.request.urlopen(BASE.format(y=y), timeout=60).read().decode("utf-8", "ignore")
        D, tot = parse_listing(html, y); frames.append(D); recs.append(dict(year=y, files=len(D), listed_total_gb=tot))
        print(f"{y}: {len(D)} daily files, listed total {tot} GB")
    if a.go:
        os.makedirs(OUT, exist_ok=True); pd.concat(frames).to_csv(os.path.join(OUT, "ais_bulk_index_v1.csv"), index=False)
        S = pd.DataFrame(recs); S["est_frame_gb"] = (S.listed_total_gb * 0.03).round(2); S.to_csv(os.path.join(OUT, "ais_bulk_index_summary_v1.csv"), index=False); print(S.to_string(index=False))
def cmd_transit(a):
    for y in range(a.years[0], a.years[1] + 1):
        url = TIF.format(y=y)
        if not a.go: print(f"[plan] windowed read of {url} over the frame; expected a few MB"); continue
        import rasterio; from rasterio.windows import from_bounds
        with rasterio.open(url) as src:
            w = from_bounds(FRAME["lon_min"], FRAME["lat_min"], FRAME["lon_max"], FRAME["lat_max"], src.transform) if src.crs and src.crs.to_epsg() == 4326 else None
            if w is None:
                from rasterio.warp import transform_bounds
                b = transform_bounds("EPSG:4326", src.crs, FRAME["lon_min"], FRAME["lat_min"], FRAME["lon_max"], FRAME["lat_max"]); w = from_bounds(*b, src.transform)
            arr = src.read(1, window=w); tr = src.window_transform(w); prof = src.profile; prof.update(height=arr.shape[0], width=arr.shape[1], transform=tr)
            os.makedirs(OUT, exist_ok=True); fp = os.path.join(OUT, f"ais_transit_{y}_frame_v1.tif")
            with rasterio.open(fp, "w", **prof) as dst: dst.write(arr, 1)
            nod = prof.get("nodata"); v = arr[arr != nod] if nod is not None else arr.ravel()
            print(f"{y}: {arr.shape} cells, sum {int(np.nansum(v))}, p50 {np.nanpercentile(v,50):.0f}, p99 {np.nanpercentile(v,99):.0f} -> {fp}")
def aggregate(df):
    df = df.copy(); df["t"] = pd.to_datetime(df["BaseDateTime"], errors="coerce", utc=True); df = df.dropna(subset=["t"])
    df["LAT"] = pd.to_numeric(df["LAT"], errors="coerce"); df["LON"] = pd.to_numeric(df["LON"], errors="coerce")
    df = df[in_frame(df["LAT"], df["LON"])]
    df["cls"] = df["VesselType"].map(vclass); df["hour"] = df["t"].dt.floor("h"); df["moving"] = pd.to_numeric(df.get("SOG", 0), errors="coerce").fillna(0) >= 0.5
    g = df.groupby(["hour", "cls"]).agg(points=("MMSI", "size"), vessels=("MMSI", "nunique"), moving_points=("moving", "sum")).reset_index()
    return g
def stream_zst(fp):
    try:
        import zstandard as zstd
        with open(fp, "rb") as fh: yield from io.TextIOWrapper(zstd.ZstdDecompressor().stream_reader(fh), encoding="utf-8", errors="ignore")
    except ImportError:
        p = subprocess.Popen(["zstd", "-dc", fp], stdout=subprocess.PIPE); yield from io.TextIOWrapper(p.stdout, encoding="utf-8", errors="ignore")
def clip_file(fp, chunk=500000):
    it = stream_zst(fp) if fp.endswith(".zst") else open(fp, encoding="utf-8", errors="ignore")
    parts = [aggregate(c) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType"})]
    g = pd.concat(parts) if parts else pd.DataFrame(columns=["hour", "cls", "points", "vessels", "moving_points"])
    return g.groupby(["hour", "cls"], as_index=False).agg(points=("points", "sum"), vessels=("vessels", "max"), moving_points=("moving_points", "sum"))
def cmd_clip(a):
    idx = os.path.join(OUT, "ais_bulk_index_v1.csv")
    if not os.path.exists(idx): raise SystemExit("run index --go first (directive 21: index before mirroring)")
    I = pd.read_csv(idx); I = I[I.year == a.year]
    if a.days:
        d0, d1 = [dt.date.fromisoformat(x) for x in a.days]; I = I[I.file.str.extract(r"AIS_(\d{4}_\d\d_\d\d)")[0].map(lambda s: d0 <= dt.date.fromisoformat(s.replace("_", "-")) <= d1)]
    out = os.path.join(OUT, f"ais_hourly_{a.year}_v1.csv"); done = set(pd.read_csv(out).source.unique()) if os.path.exists(out) else set()
    todo = [r for r in I.itertuples() if r.file not in done]
    print(f"{a.year}: {len(I)} files in scope, {len(done)} done, {len(todo)} to stream; one file on disk at a time")
    if not a.go: return
    for r in todo:
        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, r.file); urllib.request.urlretrieve(r.url, fp); g = clip_file(fp); g["source"] = r.file
            g.to_csv(out, mode="a", header=not os.path.exists(out), index=False); print(f"  {r.file}: {int(g.points.sum())} frame points in {len(g)} hour x class rows")
def selftest():
    rng = np.random.default_rng(3); n = 4000
    lat = np.r_[rng.uniform(31.9, 32.2, n // 2), rng.uniform(30, 31, n // 2)]; lon = np.r_[rng.uniform(-81.2, -80.6, n // 2), rng.uniform(-82, -81.5, n // 2)]
    t = pd.Timestamp("2024-03-01", tz="UTC") + pd.to_timedelta(rng.integers(0, 86400, n), "s")
    D = pd.DataFrame(dict(MMSI=rng.integers(1, 40, n), BaseDateTime=t.strftime("%Y-%m-%dT%H:%M:%S"), LAT=lat, LON=lon, SOG=rng.choice([0.0, 8.0], n), VesselType=rng.choice([70, 80, 31, 60, 0], n)))
    td = tempfile.mkdtemp(); fp = os.path.join(td, "AIS_2024_03_01.csv"); D.to_csv(fp, index=False)
    g = clip_file(fp, chunk=700)
    assert int(g.points.sum()) == n // 2, ("frame filter", int(g.points.sum()))
    assert set(g.cls) == {"cargo", "tanker", "tugtow", "passenger", "other"} and g.hour.nunique() == 24
    assert (g.vessels <= 39).all() and int(g.moving_points.sum()) == int((D.SOG[:n // 2] >= 0.5).sum())
    html = '<a href="AIS_2024_01_01.zip">x</a> <a href="AIS_2024_01_02.zip">y</a> total size to download all the files is 83.7GB'
    L, tot = parse_listing(html, 2024); assert len(L) == 2 and tot == 83.7 and L.url.iloc[0].startswith(BASE.format(y=2024))
    assert vclass("75") == "cargo" and vclass("x") == "other" and vclass(52) == "tugtow"
    print("selftest ok: frame filter exact, 5 classes x 24 hours, moving share, listing parser, class map; no network touched")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", nargs="?", choices=["index", "transit", "clip"]); ap.add_argument("--years", nargs=2, type=int, default=[2020, 2025])
    ap.add_argument("--year", type=int, default=2024); ap.add_argument("--days", nargs=2); ap.add_argument("--go", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest()
    elif a.cmd == "index": cmd_index(a)
    elif a.cmd == "transit": cmd_transit(a)
    elif a.cmd == "clip": cmd_clip(a)
    else: ap.print_help()
