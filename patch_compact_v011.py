"""patch_compact_v011.py -- hh_drakewell_compact.py v0.1 -> v0.1.1 (2026-10-15). Two defects your run showed: (1) station ids were cut to their
last six digits, so 1030159 and 1790018 became 030159 / 790018 and missed the geometry join -- ids are now the full number with leading zeros
stripped; (2) pandas-4 keyword-only warning on sum(1). Content-anchored; refuses to run twice."""
import sys
F = "hh_drakewell_compact.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.1" in t: sys.exit("already v0.1.1 -- nothing done")
A1 = 'st = re.search(r"(\\d{12})", os.path.basename(f)).group(1)[-6:]'; A2 = 'k = re.sub(r"\\D", "", str(getattr(r, idc) if hasattr(r, idc) else r[0]))[-6:]'
A3 = 'g["total"] = g[HC].sum(1, min_count=1); g["heavy"] = g[HEAVY].sum(1, min_count=1); g["hours_ok"] = g[HC].notna().sum(1)'; A4 = 'hh_drakewell_compact.py v0.1 (2026-10-15'
for a in (A1, A2, A3, A4): assert t.count(a) == 1, ("anchor", a[:50], t.count(a))
t = t.replace(A1, 'st = re.search(r"(\\d{12})", os.path.basename(f)).group(1).lstrip("0")').replace(A2, 'k = re.sub(r"\\D", "", str(getattr(r, idc) if hasattr(r, idc) else r[0])).lstrip("0")')
t = t.replace(A3, 'g["total"] = g[HC].sum(axis=1, min_count=1); g["heavy"] = g[HEAVY].sum(axis=1, min_count=1); g["hours_ok"] = g[HC].notna().sum(axis=1)').replace(A4, 'hh_drakewell_compact.py v0.1.1 (full station ids; pandas-4 sums) (2026-10-15')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_drakewell_compact.py -> v0.1.1")
