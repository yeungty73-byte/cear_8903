"""patch_network_v015.py -- hh_network_shift.py v0.1.4 -> v0.1.5 (2026-10-15). The 3-week moving block of v0.1.4 is replaced by the stationary
bootstrap of Politis & Romano (1994): blocks of geometric length with mean 1/p, wrapped around the series, so the resampled pseudo-series is
itself stationary and the estimate "is much less sensitive to the choice of p than the moving blocks is to the choice of b" (p. 1306); p = 1/3
(mean block three weeks) by default, the rate p ~ N^{-1/3} the paper gives for the mean-squared-error optimum (p. 1306). Content-anchored;
refuses to run twice."""
import sys
F = "hh_network_shift.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.5" in t: sys.exit("already v0.1.5 -- nothing done")
A1 = 'def mbb_var(x, block=3, B=600, seed=11):\n'
A2 = 'hh_network_shift.py v0.1.4 ('
A3 = '            v = mbb_var(P.sort_index().values) + mbb_var(Bb.sort_index().values)   # v0.1.4: week-block bootstrap replaces the AR(1) inflation\n'
A4 = 'moving-block bootstrap (3-week blocks)'
for a in (A1, A2, A3, A4): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
SB = ('def sb_var(x, p=1.0 / 3.0, B=600, seed=11):\n'
      '    """v0.1.5: stationary bootstrap (Politis & Romano 1994) variance of the mean: geometric block lengths with mean 1/p, circular wrap."""\n'
      '    x = np.asarray(x, float); n = len(x); rng = np.random.default_rng(seed)\n'
      '    if n < 4: return float(np.var(x, ddof=1) / max(n, 1))\n'
      '    out = []\n'
      '    for _ in range(B):\n'
      '        idx = []; i = int(rng.integers(n))\n'
      '        while len(idx) < n:\n'
      '            idx.append(i); i = int(rng.integers(n)) if rng.random() < p else (i + 1) % n\n'
      '        out.append(x[idx].mean())\n'
      '    return float(np.var(out, ddof=1))\n')
t = t.replace(A1, SB + A1).replace(A3, '            v = sb_var(P.sort_index().values) + sb_var(Bb.sort_index().values)   # v0.1.5: stationary bootstrap (geometric blocks, mean 3 weeks, circular)\n')
t = t.replace(A4, 'stationary bootstrap (geometric blocks, mean 3 weeks)').replace(A2, 'hh_network_shift.py v0.1.5 (stationary bootstrap se, Politis-Romano 1994) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_network_shift.py -> v0.1.5")
