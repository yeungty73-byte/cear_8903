# patch_ais_bulk_v022.py -- 2026-10-23 CEAR v1.0.34 (turn 5). hh_ais_bulk_v02.py v0.2.1 -> v0.2.2, rule Z4 (schema map).
# Marine Cadastre's data dictionary (text_lit/repo/literature/2026 automatic idenitification system broadcast points data dictionaries.txt) states two schemas:
# 2018-2024 point data carry MMSI, BaseDateTime, LAT, LON, SOG, VesselType, Status (CamelCase; SOG 102.3 = not available);
# 2025-present carry mmsi, base_date_time, latitude, longitude, sog, vessel_type, status (snake_case; sog valid 0-99.9, null allowed).
# v0.2.1 reads with usecols restricted to the CamelCase names, so a 2025 file yields no BaseDateTime column and the clip exits 1 before any row is reduced.
# Z4: accept either schema at read time and rename to the 2018-2024 names before per_vessel_hour; U3 unchanged (null sog -> unknown unless Status 1 or 5 -> hotel).
# Anchors are exact lines of v0.2.1; refuses when missing or already applied. --fixture tests the rename on a 2025-shaped frame.
import sys, shutil
P = "hh_ais_bulk_v02.py"
A1 = 'USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"}'
B1 = ('USECOLS = {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"}\n'
      'SCHEMA_2025 = {"mmsi": "MMSI", "base_date_time": "BaseDateTime", "latitude": "LAT", "longitude": "LON", "sog": "SOG", "vessel_type": "VesselType", "status": "Status"}  # Z4\n'
      'USECOLS_ANY = USECOLS | set(SCHEMA_2025)\n'
      'def to_2024_schema(df):\n'
      '    """Z4: a 2025-present frame (snake_case) is renamed to the 2018-2024 names; a 2018-2024 frame passes through unchanged."""\n'
      '    return df.rename(columns={k: v for k, v in SCHEMA_2025.items() if k in df.columns})')
A2 = '        parts = [per_vessel_hour(c, thr) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in USECOLS)]'
B2 = '        parts = [per_vessel_hour(to_2024_schema(c), thr) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in USECOLS_ANY)]  # Z4'
A3 = 'r"""hh_ais_bulk_v02.py v0.2.1 --'
B3 = 'r"""hh_ais_bulk_v02.py v0.2.2 (Z4: 2025-present snake_case schema mapped to the 2018-2024 names at read time; Marine Cadastre data dictionary of 2026-07-31) -- v0.2.1 --'
def apply(s):
    if "SCHEMA_2025" in s: return None, "already at v0.2.2"
    for a in (A1, A2, A3):
        if a not in s: return None, f"anchor missing: {a[:50]}..."
    return s.replace(A1, B1, 1).replace(A2, B2, 1).replace(A3, B3, 1), "patched -> hh_ais_bulk_v02 v0.2.2 (Z4 schema map)"
def fixture():
    import pandas as pd
    stub = A3 + ' x"""\n' + A1 + "\n" + A2 + "\n"; s, m = apply(stub); assert s and "to_2024_schema" in s and "USECOLS_ANY" in s, m
    s2, m2 = apply(s); assert s2 is None and "already" in m2
    ns = {}; exec(B1.split("USECOLS_ANY")[0].replace("USECOLS = ", "USECOLS = ") + "USECOLS_ANY = USECOLS | set(SCHEMA_2025)\n" + "\n".join(B1.split("\n")[3:]), ns)
    new = pd.DataFrame(dict(mmsi=[1], base_date_time=["2025-07-20T10:00:00"], latitude=[32.1], longitude=[-81.1], sog=[None], vessel_type=[70], status=[5], cog=[0.0]))
    old = pd.DataFrame(dict(MMSI=[1], BaseDateTime=["2023-07-20T10:00:00"], LAT=[32.1], LON=[-81.1], SOG=["102.3"], VesselType=[70], Status=[5]))
    r = ns["to_2024_schema"](new); assert set(["MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType", "Status"]) <= set(r.columns) and "cog" in r.columns, list(r.columns)
    assert list(ns["to_2024_schema"](old).columns) == list(old.columns)
    assert all(c in ns["USECOLS_ANY"] for c in ["mmsi", "base_date_time", "MMSI", "BaseDateTime"]) and "cog" not in ns["USECOLS_ANY"]
    print("fixture passed: three anchors replaced, idempotent; a 2025-shaped frame is renamed to the 2018-2024 names, a 2023-shaped frame passes through, usecols accepts both")
if __name__ == "__main__":
    if "--fixture" in sys.argv: fixture(); sys.exit(0)
    s0 = open(P, encoding="utf-8").read(); s, m = apply(s0)
    if s is None: sys.exit(m)
    shutil.copy(P, P + ".bak_v021"); open(P, "w", encoding="utf-8", newline="").write(s); print(m)
