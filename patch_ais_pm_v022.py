# patch_ais_pm_v022.py -- 2026-10-20 CEAR v1.0.32 (turn 7). hh_ais_pm_2023_v02 v0.2.1 -> v0.2.2: an emission-scaled hotelling exposure beside
# the raw vessel-hour terms (new method beside old). Source of the scaling (READING_NOTES GE): Cheng et al. 2024, Sci Data 11:542, Methods --
# auxiliary engine power pa = 1776 kW general cargo, 1985 kW tankers (their refs 37, 40); Lee et al. 2020, Sustainability 12:8231, Tables 6 and 8
# (EPA 2009 values) -- auxiliary load factor at hotel 0.22 general cargo (0.19 container), 0.26 tanker; auxiliary PM2.5 emission factor 0.45 g/kWh.
# Rule E1: aux_pm (g/day) = 0.45 x (1776 x 0.22 x vh_cargo_hotel + 1985 x 0.26 x vh_tanker_hotel); standardized like the other exposure terms; the
# absolute level is irrelevant to a standardized regressor, the class weighting (tanker 1.32 x cargo per vessel-hour) is what the literature adds.
# Model B replaces cargo_hotel and tanker by aux_pm and tanker_transit; Model A (v0.2.1 terms) is unchanged and printed first; both tables written.
# Assumption: LF and pa are fleet averages (check: none possible without per-vessel engine data; action: the caption states fleet-average scaling).
# Run: python patch_ais_pm_v022.py && python hh_ais_pm_2023_v02.py --selftest
p = "hh_ais_pm_2023_v02.py"; raw = open(p, "rb").read().decode("utf-8"); eol = "\r\n" if "\r\n" in raw else "\n"; s = raw.replace("\r\n", "\n")
if "aux_pm" in s: raise SystemExit("already at v0.2.2; nothing to do")
a1 = "def fit(M, draws=4000, seed=86):"
b1 = "def fit(M, draws=4000, seed=86, emis=False):"
a2 = '    cols = {"cargo_transit": M.cargo_transit, "cargo_hotel": M.cargo_hotel, "tanker": M.tanker_transit + M.tanker_hotel, "wind": M.ws, "port": M.port, "wet": M.wet}'
b2 = ('    if emis: M = M.assign(aux_pm=0.45 * (1776 * 0.22 * M.cargo_hotel + 1985 * 0.26 * M.tanker_hotel))  # E1\n'
      '    cols = ({"cargo_transit": M.cargo_transit, "aux_pm": M.aux_pm, "tanker_transit": M.tanker_transit, "wind": M.ws, "port": M.port, "wet": M.wet} if emis else\n'
      '            {"cargo_transit": M.cargo_transit, "cargo_hotel": M.cargo_hotel, "tanker": M.tanker_transit + M.tanker_hotel, "wind": M.ws, "port": M.port, "wet": M.wet})')
a3 = '    X = [np.ones(len(M))] + [((v - v.mean()) / v.std()).values if k in ("cargo_transit", "cargo_hotel", "tanker", "wind") else v.values for k, v in cols.items()]'
b3 = '    X = [np.ones(len(M))] + [((v - v.mean()) / v.std()).values if k in ("cargo_transit", "cargo_hotel", "tanker", "aux_pm", "tanker_transit", "wind") else v.values for k, v in cols.items()]'
a4 = '    T = fit(M); tag = ("_MSGUNITS" if legacy else "") + (f"_lag{a.shift}" if a.shift else "")'
b4 = ('    T = fit(M); tag = ("_MSGUNITS" if legacy else "") + (f"_lag{a.shift}" if a.shift else "")\n'
      '    TB = fit(M, emis=True); print("Model B (E1 emission-scaled hotelling):"); print(TB.round(3).to_string(index=False))\n'
      '    os.makedirs(a.out, exist_ok=True); TB.round(4).to_csv(os.path.join(a.out, f"ais_pm_2023_bb_terms_emis{tag}_v2.csv"), index=False)')
for a in (a1, a2, a3, a4):
    if a not in s: raise SystemExit("anchor not found: " + a[:70])
s = s.replace(a1, b1, 1).replace(a2, b2, 1).replace(a3, b3, 1).replace(a4, b4, 1).replace("v0.2.1 (J1b generic duplicate resolution)", "v0.2.2 (E1 emission-scaled hotelling, Model B beside Model A) -- v0.2.1 (J1b generic duplicate resolution)", 1)
open(p, "wb").write(s.replace("\n", eol).encode("utf-8")); print("patched -> hh_ais_pm_2023_v02 v0.2.2")
