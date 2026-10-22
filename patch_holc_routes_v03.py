# patch_holc_routes_v03.py -- 2026-10-22 CEAR v1.0.33 (turn 25). hh_holc_routes v0.2 -> v0.3 after the first Savannah runs (holc_routes_ors/osm_stdout.txt):
# (T1) a contrast with fewer than --minn units (default 8) on either side is TOO-THIN, never SUPPORTED_NEG on a degenerate posterior (D had 4 block groups,
#      all with route share exactly 0); (T2) --units-from-holc makes the 26 HOLC polygons themselves the units for the grade contrasts (A 3, B 8, C 4, D 8, E 3),
#      the block groups staying the units for the HH contrast; (H6b) neighbourhood names match as substrings, so 'Hudson Hill' finds 'Hudson Hill/Bayview'
#      and 'Ogeecheeton' finds 'Ogeecheeton/Dawes Avenue' (met/neighborhoods_sagis_v1.csv). Anchors are exact strings of v0.2; refuses a second run.
import sys
p = "hh_holc_routes.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "units_from_holc" in s: raise SystemExit("already at v0.3; nothing to do")
edits = [
 ('        if nm.lower() in [n.lower() for n in names]: polys.append((nm, shape(f["geometry"])))',
  '        if any(n.lower() in nm.lower() for n in names): polys.append((nm, shape(f["geometry"])))  # H6b substring match'),
 ('    found = sorted({nm for nm, _ in polys}); missing = [n for n in names if n.lower() not in [x.lower() for x in found]]',
  '    found = sorted({nm for nm, _ in polys}); missing = [n for n in names if not any(n.lower() in x.lower() for x in found)]'),
 ('def bb_contrast(y, mask_a, mask_b, draws=4000, seed=86):\n    rng = np.random.default_rng(seed); y = np.asarray(y, float); ok = ~np.isnan(y); d = []',
  'MINN = [8]  # T1 floor, set from --minn\ndef bb_contrast(y, mask_a, mask_b, draws=4000, seed=86):\n    rng = np.random.default_rng(seed); y = np.asarray(y, float); ok = ~np.isnan(y); d = []\n    if (mask_a & ok).sum() < MINN[0] or (mask_b & ok).sum() < MINN[0]:\n        return dict(median=np.nan, lo=np.nan, hi=np.nan, Pr_pos=np.nan, verdict="TOO-THIN", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))'),
 ('    U = read_polys(a.units, a.unit_wkt, a.unit_id); H = read_polys(a.holc, grade_col=a.holc_grade) if a.holc.lower().endswith((".geojson", ".json")) else read_polys(a.holc, a.unit_wkt, None, a.holc_grade)',
  '    MINN[0] = a.minn\n    H = read_polys(a.holc, grade_col=a.holc_grade) if a.holc.lower().endswith((".geojson", ".json")) else read_polys(a.holc, a.unit_wkt, None, a.holc_grade)\n    U = pd.DataFrame(dict(id=[f"holc_{g}_{i}" for i, g in enumerate(H.grade)], grade=None, geom=list(H.geom))) if a.units_from_holc else read_polys(a.units, a.unit_wkt, a.unit_id)  # T2\n    if a.units_from_holc: print(f"T2: {len(U)} HOLC polygons are the units")'),
 ('ap.add_argument("--units", required=True)', 'ap.add_argument("--units"); ap.add_argument("--units-from-holc", dest="units_from_holc", action="store_true"); ap.add_argument("--minn", type=int, default=8)'),
 ('ap.add_argument("--unit-id", required=True)', 'ap.add_argument("--unit-id", default="GEOID")'),
 ('hh_holc_routes.py v0.2 (', 'hh_holc_routes.py v0.3 (T1 TOO-THIN floor, T2 HOLC polygons as units, H6b substring names) -- v0.2 ('),
]
for a, b in edits:
    if s.count(a) != 1: raise SystemExit(f"anchor count {s.count(a)} (need 1): {a[:70]}")
    s = s.replace(a, b, 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_holc_routes v0.3")
