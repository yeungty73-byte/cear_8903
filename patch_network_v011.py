"""patch_network_v011.py -- hh_network_shift.py v0.1 -> v0.1.1 (2026-10-15, CEAR v1.0.24): joins met/drakewell_station_geometry_v1.csv
(class, km_terminal, description) onto the per-station output and prints the posterior means by station class. Content-anchored; refuses to run twice."""
import sys
F = "hh_network_shift.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.1" in t: sys.exit("already v0.1.1 -- nothing done")
A1 = '    os.makedirs("met", exist_ok=True); R.to_csv("met/hh_network_shift_v1.csv", index=False); Pq.to_csv("met/hh_network_shift_pooled_v1.csv", index=False)\n'
A2 = 'ap.add_argument("--minweeks", type=int, default=4);'
A3 = 'hh_network_shift.py v0.1 (2026-10-15'
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
N1 = ('    if os.path.exists(a.geometry):\n'
      '        G = pd.read_csv(a.geometry, dtype={"station": str})[["station", "class", "km_terminal", "description"]]; R = R.merge(G, on="station", how="left")\n'
      '        print("by class (posterior means / stations):"); print(R.pivot_table(index="class", columns="baseline", values="post_mean", aggfunc=["mean", "count"]).round(3).to_string())\n')
t = t.replace(A1, N1 + A1).replace(A2, A2 + ' ap.add_argument("--geometry", default="met/drakewell_station_geometry_v1.csv");').replace(A3, 'hh_network_shift.py v0.1.1 (geometry join, class table) (2026-10-15')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_shift.py -> v0.1.1")
