r"""hh_ais_bulk_v02.py v0.2.2 (Z4: 2025-present snake_case schema mapped to the 2018-2024 names at read time; Marine Cadastre data dictionary of 2026-07-31) -- v0.2.1 -- 2026-10-20 CEAR v1.0.32 (turn 3). Vessel-hours by operating mode from the NOAA daily AIS files; beside hh_ais_bulk.py v0.1.
v0.2.1 after the first week run failed (ais23w1_stdout.txt, 09:51 EDT): the 2023 files are AIS_2023_MM_DD.zip (one CSV inside), not .csv.zst;
v0.2 opened the zip as text, pandas saw no BaseDateTime column, and the still-open handle blocked TemporaryDirectory cleanup on Windows
(WinError 32). Rules Z1-Z3 added: Z1 open by suffix (.zip -> zipfile member, .zst -> zstandard stream, else text) and close every handle
before the temp directory is removed; Z2 scratch directory is --tmp (default E:\ais_tmp per METHOD_NOTES FZ S1), created if absent, cleanup
errors ignored and the leftover named in the log; Z3 --threshold (kn, default 1.0 per EPA 2022 Table 3.11) so the mode split can be rerun at 0.5 and 3.
U1-U3 of v0.2 unchanged:
  U1  units. Class A reports every 2-10 s underway, every 3 min at anchor (USCG NAVCEN); row counts weight transit over hotelling 18-90x,
      so exposure = distinct MMSI per hour x class x mode (vessel-hours, the EPA Port Emissions Inventory Guidance time-in-mode measure).
  U2  reduce to one row per (hour, MMSI, cls) across chunks, then count.
  U3  SOG NaN or 1022/1023 is 'unknown', never 'hotel'; Status 1 (at anchor) or 5 (moored) rescues an hour with no speed to 'hotel'.
Modes: transit = any report with SOG > threshold; hotel = speeds present and all <= threshold, or no speed and Status in {1, 5}; unknown otherwise.
Output: met\ais_vh_hourly_<year>_v2.csv (hour UTC, cls, vh_transit, vh_hotel, vh_unknown, msgs, source). Hour 0 kept; hour-0 share printed per file (J4).
Usage: python hh_ais_bulk_v02.py clip --year 2023 [--days 2023-01-01 2023-01-07] [--threshold 1.0] [--tmp E:\ais_tmp] [--go] | --selftest
"""
import os, sys, io, argparse, datetime as dt, tempfile, urllib.request, zipfile, shutil, contextlib
import numpy as np, pandas as pd
from hh_ais_bulk import FRAME, OUT, vclass, in_frame, stream_zst
USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"}
SCHEMA_2025 = {"mmsi": "MMSI", "base_date_time": "BaseDateTime", "latitude": "LAT", "longitude": "LON", "sog": "SOG", "vessel_type": "VesselType", "status": "Status"}  # Z4
USECOLS_ANY = USECOLS | set(SCHEMA_2025)
def to_2024_schema(df):
    """Z4: a 2025-present frame (snake_case) is renamed to the 2018-2024 names; a 2018-2024 frame passes through unchanged."""
    return df.rename(columns={k: v for k, v in SCHEMA_2025.items() if k in df.columns})
def per_vessel_hour(df, thr=1.0):
    df = df.copy(); df["t"] = pd.to_datetime(df["BaseDateTime"], errors="coerce", utc=True); df = df.dropna(subset=["t"])
    df["LAT"] = pd.to_numeric(df["LAT"], errors="coerce"); df["LON"] = pd.to_numeric(df["LON"], errors="coerce"); df = df[in_frame(df["LAT"], df["LON"])]
    if not len(df): return pd.DataFrame(columns=["hour", "MMSI", "cls", "n", "sog_max", "sog_n", "st_anchor_moored"])
    df["cls"] = df["VesselType"].map(vclass); df["hour"] = df["t"].dt.floor("h")
    sog = pd.to_numeric(df.get("SOG", np.nan), errors="coerce"); sog = sog.where(sog < 102.25)
    st = pd.to_numeric(df.get("Status", np.nan), errors="coerce"); df["st15"] = st.isin([1, 5]).astype(int); df["sog"] = sog; df["sog_ok"] = sog.notna().astype(int)
    return df.groupby(["hour", "MMSI", "cls"]).agg(n=("sog", "size"), sog_max=("sog", "max"), sog_n=("sog_ok", "sum"), st_anchor_moored=("st15", "max")).reset_index()
