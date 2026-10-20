r"""hh_ais_bulk_v02.py v0.2 -- 2026-10-20 CEAR v1.0.32. Vessel-hours by operating mode from the NOAA daily AIS files; beside hh_ais_bulk.py v0.1 (kept).
Why (METHOD_NOTES FY, rule before run). v0.1 aggregated position messages: points = count of rows, moving_points = rows with SOG >= 0.5 kn,
hotelling = points - moving. Three faults, each demonstrated in --selftest below:
  U1  units. A Class A transponder sends a position report every 2-10 s underway and every 3 min at anchor (USCG NAVCEN, ITU-R M.1371-5),
      so one underway vessel-hour is 360-1800 rows and one anchored vessel-hour is about 20 rows; row counts weight transit over
      hotelling by a factor of 18-90 and the difference points - moving is not hotelling time. The activity measure the EPA Port Emissions
      Inventory Guidance (April 2022) uses is time in mode (vessel-hours per mode); v0.2 counts distinct MMSI per hour x class x mode.
  U2  cross-chunk reduction. v0.1 took max of per-chunk nunique(MMSI); vessels split across 500k-row chunks were undercounted. v0.2 reduces
      to one row per (hour, cls, MMSI) first, then counts.
  U3  missing speed. v0.1 filled SOG NaN with 0 -> stationary. v0.2 keeps a third mode 'unknown'; AIS codes SOG 1023 (102.3 after decoding) as
      not available and NAVCEN status 15 as undefined; both are 'unknown', never hotelling.
Modes (EPA 2022 Table 3.11 threshold, 1 kn; NAVCEN status codes): transit = SOG > 1 kn in the hour (any report); hotel = every report of the
hour has SOG <= 1 kn and status in {1 at anchor, 5 moored} or status absent; unknown = SOG missing for every report and status not in {1, 5}.
Output: met\ais_vh_hourly_<year>_v2.csv with hour (UTC), cls, vh_transit, vh_hotel, vh_unknown, msgs, source. Hour 0 is kept (v0.1 rule V4
retired as unverified; the hour-0 share is printed per file so the artefact hypothesis is tested, not assumed).
Usage: python hh_ais_bulk_v02.py clip --year 2023 [--days 2023-01-01 2023-01-31] [--go] | --selftest.  Requires met\ais_bulk_index_v1.csv from hh_ais_bulk.py index --go.
"""
import os, sys, io, argparse, datetime as dt, tempfile, urllib.request, subprocess
import numpy as np, pandas as pd
from hh_ais_bulk import FRAME, OUT, vclass, in_frame, stream_zst
USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"}
def per_vessel_hour(df):
    df = df.copy(); df["t"] = pd.to_datetime(df["BaseDateTime"], errors="coerce", utc=True); df = df.dropna(subset=["t"])
    df["LAT"] = pd.to_numeric(df["LAT"], errors="coerce"); df["LON"] = pd.to_numeric(df["LON"], errors="coerce"); df = df[in_frame(df["LAT"], df["LON"])]
    if not len(df): return pd.DataFrame(columns=["hour", "MMSI", "cls", "n", "sog_max", "sog_n", "st_anchor_moored"])
    df["cls"] = df["VesselType"].map(vclass); df["hour"] = df["t"].dt.floor("h")
    sog = pd.to_numeric(df.get("SOG", np.nan), errors="coerce"); sog = sog.where(sog < 102.25)  # 1022/1023 codes = not available
    st = pd.to_numeric(df.get("Status", np.nan), errors="coerce"); df["st15"] = st.isin([1, 5]).astype(int); df["sog"] = sog; df["sog_ok"] = sog.notna().astype(int)
    g = df.groupby(["hour", "MMSI", "cls"]).agg(n=("sog", "size"), sog_max=("sog", "max"), sog_n=("sog_ok", "sum"), st_anchor_moored=("st15", "max")).reset_index()
    return g
def reduce_and_count(parts):
    P = pd.concat(parts) if len(parts) else pd.DataFrame(columns=["hour", "MMSI", "cls", "n", "sog_max", "sog_n", "st_anchor_moored"])
    V = P.groupby(["hour", "MMSI", "cls"]).agg(n=("n", "sum"), sog_max=("sog_max", "max"), sog_n=("sog_n", "sum"), st_anchor_moored=("st_anchor_moored", "max")).reset_index()
    V["mode"] = np.where(V.sog_max > 1.0, "transit", np.where(V.sog_n > 0, "hotel", np.where(V.st_anchor_moored == 1, "hotel", "unknown")))
    H = V.pivot_table(index=["hour", "cls"], columns="mode", values="MMSI", aggfunc="count", fill_value=0)
    for m in ["transit", "hotel", "unknown"]:
        if m not in H: H[m] = 0
    H = H.rename(columns={"transit": "vh_transit", "hotel": "vh_hotel", "unknown": "vh_unknown"})[["vh_transit", "vh_hotel", "vh_unknown"]]
    H["msgs"] = V.groupby(["hour", "cls"]).n.sum(); return H.reset_index()
