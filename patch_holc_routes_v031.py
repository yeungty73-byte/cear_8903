# patch_holc_routes_v031.py -- 2026-10-22 CEAR v1.0.33 (turn 26). hh_holc_routes v0.3 -> v0.3.1: (a) the v0.1 selftest fixture has 6 HH units, under the
# T1 floor of 8, so the selftest now sets the floor to 6 for the fixture and restores it; (b) rule T1b: when every unit on both sides carries the same
# value (the ORS-route run: all 26 polygons at 0) the verdict is NO-VARIATION, never SUPPORTED_NEG; (c) the polygon id carries the HOLC 'name' or
# 'label' property when present, so a leave-one-out (D16, the polygon wholly inside the 300 m buffer) can be named. Anchors from v0.3; refuses a second run.
import sys
p = "hh_holc_routes.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "NO-VARIATION" in s: raise SystemExit("already at v0.3.1; nothing to do")
edits = [
 ('        return dict(median=np.nan, lo=np.nan, hi=np.nan, Pr_pos=np.nan, verdict="TOO-THIN", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))',
  '        return dict(median=np.nan, lo=np.nan, hi=np.nan, Pr_pos=np.nan, verdict="TOO-THIN", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))\n    if np.ptp(y[(mask_a | mask_b) & ok]) == 0:  # T1b\n        return dict(median=0.0, lo=0.0, hi=0.0, Pr_pos=np.nan, verdict="NO-VARIATION", n_a=int((mask_a & ok).sum()), n_b=int((mask_b & ok).sum()))'),
 ('    import tempfile; out = tempfile.mkdtemp(); units_out, C = run(U, H, Rt, hh, ind, 300, out)',
  '    import tempfile; out = tempfile.mkdtemp(); keep = MINN[0]; MINN[0] = 6; units_out, C = run(U, H, Rt, hh, ind, 300, out); MINN[0] = keep  # fixture has 6 HH units'),
 ('            p = f.get("properties", {}); rows.append(dict(id=p.get(id_col, i) if id_col else i, grade=p.get(grade_col or "grade", p.get("holc_grade")), geom=shape(f["geometry"])))',
  '            p = f.get("properties", {}); rows.append(dict(id=p.get(id_col, i) if id_col else p.get("name", p.get("label", p.get("holc_id", i))), grade=p.get(grade_col or "grade", p.get("holc_grade")), geom=shape(f["geometry"])))'),
 ('    U = pd.DataFrame(dict(id=[f"holc_{g}_{i}" for i, g in enumerate(H.grade)], grade=None, geom=list(H.geom))) if a.units_from_holc else read_polys(a.units, a.unit_wkt, a.unit_id)  # T2',
  '    U = pd.DataFrame(dict(id=[f"holc_{g}_{i}_{hid}" for i, (g, hid) in enumerate(zip(H.grade, H.id))], grade=None, geom=list(H.geom))) if a.units_from_holc else read_polys(a.units, a.unit_wkt, a.unit_id)  # T2, polygon name kept'),
 ('hh_holc_routes.py v0.3 (', 'hh_holc_routes.py v0.3.1 (T1b NO-VARIATION; selftest floor; polygon names in ids) -- v0.3 ('),
]
for a, b in edits:
    if s.count(a) != 1: raise SystemExit(f"anchor count {s.count(a)} (need 1): {a[:70]}")
    s = s.replace(a, b, 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_holc_routes v0.3.1")
