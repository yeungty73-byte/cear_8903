r'''patch_ais_v021.py -- hh_ais_bulk_v02 v0.2 -> v0.2.1 (2026-10-20, CEAR v1.0.32 turn 3). Two faults seen on TL's week-1 run (09:51 EDT,
ais23w1_stdout.txt) and four carried-over rules. The faults are the same pair patch_ais_v013 fixed in v0.1 on 2026-10-19; v0.2 was written
from the repo copy of hh_ais_bulk.py, which is still v0.1 because patches v011-v013 were applied locally and never pushed (hh_pushdoc stages
only listed files). Rule C1 (concurrency): a script's repo copy is not its local copy until `git diff --stat` says so; push the patched
hh_ais_bulk.py with this turn.
  Z1  .zip read as plain text -> no BaseDateTime column -> KeyError. Fix: hand .zip/.csv paths to pandas (compression inferred), stream only .zst.
  Z2  chunk iterator held the file at TemporaryDirectory cleanup -> WinError 32. Fix: read inside a with-block; the reader is closed before the tempdir exits.
  Z3  --tmp <dir> (from v0.1.2 I2) so the one-file scratch sits on E:\ais_tmp regardless of TMP/TEMP; default system temp.
  Z4  3 GB free-space floor on the scratch drive before each download (v0.1.2 I3); stop cleanly, partial table kept.
  Z5  HEAD check for rows the index marks listed=False (v0.1.2 I1); misses go to met/ais_bulk_missing_v2.csv.
  Z7  2025+ files use the lowercase layout of the July 2026 data dictionary (mmsi, base_date_time, latitude, longitude, sog, vessel_type, status,
      transceiver); per_vessel_hour renames them to the 2018-2024 names before anything else, and USECOLS accepts both spellings.
  Z6  --threshold <kn> (queued in FZ): transit if any report's SOG exceeds it; default 1.0 (EPA 2022 Table 3.11); the value is written into a column so a 0.5 or 3 kn rerun is distinguishable.
Idempotent; `selftest` checks anchors only.
'''
import sys
P = "hh_ais_bulk_v02.py"; s = open(P, encoding="utf-8").read()
A1 = '''def clip_file(fp, chunk=500000):
    it = stream_zst(fp) if fp.endswith(".zst") else open(fp, encoding="utf-8", errors="ignore")
    parts = [per_vessel_hour(c) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in USECOLS)]
    return reduce_and_count(parts)'''
N1 = '''def free_gb(path):
    import shutil as _sh; return _sh.disk_usage(path).free / 1e9
def head_ok(url):
    try: return urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60).status == 200
    except Exception: return False
def clip_file(fp, chunk=500000, threshold=1.0):
    use = lambda c: c in USECOLS
    if fp.endswith(".zst"):
        parts = [per_vessel_hour(c) for c in pd.read_csv(stream_zst(fp), chunksize=chunk, dtype=str, usecols=use)]   # Z1: zst streamed
    else:
        with pd.read_csv(fp, chunksize=chunk, dtype=str, usecols=use) as rd: parts = [per_vessel_hour(c) for c in rd]   # Z1 zip/csv via pandas; Z2 closed here
    return reduce_and_count(parts, threshold)'''
A2 = '''def reduce_and_count(parts):'''
N2 = '''def reduce_and_count(parts, threshold=1.0):'''
A3 = '''    V["mode"] = np.where(V.sog_max > 1.0, "transit",'''
N3 = '''    V["mode"] = np.where(V.sog_max > threshold, "transit",'''
A4 = '''    H["msgs"] = V.groupby(["hour", "cls"]).n.sum(); return H.reset_index()'''
N4 = '''    H["msgs"] = V.groupby(["hour", "cls"]).n.sum(); H["threshold_kn"] = threshold; return H.reset_index()'''
A5 = '''        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, r.file); urllib.request.urlretrieve(r.url, fp); g = clip_file(fp); g["source"] = r.file'''
N5 = '''        if a.tmp: os.makedirs(a.tmp, exist_ok=True)
        if free_gb(a.tmp or tempfile.gettempdir()) < 3.0: print("stopping: under 3 GB free on the scratch drive; partial table kept (Z4)"); return
        if not getattr(r, "listed", True) and not head_ok(r.url):
            miss = os.path.join(OUT, "ais_bulk_missing_v2.csv"); pd.DataFrame([dict(year=a.year, file=r.file, url=r.url)]).to_csv(miss, mode="a", header=not os.path.exists(miss), index=False); print(f"  {r.file}: not on server, recorded (Z5)"); continue
        with tempfile.TemporaryDirectory(dir=a.tmp) as td:
            fp = os.path.join(td, r.file); urllib.request.urlretrieve(r.url, fp); g = clip_file(fp, threshold=a.threshold); g["source"] = r.file'''
A6 = '''ap.add_argument("--go", action="store_true")'''
N6 = '''ap.add_argument("--tmp", default=None); ap.add_argument("--threshold", type=float, default=1.0); ap.add_argument("--go", action="store_true")'''
A7 = '''USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"}'''
N7 = '''RENAME = {"mmsi": "MMSI", "base_date_time": "BaseDateTime", "latitude": "LAT", "longitude": "LON", "sog": "SOG", "vessel_type": "VesselType", "status": "Status"}   # Z7: 2025+ layout
USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"} | set(RENAME)'''
A8 = '''def per_vessel_hour(df):
    df = df.copy(); df["t"]'''
N8 = '''def per_vessel_hour(df):
    df = df.rename(columns=RENAME).copy(); df["t"]'''
pairs = [(A1, N1), (A2, N2), (A3, N3), (A4, N4), (A5, N5), (A6, N6), (A7, N7), (A8, N8)]
if "selftest" in sys.argv:
    assert all(a in s or n in s for a, n in pairs), "anchors missing"; print("selftest ok: eight anchors present"); sys.exit()
if N1 in s: print("already v0.2.1"); sys.exit()
for a, n in pairs:
    assert a in s, f"anchor missing: {a[:60]!r}"; s = s.replace(a, n, 1)
s = s.replace("hh_ais_bulk_v02.py v0.2 --", "hh_ais_bulk_v02.py v0.2.1 (Z1-Z7, patch_ais_v021) -- v0.2 --", 1)
open(P, "w", encoding="utf-8").write(s); print("applied: zip via pandas + closed reader (Z1, Z2), --tmp (Z3), 3 GB floor (Z4), HEAD check (Z5), --threshold (Z6), 2025 lowercase layout (Z7); v0.2.1")