def reduce_and_count(parts, thr=1.0):
    P = pd.concat(parts) if len(parts) else pd.DataFrame(columns=["hour", "MMSI", "cls", "n", "sog_max", "sog_n", "st_anchor_moored"])
    V = P.groupby(["hour", "MMSI", "cls"]).agg(n=("n", "sum"), sog_max=("sog_max", "max"), sog_n=("sog_n", "sum"), st_anchor_moored=("st_anchor_moored", "max")).reset_index()
    V["mode"] = np.where(V.sog_max > thr, "transit", np.where(V.sog_n > 0, "hotel", np.where(V.st_anchor_moored == 1, "hotel", "unknown")))
    H = V.pivot_table(index=["hour", "cls"], columns="mode", values="MMSI", aggfunc="count", fill_value=0)
    for m in ["transit", "hotel", "unknown"]:
        if m not in H: H[m] = 0
    H = H.rename(columns={"transit": "vh_transit", "hotel": "vh_hotel", "unknown": "vh_unknown"})[["vh_transit", "vh_hotel", "vh_unknown"]]
    H["msgs"] = V.groupby(["hour", "cls"]).n.sum(); return H.reset_index()
@contextlib.contextmanager
def open_ais(fp):
    """Z1: yield a text handle for .zip (first .csv member), .zst, or plain csv; the handle is closed on exit."""
    if fp.lower().endswith(".zip"):
        with zipfile.ZipFile(fp) as z:
            name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
            with z.open(name) as raw, io.TextIOWrapper(raw, encoding="utf-8", errors="ignore") as fh: yield fh
    elif fp.lower().endswith(".zst"):
        yield stream_zst(fp)
    else:
        with open(fp, encoding="utf-8", errors="ignore") as fh: yield fh
def clip_file(fp, chunk=500000, thr=1.0):
    with open_ais(fp) as it:
        parts = [per_vessel_hour(to_2024_schema(c), thr) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in USECOLS_ANY)]  # Z4
    return reduce_and_count(parts, thr)
def cmd_clip(a):
    idx = os.path.join(OUT, "ais_bulk_index_v1.csv")
    if not os.path.exists(idx): raise SystemExit("run hh_ais_bulk.py index --go first (directive 21: index before mirroring)")
    I = pd.read_csv(idx); I = I[I.year == a.year]
    if a.days:
        d0, d1 = [dt.date.fromisoformat(x) for x in a.days]; I = I[I.file.str.extract(r"AIS_(\d{4}_\d\d_\d\d)")[0].map(lambda s: d0 <= dt.date.fromisoformat(s.replace("_", "-")) <= d1)]
    out = os.path.join(OUT, f"ais_vh_hourly_{a.year}_v2.csv"); done = set(pd.read_csv(out).source.unique()) if os.path.exists(out) else set()
    todo = [r for r in I.itertuples() if r.file not in done]; os.makedirs(a.tmp, exist_ok=True)
    print(f"{a.year}: {len(I)} files in scope, {len(done)} done, {len(todo)} to stream; scratch {a.tmp}; threshold {a.threshold} kn; units = vessel-hours by mode (U1-U3)")
    if not a.go: return
    for r in todo:
        td = tempfile.mkdtemp(dir=a.tmp)
        try:
            fp = os.path.join(td, r.file); urllib.request.urlretrieve(r.url, fp); g = clip_file(fp, thr=a.threshold); g["source"] = r.file
            h0 = g[g.hour.dt.hour == 0][["vh_transit", "vh_hotel"]].sum().sum(); hall = g[["vh_transit", "vh_hotel"]].sum().sum(); unk = g.vh_unknown.sum()
            g.to_csv(out, mode="a", header=not os.path.exists(out), index=False)
            print(f"  {r.file}: {int(g.msgs.sum())} msgs, {int(hall)} vessel-hours (transit {int(g.vh_transit.sum())}, hotel {int(g.vh_hotel.sum())}, unknown {int(unk)}), hour-0 share {h0 / max(hall, 1):.3f} (uniform {1/24:.3f})", flush=True)
        finally:
            shutil.rmtree(td, ignore_errors=True)
            if os.path.exists(td): print(f"  Z2: scratch {td} not removed (handle still open?); delete it by hand", flush=True)
