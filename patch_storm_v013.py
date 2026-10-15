"""patch_storm_v013.py -- hh_so2_storm_test.py v0.1.2 -> v0.1.3 (2026-10-15). Assumption caught on reading v0.1.2: the Beta(1,1) posteriors on the
two exceedance rates treat hours as independent draws, and the SO2 record's residual autocorrelation is 0.72 at one hour (tab:screen).
v0.1.3 deflates both counts to an effective sample size n_eff = n (1 - rho) / (1 + rho), rho the lag-1 autocorrelation of the hourly
exceedance indicator estimated on the full record (printed), before the Beta draw -- the same correction the network-shift model applies to
its weekly series. Content-anchored; refuses to run twice."""
import sys
F = "hh_so2_storm_test.py"; t = open(F, encoding="utf-8").read().replace("\r\n", "\n")
if "v0.1.3" in t: sys.exit("already v0.1.3 -- nothing done")
A1 = 'def beta_logodds(k1, n1, k0, n0, rng, draws=20000):\n    p1 = rng.beta(k1 + 1, n1 - k1 + 1, draws); p0 = rng.beta(k0 + 1, n0 - k0 + 1, draws);'
A2 = '            m, lo, hi, p = beta_logodds(int(c1.exc.sum()), len(c1), int(d0.exc.sum()), len(d0), rng)\n'
A3 = 'def run(h, B, seed=0):\n    rng = np.random.default_rng(seed); rows = []\n'
A4 = 'hh_so2_storm_test.py v0.1.2 ('
for a in (A1, A2, A3, A4): assert t.count(a) == 1, ("anchor", a[:40], t.count(a))
t = t.replace(A1, 'def beta_logodds(k1, n1, k0, n0, rng, draws=20000, deflate=1.0):\n    k1, n1, k0, n0 = k1 * deflate, n1 * deflate, k0 * deflate, n0 * deflate   # v0.1.3: effective sample size under lag-1 autocorrelation\n    p1 = rng.beta(k1 + 1, n1 - k1 + 1, draws); p0 = rng.beta(k0 + 1, n0 - k0 + 1, draws);')
t = t.replace(A2, '            m, lo, hi, p = beta_logodds(int(c1.exc.sum()), len(c1), int(d0.exc.sum()), len(d0), rng, deflate=defl)\n')
t = t.replace(A3, 'def run(h, B, seed=0):\n    rng = np.random.default_rng(seed); rows = []\n    e = h.exc.dropna(); rho = float(np.corrcoef(e.values[1:], e.values[:-1])[0, 1]) if len(e) > 100 else 0.0; rho = max(rho, 0.0)\n    defl = (1 - rho) / (1 + rho); print(f"exceedance indicator lag-1 autocorrelation {rho:.2f} -> effective-sample deflation {defl:.2f}")\n')
t = t.replace(A4, 'hh_so2_storm_test.py v0.1.3 (Beta posteriors on effective sample size) (')
open(F, "w", encoding="utf-8", newline="\n").write(t); print("hh_so2_storm_test.py -> v0.1.3")
