import os, re, sys, glob, json, datetime as dt
import numpy as np, pandas as pd

def env(name):
    v = os.environ.get(name)
    if v:
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            v = winreg.QueryValueEx(k, name)[0]
            if v:
                os.environ[name] = v
            return v
    except Exception:
        return None

D = r"C:\Users\TimothyLeung" + "\\"
BOX = (-81.40, 31.85, -80.83, 32.25)  # W, S, E, N
TZ = "America/New_York"
# Quality screens from the product documentation:
# TEMPO user guide: main_data_quality_flag == 0; eff_cloud_fraction < 0.2 (< 0.1 strictest). L3 is gridded from all
# L2 pixels without filtering, so L2 recommendations apply to L3.
# TEMPO Pandora validation (Ghahremanloo et al. 2025, JGR-A): accuracy lowest at SZA 70-80 deg -> solar_zenith_angle < TEMPO_SZA.
# S5P NO2 Product Readme: qa_value > 0.75 for the tropospheric column.
TEMPO_CLOUD = float(os.environ.get("TEMPO_CLOUD", 0.2))
TEMPO_SZA = float(os.environ.get("TEMPO_SZA", 70))
TROPOMI_QA = 0.75
MATCH_MIN = 30
COLL = {"tempo": "C3685896708-LARC_CLOUD", "tropomi": "C2089270961-GES_DISC"}
CHUNK_DAYS = 7
# Global attributes that may carry the processor identity; the first one present is recorded per granule.
VERSION_ATTRS = ("processing_version", "product_version", "algorithm_version", "ProductionDateTime", "version_id")

def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

def fetch(p, start, end):
    from harmony import BBox, Client, Collection, Request
    tok = env("EARTHDATA_TOKEN")
    client = Client(token=tok) if tok else Client()
    raw = D + f"sat_{p}\\raw"
    os.makedirs(raw, exist_ok=True)
    log = D + f"sat_{p}\\fetched.json"
    done = set(json.load(open(log))) if os.path.exists(log) else set()
    d0, d1 = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    while d0 <= d1:
        e = min(d0 + dt.timedelta(days=CHUNK_DAYS - 1), d1)
        key = f"{d0}_{e}"
        if key in done:
            print(f"  {p} {key}: already fetched")
        else:
            req = Request(collection=Collection(id=COLL[p]), spatial=BBox(*BOX),
                          temporal={"start": dt.datetime.combine(d0, dt.time()),
                                    "stop": dt.datetime.combine(e + dt.timedelta(days=1), dt.time())})
            try:
                job = client.submit(req)
                client.wait_for_processing(job, show_progress=False)
                files = [f.result() for f in client.download_all(job, directory=raw, overwrite=False)]
                print(f"  {p} {key}: {client.status(job).get('status')} | {len(files)} files")
                done.add(key)
                json.dump(sorted(done), open(log, "w"))
            except Exception as ex:
                print(f"  {p} {key}: FAILED {str(ex)[:250]}")
        d0 = e + dt.timedelta(days=1)

def inbox(lat, lon):
    return (lon >= BOX[0]) & (lon <= BOX[2]) & (lat >= BOX[1]) & (lat <= BOX[3])

def version_of(f):
    """Processor identity of one granule from global attributes only (no data read)."""
    import netCDF4
    try:
        with netCDF4.Dataset(f) as nc:
            for a in VERSION_ATTRS:
                if a in nc.ncattrs():
                    return str(getattr(nc, a))[:40]
    except Exception:
        pass
    return ""

def read_tempo(f):
    import netCDF4
    with netCDF4.Dataset(f) as nc:
        t = nc.variables["time"]
        when = netCDF4.num2date(t[:], t.units, only_use_cftime_datetimes=False, only_use_python_datetimes=True)
        lat, lon = nc.variables["latitude"][:], nc.variables["longitude"][:]
        pr, sd, ge = nc.groups["product"], nc.groups["support_data"], nc.groups["geolocation"]
        v = pr.variables["vertical_column_troposphere"]
        vcd, flag = v[:], pr.variables["main_data_quality_flag"][:]
        ecf, sza = sd.variables["eff_cloud_fraction"][:], ge.variables["solar_zenith_angle"][:]
        units = getattr(v, "units", "")
    out = []
    LON, LAT = np.meshgrid(lon, lat)
    for k in range(vcd.shape[0]):
        ts = pd.Timestamp(when[k])
        ts = ts.tz_localize("UTC") if ts.tzinfo is None else ts.tz_convert("UTC")
        f_ = lambda a: np.ma.filled(a[k].astype(float), np.nan).ravel()
        out.append(pd.DataFrame({"time_utc": ts, "lat": LAT.ravel(), "lon": LON.ravel(), "no2_trop": f_(vcd),
                                 "flag": f_(flag), "cloud": f_(ecf), "sza": f_(sza)}))
    df = pd.concat(out, ignore_index=True)
    df["good"] = (df.flag == 0) & (df.cloud < TEMPO_CLOUD) & (df.sza < TEMPO_SZA) & df.no2_trop.notna()
    return df, units