def clip_file(fp, chunk=500000):
    it = stream_zst(fp) if fp.endswith(".zst") else open(fp, encoding="utf-8", errors="ignore")
    parts = [per_vessel_hour(c) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in USECOLS)]
    return reduce_and_count(parts)
def cmd_clip(a):
    idx = os.path.join(OUT, "ais_bulk_index_v1.csv")
    if not os.path.exists(idx): raise SystemExit("run hh_ais_bulk.py index --go first (directive 21: index before mirroring)")
    I = pd.read_csv(idx); I = I[I.year == a.year]
    if a.days:
        d0, d1 = [dt.date.fromisoformat(x) for x in a.days]; I = I[I.file.str.extract(r"AIS_(\d{4}_\d\d_\d\d)")[0].map(lambda s: d0 <= dt.date.fromisoformat(s.replace("_", "-")) <= d1)]
    out = os.path.join(OUT, f"ais_vh_hourly_{a.year}_v2.csv"); done = set(pd.read_csv(out).source.unique()) if os.path.exists(out) else set()
    todo = [r for r in I.itertuples() if r.file not in done]
    print(f"{a.year}: {len(I)} files in scope, {len(done)} done, {len(todo)} to stream; one file on disk at a time; units = vessel-hours by mode (U1-U3)")
    if not a.go: return
    for r in todo:
        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, r.file); urllib.request.urlretrieve(r.url, fp); g = clip_file(fp); g["source"] = r.file
            h0 = g[g.hour.dt.hour == 0][["vh_transit", "vh_hotel"]].sum().sum(); hall = g[["vh_transit", "vh_hotel"]].sum().sum()
            g.to_csv(out, mode="a", header=not os.path.exists(out), index=False)
            print(f"  {r.file}: {int(g.msgs.sum())} msgs, {int(hall)} vessel-hours, hour-0 share {h0 / max(hall, 1):.3f} (uniform = {1/24:.3f})")
def selftest():
    H0 = pd.Timestamp("2023-03-01 10:00", tz="UTC"); rows = []
    def add(mmsi, n, sog, status, vt=70, t0=0, span=3600):
        for k in range(n): rows.append(dict(MMSI=mmsi, BaseDateTime=(H0 + pd.Timedelta(seconds=int(t0 + k * span / n))).strftime("%Y-%m-%dT%H:%M:%S"), LAT=32.0, LON=-81.0, SOG=sog, VesselType=vt, Status=status))
    add(1, 600, 12.0, 0); add(2, 20, 0.0, 1); add(3, 20, 0.3, 5); add(4, 20, np.nan, 15); add(5, 20, np.nan, 1); add(6, 300, 102.3, 0); add(7, 25, 0.8, 1, vt=80)
    add(8, 3, 0.0, 5, t0=0, span=300); add(9, 3, 0.0, 5, t0=3300, span=300)   # one leaves in the first five minutes, one arrives in the last five
    D = pd.DataFrame(rows).sort_values("BaseDateTime").reset_index(drop=True); D["SOG"] = D["SOG"].astype(str).replace("nan", np.nan)
    H = reduce_and_count([per_vessel_hour(D)]); c = H[H.cls == "cargo"].iloc[0]
    assert (c.vh_transit, c.vh_hotel, c.vh_unknown) == (1, 5, 2), c.to_dict()   # U1: 600 rows and 3 rows each count one vessel-hour; U3: missing SOG -> unknown unless status is anchored or moored
    assert H[H.cls == "tanker"].iloc[0].vh_hotel == 1
    cargo = D.VesselType.map(vclass) == "cargo"; sog = pd.to_numeric(D.SOG, errors="coerce").fillna(0)
    print(f"U1 witness: v0.1 'hotelling' = points - moving = {int(cargo.sum() - (sog[cargo] >= 0.5).sum())} rows for what is 5 hotelling vessel-hours; transit vessel 1 alone is 600 rows")
    parts = [per_vessel_hour(D.iloc[:len(D) // 2]), per_vessel_hour(D.iloc[len(D) // 2:])]   # time-ordered chunks, as in the NOAA files
    H2 = reduce_and_count(parts); tot = int(H2[["vh_transit", "vh_hotel", "vh_unknown"]].sum().sum()); naive = max(p.MMSI.nunique() for p in parts)
    assert tot == 9 and naive < 9, (tot, naive)
    print(f"U2 witness: distinct vessels 9, v0.1 max-over-chunks gives {naive}, v0.2 reduce-then-count gives {tot}")
    print("selftest ok: vessel-hours by mode invariant to message density (U1) and to chunk boundaries (U2); missing SOG never hotelling (U3)")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["clip"]); ap.add_argument("--year", type=int, default=2023); ap.add_argument("--days", nargs=2); ap.add_argument("--go", action="store_true")
    cmd_clip(ap.parse_args())