def selftest():
    H0 = pd.Timestamp("2023-03-01 10:00", tz="UTC"); rows = []
    def add(mmsi, n, sog, status, vt=70, t0=0, span=3600):
        for k in range(n): rows.append(dict(MMSI=mmsi, BaseDateTime=(H0 + pd.Timedelta(seconds=int(t0 + k * span / n))).strftime("%Y-%m-%dT%H:%M:%S"), LAT=32.0, LON=-81.0, SOG=sog, COG=0, Heading=0, VesselName="X", IMO="", CallSign="", VesselType=vt, Status=status, Length=100, Width=20, Draft=5, Cargo="", TransceiverClass="A"))
    add(1, 600, 12.0, 0); add(2, 20, 0.0, 1); add(3, 20, 0.3, 5); add(4, 20, np.nan, 15); add(5, 20, np.nan, 1); add(6, 300, 102.3, 0); add(7, 25, 0.8, 1, vt=80)
    add(8, 3, 0.0, 5, t0=0, span=300); add(9, 3, 0.0, 5, t0=3300, span=300)
    D = pd.DataFrame(rows).sort_values("BaseDateTime").reset_index(drop=True)
    H = reduce_and_count([per_vessel_hour(D)]); c = H[H.cls == "cargo"].iloc[0]
    assert (c.vh_transit, c.vh_hotel, c.vh_unknown) == (1, 5, 2), c.to_dict()
    assert H[H.cls == "tanker"].iloc[0].vh_hotel == 1
    cargo = D.VesselType.map(vclass) == "cargo"; sog = pd.to_numeric(D.SOG, errors="coerce").fillna(0)
    print(f"U1 witness: v0.1 'hotelling' = points - moving = {int(cargo.sum() - (sog[cargo] >= 0.5).sum())} rows for what is 5 hotelling vessel-hours; transit vessel 1 alone is 600 rows")
    parts = [per_vessel_hour(D.iloc[:len(D) // 2]), per_vessel_hour(D.iloc[len(D) // 2:])]
    H2 = reduce_and_count(parts); tot = int(H2[["vh_transit", "vh_hotel", "vh_unknown"]].sum().sum()); naive = max(p.MMSI.nunique() for p in parts)
    assert tot == 9 and naive < 9, (tot, naive); print(f"U2 witness: distinct vessels 9, v0.1 max-over-chunks gives {naive}, v0.2 reduce-then-count gives {tot}")
    td = tempfile.mkdtemp(); fz = os.path.join(td, "AIS_2023_03_01.zip")
    with zipfile.ZipFile(fz, "w", zipfile.ZIP_DEFLATED) as z: z.writestr("AIS_2023_03_01.csv", D.to_csv(index=False))
    G = clip_file(fz, chunk=400); assert int(G[["vh_transit", "vh_hotel", "vh_unknown"]].sum().sum()) == 9, G
    shutil.rmtree(td); assert not os.path.exists(td), "Z1: handle left open, directory not removable"
    print("Z1 witness: NOAA-shaped zip (17 columns, one CSV member) read in 400-row chunks -> 9 vessel-hours; scratch directory removed")
    G3 = reduce_and_count([per_vessel_hour(D, 3.0)], 3.0); assert G3[G3.cls == "cargo"].iloc[0].vh_transit == 1, "Z3 threshold path"
    print("selftest ok: U1 message density, U2 chunk boundaries, U3 missing SOG, Z1 zip + closed handles, Z3 threshold")
if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest(); sys.exit()
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["clip"]); ap.add_argument("--year", type=int, default=2023); ap.add_argument("--days", nargs=2)
    ap.add_argument("--threshold", type=float, default=1.0); ap.add_argument("--tmp", default=r"E:\ais_tmp"); ap.add_argument("--go", action="store_true")
    cmd_clip(ap.parse_args())