def read_tropomi(f):
    import netCDF4
    with netCDF4.Dataset(f) as nc:
        g = nc.groups["PRODUCT"]
        v = g.variables["nitrogendioxide_tropospheric_column"]
        fac = float(getattr(v, "multiplication_factor_to_convert_to_molecules_percm2", np.nan))
        lat = np.ma.filled(g.variables["latitude"][0].astype(float), np.nan)
        lon = np.ma.filled(g.variables["longitude"][0].astype(float), np.nan)
        no2 = np.ma.filled(v[0].astype(float), np.nan)
        qa = np.ma.filled(g.variables["qa_value"][0].astype(float), np.nan)
        tu = g.variables["time_utc"][0]
        units = getattr(v, "units", "")
    tl = pd.to_datetime(pd.Series([str(x) for x in np.ravel(tu)]), utc=True, errors="coerce").values
    T = np.repeat(tl, lat.shape[1]) if lat.ndim == 2 else tl
    df = pd.DataFrame({"time_utc": pd.to_datetime(T, utc=True), "lat": lat.ravel(), "lon": lon.ravel(),
                       "no2_trop": no2.ravel() * (fac if np.isfinite(fac) else 1.0), "qa": qa.ravel()})
    df["good"] = (df.qa > TROPOMI_QA) & df.no2_trop.notna()
    return df, ("molecules/cm2 (converted)" if np.isfinite(fac) else units)

def load(p):
    outp = D + f"sat_{p}\\pixels.csv.gz"
    if not os.path.exists(outp):
        return None
    a = pd.read_csv(outp, compression="gzip")
    # format="mixed": TROPOMI rows written at different times carry and omit fractional seconds.
    a["time_utc"] = pd.to_datetime(a.time_utc, format="mixed", utc=True, errors="coerce")
    bad = int(a.time_utc.isna().sum())
    if bad:
        print(f"  {p}: {bad} rows with unparsable timestamps dropped")
        a = a.dropna(subset=["time_utc"])
    a["time_local"] = a.time_utc.dt.tz_convert(TZ)
    a["date_local"], a["hour_local"] = a.time_local.dt.date, a.time_local.dt.hour
    return a

def versions(p):
    """Per-granule processor table (sat_<p>\\versions.csv); only unseen granules are opened."""
    raw = sorted(glob.glob(D + f"sat_{p}\\raw\\*.nc*"))
    vf = D + f"sat_{p}\\versions.csv"
    old = pd.read_csv(vf) if os.path.exists(vf) else pd.DataFrame(columns=["file", "version", "name_token"])
    seen = set(old.file)
    rows = []
    for f in raw:
        b = os.path.basename(f)
        if b in seen:
            continue
        m = re.search(r"_(\d{2}_\d{6})_", b) if p == "tropomi" else re.search(r"_(V\d{2})_", b)
        rows.append({"file": b, "version": version_of(f), "name_token": m.group(1) if m else ""})
    v = pd.concat([old, pd.DataFrame(rows)], ignore_index=True) if rows else old
    v["version"], v["name_token"] = v.version.fillna("").astype(str), v.name_token.fillna("").astype(str)
    v.to_csv(vf, index=False)
    print(f"  {p} processor versions (attr | filename token):")
    print(v.groupby(["version", "name_token"], dropna=False).size().to_string())
    return v

def integrity(p, a):
    raw = {os.path.basename(f) for f in glob.glob(D + f"sat_{p}\\raw\\*.nc*")}
    plog = D + f"sat_{p}\\processed.json"
    done = set(json.load(open(plog))) if os.path.exists(plog) else set()
    inpix = set(a.file.astype(str).unique()) if a is not None and "file" in a else set()
    print(f"  {p} integrity: raw {len(raw)} | processed log {len(done)} | in pixels {len(inpix)} | "
          f"raw not logged {len(raw - done)} | logged not in pixels {len(done - inpix)}")

def summarise(p, a):
    g = a[a.good]
    day = g.groupby("date_local").agg(n_good=("no2_trop", "size"), mean=("no2_trop", "mean"),
                                       median=("no2_trop", "median"), n_obs=("file", "nunique"))
    day["n_all"] = a.groupby("date_local").size()
    day["good_share"] = day.n_good / day.n_all
    day.to_csv(D + f"sat_{p}\\daily.csv")
    print(f"\n  {p} daily summary ({len(day)} days, {day.index.min()} .. {day.index.max()}, "
          f"median good share {day.good_share.median():.3f}):\n", day.tail(10).to_string())
    if p == "tempo":
        why = pd.DataFrame({"flag!=0": a.flag != 0, f"cloud>={TEMPO_CLOUD}": a.cloud >= TEMPO_CLOUD,
                            f"sza>={TEMPO_SZA:g}": a.sza >= TEMPO_SZA})
        print("  TEMPO rejection reasons (share of all cells, not exclusive):", why.mean().round(3).to_dict())
        hr = a.groupby("hour_local").agg(n_all=("no2_trop", "size"), sza_med=("sza", "median"))
        hr = hr.join(g.groupby("hour_local").no2_trop.agg(n_good="size", mean="mean"))
        print("  TEMPO by local hour:\n", hr.round(1).to_string())

