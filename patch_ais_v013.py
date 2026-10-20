r"""patch_ais_v013.py -- hh_ais_bulk v0.1.2 -> v0.1.3. Two faults seen on the 2023 clip (TL run 19:10 CDT): (1) clip_file opened the
.zip as plain text, so pandas saw zip bytes and no BaseDateTime column -> KeyError; fix: hand the .zip path to pandas, which infers the
compression, and keep the text path only for .csv; (2) the chunk iterator still held the file when TemporaryDirectory cleaned up, so
Windows refused the unlink -> PermissionError; fix: read inside a with-block and close before leaving the tempdir. Idempotent."""
import sys
P = "hh_ais_bulk.py"; s = open(P, encoding="utf-8").read()
OLD_A = '    it = stream_zst(fp) if fp.endswith(".zst") else open(fp, encoding="utf-8", errors="ignore")\n'
OLD_B = '    parts = [aggregate(c) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=lambda c: c in {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType"})]\n'
NEW = ('    use = lambda c: c in {"MMSI", "BaseDateTime", "LAT", "LON", "SOG", "VesselType"}\n'
       '    if fp.endswith(".zst"):\n'
       '        it = stream_zst(fp); parts = [aggregate(c) for c in pd.read_csv(it, chunksize=chunk, dtype=str, usecols=use)]\n'
       '    else:\n'
       '        with pd.read_csv(fp, chunksize=chunk, dtype=str, usecols=use) as rd: parts = [aggregate(c) for c in rd]\n')
if "selftest" in sys.argv:
    assert (OLD_A in s and OLD_B in s) or NEW in s, "anchors missing"; print("selftest ok: anchors present"); sys.exit()
if NEW in s: print("already v0.1.3"); sys.exit()
s = s.replace(OLD_A + OLD_B, NEW).replace("hh_ais_bulk.py v0.1.2 --", "hh_ais_bulk.py v0.1.3 --", 1)
open(P, "w", encoding="utf-8").write(s); print("applied: zip read through pandas, handle closed before tempdir cleanup; v0.1.3")
