"""patch_network_v014.py -- hh_network_shift.py v0.1.3 -> v0.1.4 (2026-10-15). The v0.1.3 assumption check on the real record: 61 station-windows,
18 fail the QQ/tail rule, 19 (31%) have lag-2 autocorrelation above 0.2 -- so the (1+rho)/(1-rho) inflation of an AR(1) under-covers, as
pre-registered in METHOD_NOTES CH. Remedy: the sampling variance of each window mean is now a moving-block bootstrap of the weekly log series
(block length 3 weeks, 600 draws) and the two variances add; the AR(1) line is kept and printed for comparison. The heavy-tailed cells are
handled by the hierarchy's half-Cauchy tau, not by a change of likelihood, and are listed in the assumption CSV for the reader. Content-anchored;
refuses to run twice."""
import sys
F = "hh_network_shift.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.4" in t: sys.exit("already v0.1.4 -- nothing done")
A1 = '            v = (P.var(ddof=1) / len(P) + Bb.var(ddof=1) / len(Bb)) * (1 + rho) / (1 - rho)\n'
A2 = 'def contrasts(Wk, minweeks):\n    Wk = Wk[(Wk.weekdays_n >= 3) & (Wk.heavy > 0)].copy(); Wk["ly"] = np.log(Wk.heavy / Wk.weekdays_n)\n'
A3 = 'hh_network_shift.py v0.1.3 ('
for a in (A1, A2, A3): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A2, 'def mbb_var(x, block=3, B=600, seed=11):\n    """v0.1.4: moving-block bootstrap variance of the mean of a short weekly series (blocks of `block` consecutive weeks)."""\n    x = np.asarray(x, float); n = len(x); rng = np.random.default_rng(seed)\n    if n < block + 1: return float(np.var(x, ddof=1) / n)\n    nb = int(np.ceil(n / block)); starts = np.arange(0, n - block + 1); out = []\n    for _ in range(B):\n        ix = np.concatenate([np.arange(s, s + block) for s in rng.choice(starts, nb)])[:n]; out.append(x[ix].mean())\n    return float(np.var(out, ddof=1))\n' + A2)
t = t.replace(A1, '            v_ar1 = (P.var(ddof=1) / len(P) + Bb.var(ddof=1) / len(Bb)) * (1 + rho) / (1 - rho)\n            v = mbb_var(P.sort_index().values) + mbb_var(Bb.sort_index().values)   # v0.1.4: week-block bootstrap replaces the AR(1) inflation\n            if st == sorted(Wk.station.unique())[0] and b == BASES[0]: print(f"  se basis: moving-block bootstrap (3-week blocks); AR(1)-inflated se would be {np.sqrt(v_ar1):.3f} vs block {np.sqrt(v):.3f} at {st}/{b}")\n')
t = t.replace(A3, 'hh_network_shift.py v0.1.4 (week-block bootstrap se) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_shift.py -> v0.1.4")