def process(p, reprocess=False):
    raw = sorted(glob.glob(D + f"sat_{p}\\raw\\*.nc*"))
    plog, outp = D + f"sat_{p}\\processed.json", D + f"sat_{p}\\pixels.csv.gz"
    if reprocess:
        for f in (plog, outp):
            if os.path.exists(f):
                os.remove(f)
    done = set(json.load(open(plog))) if os.path.exists(plog) else set()
    new, units = [], ""
    for f in raw:
        b = os.path.basename(f)
        if b in done:
            continue
        try:
            df, units = (read_tempo if p == "tempo" else read_tropomi)(f)
        except Exception as ex:
            print(f"  {b}: read failed {str(ex)[:200]}")
            continue
        df = df[inbox(df.lat, df.lon)]
        df["file"] = b
        new.append(df)
        done.add(b)
    if new:
        n = pd.concat(new, ignore_index=True)
        n.to_csv(outp, mode="a", header=not os.path.exists(outp), index=False, compression="gzip")
        json.dump(sorted(done), open(plog, "w"))
        print(f"  {p}: processed {len(new)} new files | pixels in box {len(n)} | good {int(n.good.sum())} "
              f"({n.good.mean():.1%}) | units {units}")
    a = load(p)
    if a is None:
        return
    integrity(p, a)
    summarise(p, a)

def collocate():
    """TEMPO vs TROPOMI at the TROPOMI overpass: nearest 0.02-deg TEMPO cell, TEMPO scan within +/-MATCH_MIN."""
    te, tr = load("tempo"), load("tropomi")
    if te is None or tr is None:
        return
    te, tr = te[te.good].copy(), tr[tr.good].copy()
    la, lo = np.sort(te.lat.unique()), np.sort(te.lon.unique())
    def nearest(grid, x):
        ix = np.clip(np.searchsorted(grid, x), 1, len(grid) - 1)
        return grid[ix - (np.abs(grid[ix - 1] - x) < np.abs(grid[ix] - x))]
    tr["glat"], tr["glon"] = nearest(la, tr.lat.values), nearest(lo, tr.lon.values)
    te = te.rename(columns={"lat": "glat", "lon": "glon", "no2_trop": "tempo", "time_utc": "t_tempo"})
    m = tr.merge(te[["glat", "glon", "t_tempo", "tempo", "date_local"]], on=["glat", "glon", "date_local"])
    m["dt_min"] = (m.t_tempo - m.time_utc).dt.total_seconds().abs() / 60
    m = m[m.dt_min <= MATCH_MIN].sort_values("dt_min").drop_duplicates(["time_utc", "lat", "lon"])
    if m.empty:
        print("\ncollocation: no TEMPO-TROPOMI pairs")
        return
    m["ratio"] = m.tempo / m.no2_trop
    s = m.groupby("date_local").agg(pairs=("tempo", "size"), tropomi=("no2_trop", "mean"), tempo=("tempo", "mean"),
                                    ratio_med=("ratio", "median"))
    print(f"\ncollocated TEMPO vs TROPOMI (|dt| <= {MATCH_MIN} min, nearest 0.02-deg cell): {len(m)} pairs | "
          f"r={m[['tempo', 'no2_trop']].corr().iloc[0, 1]:.3f} | median ratio {m.ratio.median():.2f} | "
          f"mean diff {(m.tempo - m.no2_trop).mean():.3e}")
    print(s.tail(10).to_string())
    m.to_csv(D + "sat_collocated.csv.gz", index=False, compression="gzip")

def main():
    # Modes: default = fetch + process + collocate; --process-only = process + collocate (no Harmony);
    # --finalize = integrity + versions + summaries + collocate from existing tables (no Harmony, no NetCDF data read).
    start, end = arg("--start", "2025-09-01"), arg("--end", "2025-09-07")
    which = [p for p in COLL if f"--{p}" in sys.argv] or list(COLL)
    print(f"box {BOX} | {start}..{end} | TEMPO flag==0, cloud<{TEMPO_CLOUD}, SZA<{TEMPO_SZA:g} | TROPOMI qa>{TROPOMI_QA}")
    for p in which:
        if "--finalize" in sys.argv:
            a = load(p)
            if a is None:
                print(f"  {p}: no pixels table")
                continue
            integrity(p, a)
            versions(p)
            summarise(p, a)
            continue
        if "--process-only" not in sys.argv:
            fetch(p, start, end)
        process(p, reprocess="--reprocess" in sys.argv)
    collocate()

if __name__ == "__main__":
    main()
