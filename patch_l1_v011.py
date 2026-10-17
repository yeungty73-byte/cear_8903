#!/usr/bin/env python
r"""patch_l1_v011.py -- hh_l1_joint.py v0.1 -> v0.1.1 (2026-10-17, CEAR v1.0.29). Three faults from the first real run, fixed by exact-string edits.
F1 geometry: the default --geom pointed at met/polygon_geometry_v1.csv, a file that does not exist; the receptor centroids live in
   met/receptor_polygon_geometry_v1.csv (columns polygon, centroid_lat, centroid_lon). Default changed; coords() now falls back to it.
F2 weights: the line-source weight file names receptors wv, hh, og (hh_linesource_weight.NAMES), but v0.1 matched s[:2] of the long
   names ('wo', 'hu', 'og'), so Woodville and Hudson Hill would have received no dilution-weighted volume and been dropped from the
   design without warning. v0.1.1 matches the long name or its code.
F3 day key: the weight file's hour column is UTC; pd.to_datetime keeps the offset, and a tz-aware day cannot merge with the naive
   Drakewell day. v0.1.1 converts UTC hours to Eastern local days, the convention of the daily excess file (date_local).
Idempotent; CRLF kept; prints one line per edit or SKIP. Usage: python patch_l1_v011.py [selftest]"""
import sys
F = "hh_l1_joint.py"
E = [
 ("version tag", "hh_l1_joint.py v0.1 (2026-10-17, CEAR v1.0.28)", "hh_l1_joint.py v0.1.1 (2026-10-17, CEAR v1.0.29; geometry default, receptor codes, local day)"),
 ("receptor codes", 'REC = ("woodville", "hudson", "ogeecheeton")\n', 'REC = ("woodville", "hudson", "ogeecheeton")\nCODE = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}\n'),
 ("weights match", "ws = Wd[Wd.receptor.astype(str).str.lower().str.startswith(s[:2])]", "ws = Wd[Wd.receptor.astype(str).str.lower().isin([s, CODE[s]])]"),
 ("weight day", 'W["d"] = pd.to_datetime(W[tc]).dt.normalize()', 'W["d"] = pd.to_datetime(W[tc], utc=True).dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()'),
 ("geom fallback", "def coords(geom):\n    xy = {}\n    if geom and os.path.exists(geom):",
  "def coords(geom):\n    xy = {}\n    if not (geom and os.path.exists(geom)): geom = next((g for g in (\"met/receptor_polygon_geometry_v1.csv\", \"met/polygon_geometry_v1.csv\") if os.path.exists(g)), geom)\n    if geom and os.path.exists(geom):"),
 ("geom default", 'ap.add_argument("--geom", default="met/polygon_geometry_v1.csv")', 'ap.add_argument("--geom", default="met/receptor_polygon_geometry_v1.csv")'),
]
def apply(t):
    log = []
    for name, old, new in E:
        if new in t: log.append(f"{name}: already"); continue
        if t.count(old) != 1: log.append(f"SKIP {name}: anchor found {t.count(old)} times"); continue
        t = t.replace(old, new); log.append(f"{name}: edited")
    return t, log
def selftest():
    fx = "\n".join(["hh_l1_joint.py v0.1 (2026-10-17, CEAR v1.0.28) -- x", 'REC = ("woodville", "hudson", "ogeecheeton")',
        "            ws = Wd[Wd.receptor.astype(str).str.lower().str.startswith(s[:2])]", "def coords(geom):\n    xy = {}\n    if geom and os.path.exists(geom):\n        pass",
        '            W = pd.read_csv(a.weights); tc = 0; W["d"] = pd.to_datetime(W[tc]).dt.normalize()',
        'ap.add_argument("--weights"); ap.add_argument("--geom", default="met/polygon_geometry_v1.csv"); ap.add_argument("--iters", type=int, default=3000)'])
    t, log = apply(fx); assert all("SKIP" not in m for m in log), log
    t2, log2 = apply(t); assert t2 == t and all("already" in m for m in log2), log2
    import pandas as pd; CODE = {"woodville": "wv", "hudson": "hh", "ogeecheeton": "og"}
    W = pd.DataFrame({"receptor": ["wv", "hh", "og", "ws"]})
    hit = {s: int(W.receptor.str.lower().isin([s, CODE[s]]).sum()) for s in CODE}; old = {s: int(W.receptor.str.lower().str.startswith(s[:2]).sum()) for s in CODE}
    assert hit == {"woodville": 1, "hudson": 1, "ogeecheeton": 1} and old == {"woodville": 0, "hudson": 0, "ogeecheeton": 1}, (hit, old)
    d = pd.to_datetime(pd.Series(["2025-06-01 03:00:00+00:00", "2025-06-01 05:00:00+00:00"]), utc=True).dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
    assert str(d.iloc[0].date()) == "2025-05-31" and str(d.iloc[1].date()) == "2025-06-01", d
    print("selftest ok: 6 edits, idempotent; receptor match new", hit, "vs v0.1", old, "; 03 UTC maps to the previous Eastern day")
if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]: selftest(); sys.exit()
    raw = open(F, "rb").read(); crlf = b"\r\n" in raw; t = raw.decode("utf-8").replace("\r\n", "\n")
    t2, log = apply(t); [print(m) for m in log]
    if t2 != t: open(F, "wb").write((t2.replace("\n", "\r\n") if crlf else t2).encode("utf-8"))
