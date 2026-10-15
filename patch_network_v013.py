"""patch_network_v013.py -- hh_network_shift.py v0.1.2 -> v0.1.3 (2026-10-15). Assumption register row `network shift': the weekly log-heavy series
is taken to be normal with AR(1) dependence. v0.1.3 prints, per modelled station x window, the standardised-residual QQ slope against normal
quantiles (1 = normal; < 0.85 or > 1.15 flagged), the share of |z| > 2.5, and the lag-2 autocorrelation beside lag 1 (a lag-2 above 0.2
means the (1+rho)/(1-rho) inflation under-covers), and writes met/hh_network_shift_assump_v1.csv; the pooled lines name how many cells fail.
Content-anchored; refuses to run twice."""
import sys
F = "hh_network_shift.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.3" in t: sys.exit("already v0.1.3 -- nothing done")
A1 = '    C, rho = contrasts(Wk, a.minweeks); R, Pq = run(C)\n'
A2 = 'def contrasts(Wk, minweeks):\n'
A3 = 'hh_network_shift.py v0.1.2 ('
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
CHK = ('def assumption_check(Wk, minweeks):\n'
       '    """v0.1.3: normality and dependence of the weekly log-heavy series per station x window."""\n'
       '    from math import erf, sqrt\n'
       '    W = Wk[(Wk.weekdays_n >= 3) & (Wk.heavy > 0)].copy(); W["ly"] = np.log(W.heavy / W.weekdays_n); rows = []\n'
       '    for (st, w), g in W.groupby(["station", "window"]):\n'
       '        x = g.sort_values("iso_week").ly.values\n'
       '        if len(x) < max(minweeks, 6): continue\n'
       '        z = (x - x.mean()) / (x.std(ddof=1) + 1e-12); zs = np.sort(z); n = len(z)\n'
       '        p = (np.arange(1, n + 1) - 0.5) / n; q = np.sqrt(2) * np.array([_erfinv(2 * pi - 1) for pi in p])\n'
       '        slope = float(np.polyfit(q, zs, 1)[0]); tail = float((np.abs(z) > 2.5).mean()); zc = z - z.mean()\n'
       '        r1 = float(np.sum(zc[1:] * zc[:-1]) / np.sum(zc * zc)); r2 = float(np.sum(zc[2:] * zc[:-2]) / np.sum(zc * zc))\n'
       '        rows.append(dict(station=st, window=w, n_weeks=n, qq_slope=round(slope, 2), share_abs_z_gt_2p5=round(tail, 3), acf1=round(r1, 2), acf2=round(r2, 2),\n'
       '                         flag_normal=bool(slope < 0.85 or slope > 1.15 or tail > 0.05), flag_lag2=bool(r2 > 0.2)))\n'
       '    A = pd.DataFrame(rows); os.makedirs("met", exist_ok=True); A.to_csv("met/hh_network_shift_assump_v1.csv", index=False)\n'
       '    if len(A): print(f"assumption check: {len(A)} station-windows; QQ slope outside [0.85, 1.15] or tail > 5%: {int(A.flag_normal.sum())}; lag-2 ACF > 0.2: {int(A.flag_lag2.sum())}; median QQ slope {A.qq_slope.median():.2f}, median acf1 {A.acf1.median():.2f}, median acf2 {A.acf2.median():.2f}")\n'
       '    return A\n'
       'def _erfinv(y):\n'
       '    """Giles 2012 single-precision-grade inverse erf; adequate for QQ quantiles."""\n'
       '    y = min(max(y, -0.999999), 0.999999); w = -np.log((1.0 - y) * (1.0 + y))\n'
       '    if w < 5.0:\n'
       '        w -= 2.5; p = 2.81022636e-08\n'
       '        for c in (3.43273939e-07, -3.5233877e-06, -4.39150654e-06, 0.00021858087, -0.00125372503, -0.00417768164, 0.246640727, 1.50140941): p = c + p * w\n'
       '    else:\n'
       '        w = np.sqrt(w) - 3.0; p = -0.000200214257\n'
       '        for c in (0.000100950558, 0.00134934322, -0.00367342844, 0.00573950773, -0.0076224613, 0.00943887047, 1.00167406, 2.83297682): p = c + p * w\n'
       '    return p * y\n')
t = t.replace(A2, CHK + A2).replace(A1, '    assumption_check(Wk, a.minweeks)\n' + A1).replace(A3, 'hh_network_shift.py v0.1.3 (assumption check: QQ slope, tails, lag-2 ACF) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_shift.py -> v0.1.3")
