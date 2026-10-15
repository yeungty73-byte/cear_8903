"""patch_network_v012.py -- hh_network_shift.py v0.1.1 -> v0.1.2 (2026-10-15). Classification guard: stations whose all-record heavy share
(met/drakewell_inventory_v1.csv, heavy_share_all) is below --minheavy (default 0.02) are excluded from the heavy model and listed -- 510138
(0.8%, camera), 519816/519818/510390 (0%). Content-anchored; refuses to run twice."""
import sys
F = "hh_network_shift.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.2" in t: sys.exit("already v0.1.2 -- nothing done")
A1 = '    Wk = pd.read_csv("met/drakewell_weekly_v1.csv", dtype={"station": str}); C, rho = contrasts(Wk, a.minweeks); R, Pq = run(C)\n'
A2 = 'ap.add_argument("--minweeks", type=int, default=4);'; A3 = 'hh_network_shift.py v0.1.1 ('
for x in (A1, A2, A3): assert t.count(x) == 1, ("anchor", x[:40], t.count(x))
N1 = ('    Wk = pd.read_csv("met/drakewell_weekly_v1.csv", dtype={"station": str})\n'
      '    if os.path.exists("met/drakewell_inventory_v1.csv"):\n'
      '        I = pd.read_csv("met/drakewell_inventory_v1.csv", dtype={"station": str}); bad = sorted(I[I.heavy_share_all.fillna(0) < a.minheavy].station)\n'
      '        print(f"classification guard: heavy share < {a.minheavy} -> excluded {bad}"); Wk = Wk[~Wk.station.isin(bad)]\n'
      '    C, rho = contrasts(Wk, a.minweeks); R, Pq = run(C)\n')
t = t.replace(A1, N1).replace(A2, A2 + ' ap.add_argument("--minheavy", type=float, default=0.02);').replace(A3, 'hh_network_shift.py v0.1.2 (classification guard) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_shift.py -> v0.1.2")
