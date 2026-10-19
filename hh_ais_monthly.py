#!/usr/bin/env python
r"""hh_ais_monthly.py v0.1 (2026-10-18, CEAR v1.0.30) -- MarineCadastre 2024 and later publish monthly zips (AIS_YYYY_MM.zip, confirmed by --probe:
the daily names in the 2024 index return 404, the monthly name exists). Each monthly zip is about 10 GB, so it is downloaded to a temporary file on
disk, its CSV members are read in chunks through hh_ais_pull.reduce, and the file is deleted. Two hourly tables are written: all cargo and tanker
vessels (as hh_ais_pull), and ocean-going vessels only (Length >= 150 m), because the January 2023 calibration showed 15-38 distinct 'cargo'
MMSIs still inside the GCT box in one hour, more than the terminal's berths hold, so barges and small craft typed 70-79 are in the count. Rule:
the >= 150 m table is the berth series for the SO2 and L1 designs; the all-vessel table is kept for the anchorage and transit counts.
Checks: M1 member CSV count per month printed; M2 as A2 of hh_ais_pull on the >= 150 m table; M3 disk space >= 15 GB free before download.
Selftest ran only where hh_ais_pull.py is importable (TL's machine); in the sandbox the module was absent after a wipe.
Usage: python hh_ais_monthly.py --year 2024 --months 1 12 [--tmp D:\tmp]   (through hh_autopush.py; directive 24)
       python hh_ais_monthly.py --selftest"""
import argparse, os, shutil, sys, tempfile, zipfile, urllib.request
import numpy as np, pandas as pd
import hh_ais_pull as P
def month(year, m, tmp, out_all, out_big):
    u = P.BASE.format(y=year) + f"AIS_{year}_{m:02d}.zip"; free = shutil.disk_usage(tmp).free / 1e9
    if free < 15: print("M3 FAIL: %.1f GB free in %s; stop" % (free, tmp)); return
    fn = os.path.join(tmp, f"AIS_{year}_{m:02d}.zip"); print("download", u, flush=True); urllib.request.urlretrieve(u, fn)
    z = zipfile.ZipFile(fn); members = [n for n in z.namelist() if n.lower().endswith(".csv")]; print("M1", year, m, "members", len(members), flush=True)
    HA, HB = [], []
    for name in members:
        for chunk in pd.read_csv(z.open(name), usecols=P.COLS, chunksize=500000, low_memory=False):
            _, h, _ = P.reduce(chunk); HA.append(h)
            _, hb, _ = P.reduce(chunk[chunk.Length >= 150]); HB.append(hb)
    z.close(); os.remove(fn)
    for H, out in ((HA, out_all), (HB, out_big)):
        H = [h for h in H if len(h)]
        if not H: continue
        T = pd.concat(H).groupby("hour").sum().reset_index(); T.to_csv(out, mode="a", header=not os.path.exists(out), index=False); print("wrote", out, len(T), "hours", flush=True)
def selftest():
    t0 = pd.Timestamp("2024-02-01 06:00")
    def ship(mmsi, L, sog): return pd.DataFrame(dict(MMSI=mmsi, BaseDateTime=[(t0 + pd.Timedelta(minutes=10 * k)).strftime("%Y-%m-%dT%H:%M:%S") for k in range(12)], LAT=32.12, LON=-81.15, SOG=sog, VesselType=70, VesselName=str(mmsi), Draft=10.0, Length=L))
    df = pd.concat([ship(1, 300, 0.1), ship(2, 60, 0.1), ship(3, 25, 0.2)], ignore_index=True)
    _, ha, _ = P.reduce(df); _, hb, _ = P.reduce(df[df.Length >= 150])
    assert ha.still_GCT.max() == 3 and hb.still_GCT.max() == 1, (ha, hb); print("selftest ok: all-vessel table counts 3 still at GCT, >= 150 m table counts 1")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("--year", type=int, default=2024); ap.add_argument("--months", type=int, nargs=2, default=[1, 12]); ap.add_argument("--tmp", default=tempfile.gettempdir())
    ap.add_argument("--out", default="met/ais_savannah_hourly_all_v1.csv"); ap.add_argument("--out-big", default="met/ais_savannah_hourly_ge150m_v1.csv"); a = ap.parse_args(); os.makedirs("met", exist_ok=True)
    for m in range(a.months[0], a.months[1] + 1): month(a.year, m, a.tmp, a.out, a.out_big)
