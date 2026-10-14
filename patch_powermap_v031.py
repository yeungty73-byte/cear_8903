r"""patch_powermap_v031.py -- 2026-10-14 CEAR v1.0.22: hh_power_map.py v0.3 -> v0.3.1. One anchored edit: the live met/hh_network_mdm_v1.csv
carries dict strings in post26_mean on its window_means_heavy_per_day rows, so pandas 3 types the whole column as str and the
forecast-sd division raised TypeError on TL's machine (sandbox tests used a trimmed CSV -- my fault). Coerce the column to numeric
after filtering to the forecast_sd_T rows. Refuses to run twice.
"""
P = "hh_power_map.py"; t = open(P, encoding="utf-8").read()
A = '    fs = mdm[mdm.coef == "forecast_sd_T"].copy(); fs["site_id"] = fs.node.astype(int)\n'
assert t.count(A) == 1 and "to_numeric" not in t and "v0.3 --" in t, "input is not hh_power_map.py v0.3"
t = t.replace(A, A + '    fs["post26_mean"] = pd.to_numeric(fs["post26_mean"], errors="coerce")  # live CSV: dict strings in other rows type the column as str\n', 1)
t = t.replace("v0.3 -- 2026-10-14", "v0.3.1 -- 2026-10-14", 1)
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_power_map.py -> v0.3.1 (post26_mean coerced to numeric)")
